---
title: "12 ημέρες hardening, Ημέρα 8: Τα standard protection ASR rules σε block"
seoTitle: "Hardening Ημέρα 8: ASR standard protection rules σε block"
slug: "hardening-imera-08-asr-rule-block"
date: 2026-12-20T08:00:00+02:00
lastmod: 2026-12-20T08:00:00+02:00
draft: false
homeHighlight: true
weight: -32
keywords:
  - attack surface reduction rules
  - standard protection rules
  - Block credential stealing from the Windows local security authority subsystem
  - Block abuse of exploited vulnerable signed drivers
  - Block persistence through WMI event subscription
  - AsrLsassCredentialTheftBlocked
tags:
  - Microsoft Defender for Endpoint
  - Attack Surface Reduction
  - ASR Rules
  - Endpoint Security
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 8 από 12: τα τρία standard protection ASR rules σε block, όπως προτείνει η Microsoft, με Intune και έλεγχο στο advanced hunting."
seoDescription: "Ενεργοποίησε τα standard protection ASR rules του Defender for Endpoint σε block: LSASS, vulnerable signed drivers, WMI persistence, με Intune και έλεγχο."
summary: "Τα attack surface reduction rules κόβουν συγκεκριμένες τεχνικές που χρησιμοποιεί το malware, όπως η κλοπή credentials από το LSASS. Από τα δεκαεννέα rules, τρία είναι τα «standard protection» και η Microsoft λέει ότι συνήθως μπαίνουν κατευθείαν σε block. Σήμερα ξεκινάς από αυτά."
categories: ["Endpoint & Device"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-08-intune-attack-surface-reduction-policies.webp"
  alt: "Οι πολιτικές Attack surface reduction στο Microsoft Intune admin center"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 8"
  relative: false
verification:
  - feature: "Attack surface reduction rules: standard protection rules"
    status: "Generally Available"
    license: "Microsoft Defender Antivirus για τα rules· κεντρική διαχείριση και reports μέσω Microsoft Defender for Endpoint"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference"
    verified: 2026-12-20
mitre: ["T1003.001", "T1204.002", "M1040", "M1043"]
---

> 🎄 **Ημέρα 8 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Τα **attack surface reduction (ASR) rules** του Microsoft Defender εμποδίζουν συμπεριφορές που χρησιμοποιεί το malware: ένα Office macro που ανοίγει PowerShell, ένα script που κατεβάζει εκτελέσιμο, ένα process που διαβάζει τη μνήμη του LSASS για να κλέψει credentials. Είναι μέρος του Microsoft Defender Antivirus και δουλεύουν σε κάθε έκδοση των Windows που το έχει.

Τα περισσότερα rules θέλουν πρώτα δοκιμή σε **Audit**, γιατί μπορεί να κόψουν νόμιμες εφαρμογές. Η Microsoft όμως ξεχωρίζει τρία ως **standard protection rules** και γράφει ότι συνήθως μπορείς να τα βάλεις σε **Block** χωρίς δοκιμή σε audit:

| Rule | GUID |
|---|---|
| Block abuse of exploited vulnerable signed drivers (Device) | `56a863a9-875e-4185-98a7-b882c64b5ce5` |
| Block credential stealing from the Windows local security authority subsystem | `9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2` |
| Block persistence through WMI event subscription | `e6db77e5-3df2-4cf1-b95a-636979351e5b` |

Για το τρίτο υπάρχει μια σημαντική εξαίρεση. Ο client του Microsoft Configuration Manager στηρίζεται πολύ στο WMI, οπότε η Microsoft προτείνει εκτεταμένη δοκιμή σε audit αν τον χρησιμοποιείς.

## Τι χρειάζεσαι

- **Άδεια:** τα ASR rules είναι λειτουργία του Microsoft Defender Antivirus. Την κεντρική διαχείριση, τα reports και τα alerts τα δίνει το Microsoft Defender for Endpoint. Για τη διαχείριση με Intune χρειάζεσαι και άδεια Intune.
- **Ρόλος:** Endpoint Security Manager στο Intune.
- **Microsoft Defender Antivirus σε active mode** στις συσκευές.

## Βήμα 1: Δες τι τρέχει σήμερα

Πριν αλλάξεις κάτι, δες την τρέχουσα κατάσταση σε μια συσκευή:

```powershell
Get-MpPreference | Select-Object AttackSurfaceReductionRules_Ids, AttackSurfaceReductionRules_Actions
```

Η έξοδος είναι δύσκολη στην ανάγνωση. Επικόλλησέ τη στον [Αποκωδικοποιητή ASR rules](/apokodikopoiisi-asr-rules/) για να δεις ποιο rule είναι σε ποια κατάσταση.

## Βήμα 2: Φτιάξε την πολιτική στο Intune

1. Άνοιξε το [Microsoft Intune admin center](https://intune.microsoft.com) και πήγαινε στο **Endpoint security → Attack surface reduction**.
2. Πάτα **Create policy**. Στο **Platform** διάλεξε **Windows**, στο **Profile** διάλεξε **Attack Surface Reduction Rules** και πάτα **Create**.
3. Δώσε όνομα, π.χ. `ASR-Standard-Protection-Block`.
4. Στο **Configuration settings**, βάλε:
   - **Block abuse of exploited vulnerable signed drivers (Device)**: **Block**
   - **Block credential stealing from the Windows local security authority subsystem**: **Block**
   - **Block persistence through WMI event subscription**: **Block**, ή **Audit** αν έχεις Configuration Manager
5. Στο **Assignments**, ξεκίνα από μια ομάδα δοκιμής, π.χ. τους υπολογιστές του IT. Μετά από μερικές ημέρες, άπλωσέ το σε όλους.
6. Πάτα **Create**.

[![Τα rules Block abuse of exploited vulnerable signed drivers και Block credential stealing from the Windows local security authority subsystem σε Block](/images/Hardening-12-Days/hardening-08-intune-asr-standard-protection-rules-block-a.webp)](/images/Hardening-12-Days/hardening-08-intune-asr-standard-protection-rules-block-a.webp)

[![Το rule Block persistence through WMI event subscription σε Block](/images/Hardening-12-Days/hardening-08-intune-asr-standard-protection-rules-block-b.webp)](/images/Hardening-12-Days/hardening-08-intune-asr-standard-protection-rules-block-b.webp)
> 📷 **Εικόνα 1:** Τα τρία standard protection rules σε **Block** στο **Configuration settings** της πολιτικής.

## Πώς ελέγχεις ότι δουλεύει

1. Σε μια συσκευή της ομάδας δοκιμής, ξανατρέξε το `Get-MpPreference` του Βήματος 1 και επικόλλησε την έξοδο στον αποκωδικοποιητή. Τα τρία rules πρέπει να είναι σε **Block**.
2. Στο [Microsoft Defender portal](https://security.microsoft.com), άνοιξε το **Advanced hunting** και τρέξε:

   ```kusto
   DeviceEvents
   | where Timestamp > ago(7d)
   | where ActionType startswith "Asr"
   | summarize Events = count() by ActionType, DeviceName
   | order by Events desc
   ```

   Για το rule του LSASS θα δεις `AsrLsassCredentialTheftAudited` ή `AsrLsassCredentialTheftBlocked`. Πολλά από αυτά τα γεγονότα είναι θόρυβος. Η Microsoft αναφέρει, για παράδειγμα, ότι οι ενημερώσεις του Google Chrome ζητούν πρόσβαση στο LSASS χωρίς λόγο. Το rule τις μπλοκάρει, αλλά ο Chrome ενημερώνεται κανονικά.

Το rule του LSASS δεν βγάζει EDR alerts ούτε ειδοποιήσεις στον χρήστη. Τα γεγονότα του τα βλέπεις μόνο με advanced hunting. Αν έχεις ενεργό το LSA protection ή το Credential Guard, το rule δεν δίνει επιπλέον προστασία, αλλά δεν βλάπτει.

[![Τα αποτελέσματα του query για ASR γεγονότα στο advanced hunting](/images/Hardening-12-Days/hardening-08-defender-advanced-hunting-asr-events.webp)](/images/Hardening-12-Days/hardening-08-defender-advanced-hunting-asr-events.webp)
> 📷 **Εικόνα 2:** Τα ASR γεγονότα της τελευταίας εβδομάδας στο **Advanced hunting**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [20.α](/kya-1689-2025/#20-α):** τεχνολογίες ανίχνευσης και εξουδετέρωσης κακόβουλου λογισμικού σε σταθμούς εργασίας και διακομιστές.
- **ΚΥΑ 1689/2025 [20.β](/kya-1689-2025/#20-β):** έλεγχος της εκτέλεσης εφαρμογών.
- **ΚΥΑ 1689/2025 [14.α](/kya-1689-2025/#14-α):** επιβολή ρυθμίσεων με κεντρικά εργαλεία.
- **Οδηγία NIS2 [21.2.ε](/nis2/#21-2-ε):** ασφάλεια στη συντήρηση των συστημάτων.
- **ISO/IEC 27001 [A.8.7](/iso-27001/#A-8-7) και [A.8.9](/iso-27001/#A-8-9):** protection against malware, configuration management.
- **GDPR [32.1.β](/gdpr/#32-1-β):** ακεραιότητα και ανθεκτικότητα των συστημάτων.

Τεκμήρια για τον ελεγκτή: export της πολιτικής από το Intune, η έξοδος του αποκωδικοποιητή από δείγμα συσκευών, και το αποτέλεσμα του query στο advanced hunting.

**Αύριο, Ημέρα 9:** tamper protection σε όλο τον tenant.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Attack surface reduction (ASR) rules overview](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-overview) · [Attack surface reduction frequently asked questions](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-faq) · [Attack surface reduction policy settings for endpoint security in Intune](https://learn.microsoft.com/en-us/intune/device-configuration/endpoint-security/ref-attack-surface-reduction-settings).

Τελευταίος έλεγχος στοιχείων: 20 Δεκ 2026.
