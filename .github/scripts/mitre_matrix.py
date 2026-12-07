#!/usr/bin/env python3
"""
.github/scripts/mitre_matrix.py
Φτιάχνει το data/mitre_matrix.json (ATT&CK Matrix for Enterprise) από τα επίσημα STIX δεδομένα της MITRE
(github.com/mitre-attack/attack-stix-data). Το διαβάζει η σελίδα /mitre/ (layouts/mitre/taxonomy.html).

Μορφή: {"version": "20.1", "tactics": [[tactic_id, name, [[technique_id, name, [[sub_suffix, name], ...]], ...]], ...]}
Σειρά tactics: όπως στο matrix της MITRE. Techniques και sub-techniques: αλφαβητικά, όπως στο attack.mitre.org.
Χωρίς revoked και deprecated.

Στο τέλος ελέγχει ότι κάθε ID του data/mitre_microsoft.yaml υπάρχει ακόμα στο matrix,
ώστε μια νέα έκδοση του ATT&CK να μην αφήσει αντιστοίχιση σε ID που άλλαξε.

Τρέξιμο: python .github/scripts/mitre_matrix.py
"""
import json, re, sys, urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "mitre_matrix.json"
MAP = ROOT / "data" / "mitre_microsoft.yaml"

def ext(o):
    return next(r["external_id"] for r in o["external_references"] if r.get("source_name") == "mitre-attack")

def main():
    with urllib.request.urlopen(URL, timeout=120) as r:
        objs = json.load(r)["objects"]
    col = next(o for o in objs if o["type"] == "x-mitre-collection")
    matrix = next(o for o in objs if o["type"] == "x-mitre-matrix" and not o.get("revoked"))
    tactics = {o["id"]: o for o in objs if o["type"] == "x-mitre-tactic"}
    aps = [o for o in objs if o["type"] == "attack-pattern" and not o.get("revoked") and not o.get("x_mitre_deprecated")]
    out = []
    for ref in matrix["tactic_refs"]:
        t = tactics[ref]
        sn = t["x_mitre_shortname"]
        techs = [a for a in aps if any(p["kill_chain_name"] == "mitre-attack" and p["phase_name"] == sn for p in a.get("kill_chain_phases", []))]
        parents = sorted((a for a in techs if not a.get("x_mitre_is_subtechnique")), key=lambda a: a["name"])
        subs = [a for a in techs if a.get("x_mitre_is_subtechnique")]
        rows = []
        for p in parents:
            pid = ext(p)
            ss = sorted([ext(s).split(".")[1], s["name"]] for s in subs if ext(s).startswith(pid + "."))
            rows.append([pid, p["name"], ss])
        out.append([ext(t), t["name"], rows])
    data = {"version": col.get("x_mitre_version", ""), "tactics": out}
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    nt = sum(len(t[2]) for t in out); ns = sum(len(p[2]) for t in out for p in t[2])
    print(f"ATT&CK {data['version']}: {len(out)} tactics, {nt} techniques, {ns} sub-techniques -> {OUT.relative_to(ROOT)}")

    ids = {p[0] for t in out for p in t[2]} | {p[0] + "." + s[0] for t in out for p in t[2] for s in p[2]}
    mapped = set(re.findall(r'^\s+"(T\d{4}(?:\.\d{3})?)":', MAP.read_text(encoding="utf-8"), re.M)) if MAP.exists() else set()
    missing = sorted(mapped - ids)
    if missing:
        print("ΠΡΟΣΟΧΗ: αυτά τα IDs του data/mitre_microsoft.yaml δεν υπάρχουν πια στο matrix:", ", ".join(missing))
        sys.exit(1)
    print(f"Αντιστοίχιση Microsoft: {len(mapped)} IDs, όλα υπάρχουν στο matrix.")

if __name__ == "__main__":
    main()
