#!/usr/bin/env python3
"""Μετατρέπει τον Εθνικό Κατάλογο Αποκλεισμού Κακόβουλων Ιστοτόπων της ΕΑΚ σε CSV για import στο Microsoft Defender.

Πηγή: https://cyber.gov.gr/ethnikos-katalogos-apokleismoy-kakovoylon-istotopon/ (το JSON του πίνακα:
https://cyber.gov.gr/wp-json/cyber/v1/datatable/12). Όροι χρήσης ΕΑΚ: CC BY-ND 4.0. Τα δεδομένα δεν αλλάζουν:
γίνεται μόνο αλλαγή μορφής (CSV του Defender), αφαιρούνται κενά και κεφαλαία, και μπαίνει η πηγή σε κάθε γραμμή.

Κανόνας (απόφαση του Δημοσθένη, 20/12/2026): block σε κάθε εγγραφή με Κατάσταση «Ενεργή».
  - ExpirationTime = η ημερομηνία «Έως» στις 23:59:59 ώρα Ελλάδας, αν είναι στο μέλλον. Αν έχει περάσει, κενό
    (ο Defender δεν δέχεται λήξη στο παρελθόν, οπότε το indicator δεν λήγει).
  - Ό,τι δεν είναι «Ενεργή» (π.χ. «Ανακληθείσα») δεν μπαίνει στα CSV και εμφανίζεται στη σελίδα ως ανάκληση.
  - Από 24/12/2026 ο πίνακας της ΕΑΚ δεν έχει στήλη «Κατάσταση». Τότε κάθε εγγραφή του πίνακα θεωρείται «Ενεργή»,
    εκτός από όσες η ΕΑΚ είχε δείξει ως ανακληθείσες με την ίδια απόφαση (πεδίο knownRevoked, απόφαση του
    Δημοσθένη 27/12/2026). Οι εγγραφές με «Έως» πριν από σήμερα μένουν έξω: το JSON τις στέλνει ακόμα, αλλά η
    σελίδα της ΕΑΚ δεν τις δείχνει. Με νέα απόφαση η εγγραφή ξαναμπαίνει. Αν η στήλη επιστρέψει, χρησιμοποιείται πάλι.
  - IP διευθύνσεις σε ξεχωριστό CSV (καρτέλα IP addresses του Defender), domains στο άλλο (URLs/Domains).
  - Τιμές που δεν είναι έγκυρο domain ή IP δεν μπαίνουν (ο Defender θα τις απέρριπτε) και φαίνονται στη σελίδα.
  - Έως 500 γραμμές ανά αρχείο (όριο του Defender ανά import).

Ασφάλεια: αν το JSON δεν είναι ο πίνακας που περιμένουμε ή οι εγγραφές μειώθηκαν απότομα, το script σταματά με
σφάλμα χωρίς να γράψει τίποτα, ώστε να μείνουν τα τελευταία καλά CSV.

Χρήση: python3 eak_katalogos.py <raw.json> <data/eak_katalogos.json> <static/downloads/eak>
"""
import csv
import datetime
import glob
import ipaddress
import json
import os
import re
import sys
from zoneinfo import ZoneInfo

SRC = "https://cyber.gov.gr/ethnikos-katalogos-apokleismoy-kakovoylon-istotopon/"
ATH = ZoneInfo("Europe/Athens")
HDR = ["IndicatorType", "IndicatorValue", "ExpirationTime", "Action", "Severity", "Title", "Description",
       "RecommendedActions", "RbacGroups", "Category", "MitreTechniques", "GenerateAlert"]
TITLE = "EAK National Malicious Websites Blocking List"
RECOMMENDED = ("Phishing or online fraud site listed by the Greek National Cybersecurity Authority. "
               "Investigate any device that tried to reach it.")
DOMAIN_RE = re.compile(r"(?=.{1,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{1,62}")
FIELDS = {"value": "udomainsubdomain", "from": "wdtcolumn", "to": "wdtcolumn1", "status": "wdtcolumn2",
          "decision": "wdtcolumn3"}
# Οι στήλες αναγνωρίζονται πρώτα από τον τίτλο τους, γιατί τα ονόματα wdtcolumnN αλλάζουν θέση όταν η ΕΑΚ αλλάζει τον πίνακα.
TITLES = {"value": lambda t: "domain" in t, "from": lambda t: t == "από", "to": lambda t: t == "έως",
          "status": lambda t: t.startswith("κατάσταση"), "decision": lambda t: t.startswith("απόφαση")}
ACTIVE = "Ενεργή"
REVOKED = "Ανακληθείσα"
CHUNK = 500
HISTORY = 20


def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)


def map_columns(columns):
    """Βρίσκει το field κάθε στήλης. Η «Κατάσταση» είναι προαιρετική, όλες οι άλλες υποχρεωτικές."""
    titles = {c.get("field"): str(c.get("title") or "").strip().lower() for c in columns}
    print("Στήλες ΕΑΚ:", titles)
    cols = {}
    for key, match in TITLES.items():
        found = [f for f, t in titles.items() if match(t)]
        if len(found) == 1:
            cols[key] = found[0]
    for key, field in FIELDS.items():
        if key not in cols and field in titles and not titles[field]:
            cols[key] = field
    for key in FIELDS:
        if key != "status" and key not in cols:
            fail(f"Δεν βρέθηκε η στήλη «{key}» στον πίνακα της ΕΑΚ: άλλαξε η μορφή του. Στήλες: {titles}")
    return cols


def is_date(s):
    try:
        datetime.date.fromisoformat(str(s))
        return True
    except ValueError:
        return False


def clean_decision(s):
    return re.sub(r"\s*/\s*", "/", str(s or "").strip())


def diff_entries(old, new, csv_old, csv_new):
    """Διαφορές δύο εκδόσεων. inCsv: αν η εγγραφή ήταν (ή είναι) στα CSV του Defender."""
    out = {"added": [], "removed": [], "revoked": [], "modified": []}
    for v in sorted(new.keys() - old.keys()):
        out["added"].append({"value": v, **new[v], "inCsv": v in csv_new})
    for v in sorted(old.keys() - new.keys()):
        out["removed"].append({"value": v, **old[v], "inCsv": v in csv_old})
    for v in sorted(old.keys() & new.keys()):
        o, n = old[v], new[v]
        if o == n:
            continue
        if o["status"] == ACTIVE and n["status"] != ACTIVE:
            out["revoked"].append({"value": v, **n, "inCsv": v in csv_old})
        else:
            out["modified"].append({"value": v, "before": o, "after": n, "inCsv": v in csv_new})
    return out


def main(raw_path, data_path, out_dir):
    try:
        raw = json.load(open(raw_path, encoding="utf-8"))
    except Exception as e:  # HTML σελίδα του firewall, κενό αρχείο κ.λπ.
        fail(f"Η απάντηση της ΕΑΚ δεν είναι JSON ({e}).")
    if not isinstance(raw, dict) or raw.get("table_id") != 12 or not isinstance(raw.get("data"), list):
        fail("Η απάντηση της ΕΑΚ δεν είναι ο πίνακας 12 του Εθνικού Καταλόγου.")
    cols = map_columns(raw.get("columns", []))
    has_status = "status" in cols
    rows = raw["data"]
    if not rows:
        fail("Ο πίνακας της ΕΑΚ ήρθε χωρίς εγγραφές.")
    dated = sum(1 for r in rows if is_date(r.get(cols["from"])) and is_date(r.get(cols["to"])))
    if dated < len(rows) * 0.9:
        fail(f"Μόνο {dated} από τις {len(rows)} εγγραφές έχουν ημερομηνίες Από/Έως: άλλαξε η μορφή του πίνακα.")

    prev = {}
    if os.path.exists(data_path):
        prev = json.load(open(data_path, encoding="utf-8"))
    raw_total = len(rows)
    prev_raw = prev.get("rawTotal") or prev.get("total")
    if prev_raw and raw_total < prev_raw * 0.5:
        fail(f"Οι εγγραφές έπεσαν από {prev_raw} σε {len(rows)}. Πιθανό πρόβλημα στην πηγή, δεν αλλάζει τίποτα.")

    # Όσες εγγραφές έχει δείξει η ΕΑΚ ως ανακληθείσες: τιμή -> απόφαση.
    known_revoked = prev.get("knownRevoked")
    if known_revoked is None:
        known_revoked = {it["value"]: it["decision"] for it in prev.get("revoked", [])}

    now = datetime.datetime.now(ATH)
    today = now.date()
    if not has_status:
        rows = [r for r in rows if not (is_date(r.get(cols["to"])) and r[cols["to"]] < today.isoformat())]
    domains, ips, invalid, revoked = {}, {}, [], []
    statuses = {}
    for r in rows:
        value = str(r.get(cols["value"]) or "").strip().lower()
        decision = clean_decision(r.get(cols["decision"]))
        if has_status:
            status = str(r.get(cols["status"]) or "").strip()
            if status == ACTIVE:
                known_revoked.pop(value, None)
            else:
                known_revoked[value] = decision
        else:
            status = REVOKED if known_revoked.get(value) == decision else ACTIVE
        statuses[status] = statuses.get(status, 0) + 1
        item = {"value": value, "from": r.get(cols["from"]) or "", "to": r.get(cols["to"]) or "",
                "decision": decision, "status": status}
        if status != ACTIVE:
            revoked.append(item)
            continue
        try:
            ipaddress.ip_address(value)
            target = ips
        except ValueError:
            if not DOMAIN_RE.fullmatch(value):
                invalid.append(item)
                continue
            target = domains
        if value not in target or item["to"] > target[value]["to"]:
            target[value] = item

    if not domains and not ips:
        fail("Δεν βρέθηκε καμία ενεργή εγγραφή στον πίνακα της ΕΑΚ. Δεν αλλάζει τίποτα.")

    def csv_row(typ, it):
        exp = ""
        try:
            to = datetime.date.fromisoformat(it["to"])
            if to >= today:
                exp = (datetime.datetime.combine(to, datetime.time(23, 59, 59), ATH)
                       .astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.0Z"))
        except ValueError:
            pass
        desc = (f"Greek National Cybersecurity Authority (EAK) National Malicious Websites Blocking List. "
                f"Decision {it['decision']}, valid {it['from']} to {it['to']}. Status: active. Source: {SRC}")
        return [typ, it["value"], exp, "Block", "Low", TITLE, desc, RECOMMENDED, "", "None", "", "True"], exp == ""

    # Τα CSV γράφονται πρώτα σε προσωρινά αρχεία και αντικαθιστούν τα παλιά μόνο αν όλα πάνε καλά.
    os.makedirs(out_dir, exist_ok=True)
    files, no_expiry = [], 0
    staged = []
    for name, typ, src in (("domains", "DomainName", domains), ("ip", "IpAddress", ips)):
        lines = []
        for v, it in sorted(src.items(), key=lambda x: (x[1]["from"], x[0])):
            row, never = csv_row(typ, it)
            lines.append(row)
            no_expiry += never
        chunks = [lines[i:i + CHUNK] for i in range(0, len(lines), CHUNK)] or [[]]
        for i, ch in enumerate(chunks, 1):
            fn = f"eak-katalogos-defender-{name}{'' if len(chunks) == 1 else f'-part{i}'}.csv"
            tmp = os.path.join(out_dir, fn + ".tmp")
            with open(tmp, "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, lineterminator="\r\n")
                w.writerow(HDR)
                w.writerows(ch)
            staged.append((tmp, os.path.join(out_dir, fn)))
            files.append({"file": fn, "type": name, "rows": len(ch)})
    for old in glob.glob(os.path.join(out_dir, "eak-katalogos-defender-*.csv")):
        if os.path.basename(old) not in {f["file"] for f in files}:
            os.remove(old)
    for tmp, final in staged:
        os.replace(tmp, final)

    # Τι άλλαξε από την προηγούμενη έκδοση, εγγραφή προς εγγραφή. Κρατάμε τις τελευταίες HISTORY εκδόσεις.
    active_now = set(domains) | set(ips)
    revoked_now = {it["value"] for it in revoked}
    entries = {}
    for it in revoked + invalid + list(domains.values()) + list(ips.values()):
        entries[it["value"]] = {k: it[k] for k in ("from", "to", "decision", "status")}
    entries = dict(sorted(entries.items()))
    changes = prev.get("changes", [])
    diff = diff_entries(prev.get("entries") or {}, entries, set(prev.get("activeValues", [])), active_now)
    for it in diff["removed"]:
        it["expired"] = is_date(it["to"]) and it["to"] < today.isoformat()
        # Αν το «Έως» δεν είχε περάσει στον προηγούμενο έλεγχο, το indicator είχε λήξη και ο Defender το σβήνει μόνος του.
        it["selfExpires"] = it["expired"] and it["to"] >= str(prev.get("checked", ""))[:10]
    n_changes = sum(len(v) for v in diff.values())
    had_status = prev.get("hasStatus", True)
    if prev.get("entries") and (n_changes or raw.get("updated_at", "") != prev.get("catalogUpdated")):
        changes = [{"detected": now.strftime("%Y-%m-%dT%H:%M:%S%z"), "catalogUpdated": raw.get("updated_at", ""),
                    "previousUpdated": prev.get("catalogUpdated", ""),
                    "statusColumn": "" if had_status == has_status else ("added" if has_status else "removed"),
                    "activeBefore": prev.get("statuses", {}).get(ACTIVE, 0), "activeAfter": statuses.get(ACTIVE, 0),
                    **diff}] + changes
    changes = changes[:HISTORY]

    data = {
        "source": SRC,
        "endpoint": "https://cyber.gov.gr/wp-json/cyber/v1/datatable/12",
        "license": "CC BY-ND 4.0",
        "catalogUpdated": raw.get("updated_at", ""),
        "checked": now.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "total": len(rows),
        "rawTotal": raw_total,
        "statuses": statuses,
        "domains": len(domains),
        "ips": len(ips),
        "noExpiry": no_expiry,
        "files": files,
        "hasStatus": has_status,
        "revoked": revoked,
        "knownRevoked": dict(sorted(known_revoked.items())),
        "invalid": invalid,
        "activeValues": sorted(active_now),
        "revokedValues": sorted(revoked_now),
        "entries": entries,
        "changes": changes,
    }
    with open(data_path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(data_path + ".tmp", data_path)
    print(f"ΕΑΚ {data['catalogUpdated']}: {len(rows)} εγγραφές, {len(domains)} domains, {len(ips)} IP, "
          f"{no_expiry} χωρίς λήξη, {len(revoked)} μη ενεργές, {len(invalid)} μη έγκυρες, "
          f"+{len(diff['added'])} νέες, -{len(diff['removed'])} αφαιρέθηκαν, {len(diff['revoked'])} ανακλήθηκαν, "
          f"{len(diff['modified'])} άλλαξαν στοιχεία")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
