---
title: "Preview: Νέο network protection στο MDE για Linux"
seoTitle: "Preview: Νέο network protection στο MDE για Linux"
slug: "defender-endpoint-linux-new-network-protection"
date: 2026-12-18T08:05:00+02:00
lastmod: 2026-12-18T08:05:00+02:00
draft: false
keywords:
  - Microsoft Defender for Endpoint Linux
  - network protection Linux
  - eBPF Defender for Endpoint
  - legacy network protection Linux deprecation
  - DnsQueryResponse DeviceEvents
  - DeviceNetworkEvents RemoteUrl Linux
  - DNS tunnelling ανίχνευση
tags:
  - Microsoft Defender for Endpoint
  - Linux
  - Network Security
  - Advanced Hunting
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Το Defender for Endpoint για Linux παίρνει νέο network protection με eBPF, ανοιχτό από προεπιλογή, και το παλιό αποσύρεται. Τι καταγράφει, τι δεν κάνει ακόμα και τι αλλάζεις στο mdatp_managed.json."
seoDescription: "Νέο network protection με eBPF στο MDE για Linux: συνδέσεις και DNS με process, απόσυρση του παλιού ως 31/1/2027 και τι αλλάζεις στο JSON."
summary: "Οι Linux servers σου μιλούν με τον έξω κόσμο και ως τώρα έβλεπες λίγα από αυτά. Το νέο network protection του Defender for Endpoint καταγράφει κάθε εξερχόμενη σύνδεση και DNS query με το process πίσω του, χωρίς ρύθμιση. Το παλιό αποσύρεται, οπότε έλεγξε πώς το είχες ανοίξει."
categories: ["Endpoint & Device"]
releases:
  - "preview"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-xdr/media/advanced-hunting-query-builder/18-hunt-for-ips.png"
  alt: "Αποτελέσματα advanced hunting με επιτυχημένες συνδέσεις δικτύου προς μια συγκεκριμένη διεύθυνση IP"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Νέο network protection για Linux (σελίδα «What's new», Δεκέμβριος 2026)"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux"
    verified: 2026-12-17
  - feature: "Ανίχνευση ύποπτων εξερχόμενων συνδέσεων και αναζήτηση ιστορικού σε IPs και domains, από την 101.26072.0004"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux#supported-capabilities"
    verified: 2026-12-17
  - feature: "Ανίχνευση ύποπτης DNS δραστηριότητας, στα Insiders-Slow και Insiders-Fast channels"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux#supported-capabilities"
    verified: 2026-12-17
  - feature: "Παλιό network protection για Linux: χωρίς υποστήριξη από την 101.27012.*"
    status: "Retirement"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux#deprecation-of-the-legacy-network-protection-feature"
    verified: 2026-12-17
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1071.001", "M1047"]
---

Ένας Linux server που έχει παραβιαστεί σχεδόν πάντα «μιλάει» προς τα έξω: κατεβάζει εργαλεία, παίρνει εντολές από έναν C2 server ή στέλνει δεδομένα, συχνά κρυμμένα μέσα σε DNS queries. Για να το δεις, χρειάζεσαι δύο πράγματα: ποια σύνδεση έγινε και ποιο process την έκανε. Το παλιό network protection για Linux, σε preview, το προσπαθούσε με deep packet inspection, που σύμφωνα με τη Microsoft μπορεί να βαραίνει τους servers.

Από τον **Δεκέμβριο 2026**, σε **Preview**, το Microsoft Defender for Endpoint για Linux έχει **νέο network protection**. Χρησιμοποιεί eBPF, είναι ανοιχτό από προεπιλογή και δεν θέλει καμία ρύθμιση.

## Τι αλλάζει

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Preview στη σελίδα «What's new» (Δεκέμβριος 2026). Στη σελίδα της δυνατότητας, οι δύο πρώτες δυνατότητες είναι GA και η τρίτη Public Preview (βλ. παρακάτω) |
| Έκδοση | Defender for Endpoint `101.26072.0004` ή νεότερη |
| Ρύθμιση | Καμία. Ανοιχτό από προεπιλογή, ανεξάρτητο από τη ρύθμιση Network protection |
| Μπλοκάρισμα | Όχι ακόμα. Η Microsoft αναφέρει ότι το μπλοκάρισμα custom indicators για IP και domain είναι προγραμματισμένο για μελλοντικές εκδόσεις |
| Παλιό network protection | Χωρίς υποστήριξη από την έκδοση `101.27012.*` |
| Άδεια | Δεν αναφέρεται για τη δυνατότητα. Για onboarding σε Linux: servers με Defender for Servers Plan 1 ή Plan 2, Defender for Endpoint for servers ή Defender for Business servers, desktops με Defender for Endpoint P2 |

Οι τρεις δυνατότητες, όπως τις δίνει η σελίδα:

- **Ανίχνευση ύποπτων εξερχόμενων συνδέσεων** (Generally Available): alerts και incidents, και ποιο process μιλά με ποιο domain ή IP.
- **Αναζήτηση ιστορικής επικοινωνίας με κακόβουλα IPs και domains** (Generally Available): ψάχνεις στο παρελθόν, ακόμα κι αν η πληροφορία για την απειλή ήρθε μετά τη σύνδεση.
- **Ανίχνευση ύποπτης DNS δραστηριότητας** (Public Preview, μόνο στα Insiders-Slow και Insiders-Fast channels): DNS-based C2, DNS tunnelling και πιθανή διαρροή δεδομένων, με το process που έκανε κάθε query.

Το Microsoft 365 E3 περιλαμβάνει μόνο Defender for Endpoint Plan 1, που δεν αναφέρεται ως επιλογή για Linux στη σελίδα των προϋποθέσεων.

## Πού βρίσκεις τα δεδομένα

Το advanced hunting κρατά έως 30 ημέρες raw δεδομένα από προεπιλογή.

- **Συνδέσεις:** στον πίνακα `DeviceNetworkEvents`, με `RemoteUrl`, IP, port και initiating process.
- **DNS απαντήσεις (preview):** στον πίνακα `DeviceEvents`, με `ActionType == "DnsQueryResponse"`. Τα `DnsQueryString`, `ResponseCode`, `ClientProcessName` και `ClientProcessId` είναι μέσα στη στήλη `AdditionalFields`. Δεν θα τα βρεις στον `DeviceNetworkEvents`.

Το Microsoft Learn δίνει έτοιμο query για το πιο συνηθισμένο σενάριο: μια αναφορά απειλής σού δίνει ένα domain και μια IP, και θέλεις να μάθεις αν κάποιος Linux server μίλησε μαζί τους τις τελευταίες 30 ημέρες.

```kusto
let IocDomains = dynamic(["malicious-domain.example"]);
let IocIPs = dynamic(["203.0.113.10"]);
let LinuxDevices = DeviceInfo
    | where Timestamp > ago(30d)
    | where OSPlatform == "Linux"
    | distinct DeviceId;
DeviceNetworkEvents
| where Timestamp > ago(30d)
| where DeviceId in (LinuxDevices)
| where RemoteIP in (IocIPs) or RemoteUrl has_any (IocDomains)
| summarize FirstSeen = min(Timestamp), LastSeen = max(Timestamp),
    Connections = count()
    by DeviceName, InitiatingProcessFileName, InitiatingProcessCommandLine,
    RemoteUrl, RemoteIP, RemotePort
| order by LastSeen desc
```

## Η απόσυρση του παλιού network protection

Η σελίδα χωρίζει τρεις περιπτώσεις, ανάλογα με το πώς ανοίχτηκε το παλιό network protection:

| Πώς ανοίχτηκε | Τι κάνεις |
|---|---|
| Από τη Microsoft, από το backend (μέσω Sense) | Τίποτα. Η Microsoft το κλείνει ως τις **31 Ιανουαρίου 2027** |
| Με managed configuration (JSON) | Βγάζεις τη ρύθμιση network protection από το `mdatp_managed.json` **πριν** αναβαθμίσεις στην `101.27012.*` |
| Με πολιτική στο Defender portal | Η ρύθμιση δεν εφαρμόζεται στο Linux, οπότε δεν έχει αποτέλεσμα. Τη βάζεις **Not configured** |

Οι νέες δυνατότητες δεν εξαρτώνται από την παλιά ρύθμιση, οπότε αν τη βγάλεις δεν χάνεις τίποτα. Η Microsoft προτείνει να τη βγάλεις και από το portal και από το managed configuration.

## Τι κάνεις τώρα

1. Βρες ποιοι Linux servers και desktops έχουν το παλιό network protection στο `mdatp_managed.json`. Ψάξε στο αποθετήριο του Ansible, Puppet, Chef ή όποιου εργαλείου μοιράζει τη ρύθμιση.
2. Βγάλε τη ρύθμιση από το JSON και μοίρασε το νέο αρχείο πριν από οποιαδήποτε αναβάθμιση στην `101.27012.*`.
3. Στο Defender portal, στη σελίδα **Endpoint security policies**, καρτέλα **Linux policies**, βάλε τη ρύθμιση Network protection σε **Not configured** σε όποια πολιτική την έχει.
4. Ανέβασε τους agents στην `101.26072.0004` ή νεότερη. Σε δείγμα συσκευών τρέξε `mdatp health --field app_version`, `mdatp health --field release_ring` και `mdatp health --field healthy`.
5. Τρέξε στο advanced hunting το query παραπάνω με ένα δοκιμαστικό domain που ξέρεις ότι επισκέπτονται οι servers σου, για να βεβαιωθείς ότι έρχονται τα γεγονότα.
6. Αν θέλεις την ανίχνευση DNS από τώρα, βάλε μια μικρή ομάδα δοκιμής στο Insiders-Slow channel. Μην το κάνεις σε παραγωγή χωρίς να το περάσεις από τη διαχείριση αλλαγών.

> 📖 **Θέλεις όλη την εικόνα;** Πώς δουλεύει το Defender for Endpoint, από το onboarding ως την απόκριση: **[Microsoft Defender for Endpoint: Μια πρακτική περιήγηση](/posts/microsoft-defender-up-close-series/microsoft-defender-for-endpoint-deep-dive/)**. Και για τη μνήμη των Linux processes: **[Generally Available: Memory scan στο MDE για Linux](/posts/generally-available/defender-endpoint-linux-memory-scan/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [24.γ](/kya-1689-2025/#24-γ):** καταγραφή δραστηριοτήτων σε διακομιστές. Κάθε εξερχόμενη σύνδεση και DNS query καταγράφεται με το process που την ξεκίνησε. **[24.ε](/kya-1689-2025/#24-ε):** τακτικός έλεγχος των καταγραφών, με τις ανιχνεύσεις της Microsoft να βγάζουν alerts για C2 και διαρροή.
- **ΚΥΑ 1689/2025 [19.θ](/kya-1689-2025/#19-θ):** ασφάλεια του DNS. Η ανίχνευση DNS tunnelling καλύπτει ένα κανάλι που συχνά μένει χωρίς παρακολούθηση.
- **ΚΥΑ 1689/2025 [14.δ](/kya-1689-2025/#14-δ):** αξιολόγηση της παραμετροποίησης όταν βγαίνουν νέες εκδόσεις. Η παλιά ρύθμιση βγαίνει από το baseline πριν από την `101.27012.*`.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β):** χειρισμός περιστατικών. Βλέπεις αν ένας server μίλησε με γνωστή υποδομή επιτιθέμενου, ακόμα και αναδρομικά.
- **ISO/IEC 27001 [A.8.9](/iso-27001/#A-8-9), [A.8.15](/iso-27001/#A-8-15), [A.8.16](/iso-27001/#A-8-16) και [A.8.20](/iso-27001/#A-8-20):** configuration management, logging, monitoring activities και ασφάλεια δικτύων.
- **GDPR [32.1.β](/gdpr/#32-1-β):** εμπιστευτικότητα των συστημάτων επεξεργασίας. Η ανίχνευση διαρροής μέσω DNS αφορά άμεσα servers με προσωπικά δεδομένα.

Τεκμήρια για τον ελεγκτή: το `mdatp_managed.json` πριν και μετά την αφαίρεση της παλιάς ρύθμισης, με ημερομηνία και αριθμό αλλαγής, η λίστα των Linux συσκευών με την έκδοση του agent, ένα αποτέλεσμα του query αναζήτησης IOC, και η καταγραφή του ποιες συσκευές είναι στο Insiders-Slow channel και γιατί.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Prerequisites for Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites). Η σελίδα του Microsoft Learn για το network protection σε Linux δεν έχει screenshot, γι' αυτό η εικόνα του άρθρου είναι γενικό παράδειγμα αναζήτησης συνδέσεων προς μια IP στο advanced hunting, από τη σελίδα [Build hunting queries using guided mode](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-query-builder), και όχι από συσκευή Linux. Στο αρχείο mc.merill.net δεν βρέθηκε ανακοίνωση του Message Center για αυτή την αλλαγή, από τις 11 έως τις 16 Δεκεμβρίου 2026. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 51/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w51/).

Τελευταίος έλεγχος στοιχείων: 17 Δεκ 2026.
