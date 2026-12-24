---
title: "Preview: SOCHealth, η υγεία των αυτοματισμών στο Defender"
seoTitle: "Preview: SOCHealth για την υγεία των αυτοματισμών"
slug: "defender-xdr-sochealth-automation-health"
date: 2026-12-25T08:20:00+02:00
lastmod: 2026-12-25T08:20:00+02:00
draft: true
keywords:
  - SOCHealth
  - Microsoft Defender XDR advanced hunting
  - υγεία αυτοματισμών SOC
  - playbooks Defender
  - automation rules αποτυχίες
  - custom detection rule
  - SentinelHealth
tags:
  - Microsoft Defender XDR
  - Advanced Hunting
  - SOC Automation
  - Microsoft Sentinel
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Ο νέος πίνακας SOCHealth του advanced hunting δείχνει αν πέτυχαν τα actions και τα playbooks του Defender, γιατί απέτυχαν και ποια περιμένουν έγκριση."
seoDescription: "SOCHealth σε Preview: εκτελέσεις, αποτυχίες και εκκρεμείς εγκρίσεις των αυτοματισμών του Defender σε έναν πίνακα, με έτοιμο alert rule για τις αποτυχίες."
summary: "Ένα playbook που αποτυγχάνει σιωπηλά αφήνει την απόκριση μισή χωρίς να το καταλάβει κανείς. Ο νέος πίνακας SOCHealth καταγράφει κάθε εκτέλεση των αυτοματισμών του Defender, το αποτέλεσμα και τον λόγο αποτυχίας. Δες τι καλύπτει, τι όχι, και πώς φτιάχνεις alert για τις αποτυχίες."
categories: ["Security Operations & XDR"]
releases:
  - "preview"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-xdr/media/custom-detection-rules/ah-dynamic-alert.png"
  alt: "Ο οδηγός δημιουργίας custom detection rule στο Microsoft Defender portal, με τα πεδία δυναμικού τίτλου και περιγραφής του alert"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Πίνακας SOCHealth στο advanced hunting για actions και playbooks που τρέχουν ως Microsoft Defender actions"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-sochealth-table"
    verified: 2026-12-24
  - feature: "Παρακολούθηση της υγείας των αυτοματισμών και alert για τις αποτυχίες"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/sochealth-monitor-automation"
    verified: 2026-12-24
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["M1047"]
---

Το SOC σου στηρίζεται όλο και περισσότερο σε ενέργειες που γίνονται χωρίς άνθρωπο: automation rules, playbooks, agents, automatic attack disruption. Όταν μία από αυτές αποτυγχάνει, ή περιμένει έγκριση που δεν έρχεται ποτέ, η απόκριση μένει μισή και συνήθως δεν το μαθαίνει κανείς. Ως τώρα δεν είχες ένα σημείο να δεις τι έτρεξε και αν δούλεψε.

Από τον **Δεκέμβριο 2026**, σε **Preview**, ο νέος πίνακας **`SOCHealth`** του advanced hunting συγκεντρώνει την υγεία αυτών των εκτελέσεων.

## Τι αλλάζει

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Preview. Στήλες, τιμές και συμπεριφορά μπορεί να αλλάξουν πριν από το GA |
| Τι καλύπτει σήμερα | Actions και playbooks που τρέχουν ως Microsoft Defender actions (`ResourceType` = `DefenderAction`) |
| Ποιος τα ξεκινά | Χρήστης, automation rule, detection rule, agent, automatic attack disruption ή άλλη ενέργεια |
| Τι δεν καλύπτει | Playbooks που τρέχουν μέσω του connector του Microsoft Sentinel. Αυτά συνεχίζουν στον `SentinelHealth` |
| Ενεργοποίηση | Δεν χρειάζεται. Οι εγγραφές ξεκινούν όταν ο πίνακας φτάσει στο tenant, χωρίς παλαιότερα δεδομένα |
| Διατήρηση | 90 ημέρες. Το advanced hunting API κοιτά 30 ημέρες από προεπιλογή |
| Ορατότητα | Όλο το tenant. Όποιος τρέχει advanced hunting βλέπει όλες τις εγγραφές |
| Διαθεσιμότητα | Όχι σε US government ή sovereign clouds |
| Άδεια | Δεν αναφέρεται στην πηγή. Χρειάζεσαι πρόσβαση στο advanced hunting, και για το alert rule δικαίωμα διαχείρισης custom detections |

## Πώς διαβάζεις τον πίνακα

**Μία εκτέλεση, πολλές εγγραφές.** Μια ενέργεια γράφει συνήθως μια εγγραφή `Running` και μετά την τελική. Αν θέλει έγκριση, γράφει πρώτα `Pending`. Όλες έχουν το ίδιο `OperationId`. Επειδή σπάνια μια εγγραφή μπορεί να έρθει δύο φορές, μετράς εκτελέσεις με `dcount(OperationId)` και όχι γραμμές.

**Το `Status` για φίλτρα, το `Reason` για τη διάγνωση.** Το `Status` είναι `Success`, `Failure` ή `Informational`. Το `Reason` λέει τι ακριβώς έγινε. Μερικές τιμές που αξίζει να ξέρει η βάρδια:

| Reason | Τι κάνεις |
|---|---|
| `Pending` | Η ενέργεια περιμένει έγκριση. Εγκρίνεις ή απορρίπτεις εκεί που ζητήθηκε |
| `Expired` | Το αίτημα έληξε χωρίς απόφαση και η ενέργεια δεν έτρεξε. Τη ζητάς ξανά |
| `PlaybookDisabled` | Το playbook είναι κλειστό. Το ανοίγεις ή διορθώνεις το automation rule |
| `AuthenticationError` | Η υπηρεσία-στόχος απέρριψε την ταυτότητα. Ελέγχεις ταυτότητα και δικαιώματα της ενέργειας |
| `IntegrationNotFound`, `IntegrationUnauthorized`, `IntegrationForbidden` | Πρόβλημα στη σύνδεση με integration τρίτου. Ελέγχεις το integration profile και τα credentials |
| `Timeout`, `TooManyRetries`, `RateLimitExceeded` | Πριν την ξανατρέξεις, ελέγχεις στο σύστημα-στόχο αν έγινε μερική αλλαγή |

**Το `AdditionalFields` λέει ποιος και πού.** Το `Caller.Type` δείχνει τι ξεκίνησε την ενέργεια, και το `InputContext` σε ποιο alert, incident ή case έτρεξε.

Το query του Microsoft Learn για τις αποτυχίες των τελευταίων 24 ωρών:

```kusto
SOCHealth
| where TimeGenerated > ago(24h)
| where ResourceType == "DefenderAction"
| where Status == "Failure"
| project TimeGenerated, ResourceKind, ResourceName, Reason, Description,
    CallerType = tostring(AdditionalFields.Caller.Type),
    CallerName = tostring(AdditionalFields.Caller.Name),
    InputType = tostring(AdditionalFields.InputContext.ResourceType),
    InputId = tostring(AdditionalFields.InputContext.ResourceId),
    OperationId
| order by TimeGenerated desc
```

## Τι κάνεις τώρα

1. Στο Defender portal, **Hunting → Advanced hunting**, βρες τον `SOCHealth` κάτω από **Health** στο schema και τρέξε το query για τις αποτυχίες.
2. Τρέξε και τα queries του Microsoft Learn για τις ενέργειες που περιμένουν έγκριση και για τα automation rules με τις περισσότερες αποτυχίες. Ξεκίνα από τα `Expired` και `PlaybookDisabled`.
3. Φτιάξε το έτοιμο alert της σελίδας [Monitor automation health](https://learn.microsoft.com/en-us/defender-xdr/sochealth-monitor-automation#get-notified-when-automation-fails): από το query επιλέγεις **Create detection rule**, **Frequency** **Every hour**, δικό σου τίτλο όπως `{{ResourceName}} failed: {{Reason}}`, και αφαιρείς το entity mapping που προτείνει ο οδηγός για το `ResourceId`.
4. Στα **Incident settings** του rule, σκέψου το **Exclude from correlation** και ομαδοποίησε τα alerts του rule σε ένα incident ανά 24 ώρες.
5. Αν χρησιμοποιείς και τον `SentinelHealth`, ένωσε τους δύο πίνακες με `union`, όπως δείχνει η σελίδα, για να έχεις μία εικόνα.
6. Θυμήσου ότι όποιος τρέχει advanced hunting βλέπει όλες τις εγγραφές. Έλεγξε αν αυτό είναι αποδεκτό για το `Description` και τα ονόματα των playbooks σου.

> 📖 **Θέλεις όλη την εικόνα;** Πώς δουλεύει ο αυτοματισμός της απόκρισης στο Defender: **[Microsoft Defender AIR: Πώς το Automated Investigation & Response Αλλάζει το SOC](/posts/microsoft-defender-air-automated-investigation-response/)**. Για το αποτέλεσμα των ενεργειών του attack disruption: **[Preview: Το αποτέλεσμα του attack disruption στο advanced hunting](/posts/previews/defender-xdr-attack-disruption-action-outcomes/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [24.ε](/kya-1689-2025/#24-ε):** κατάλληλα όρια και συνθήκες ειδοποίησης όταν ο έλεγχος είναι αυτοματοποιημένος. Το custom detection σε ειδοποιεί όταν ο ίδιος ο αυτοματισμός αποτυγχάνει.
- **ΚΥΑ 1689/2025 [24.στ](/kya-1689-2025/#24-στ):** περιοδική αξιολόγηση των διαδικασιών απόκρισης. Μετράς πόσες αυτόματες ενέργειες πέτυχαν και γιατί απέτυχαν οι υπόλοιπες.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β) και [21.2.στ](/nis2/#21-2-στ):** χειρισμός περιστατικών και αξιολόγηση της αποτελεσματικότητας των μέτρων.
- **ISO/IEC 27001 [A.5.26](/iso-27001/#A-5-26) και [A.8.16](/iso-27001/#A-8-16):** response to information security incidents, monitoring activities.
- **GDPR [32.1.δ](/gdpr/#32-1-δ):** διαδικασία για τακτική δοκιμή και αξιολόγηση της αποτελεσματικότητας των μέτρων.

Τεκμήρια για τον ελεγκτή: το custom detection rule για τις αποτυχίες και τα incidents που άνοιξε, το μηνιαίο σύνολο εκτελέσεων ανά `Status` και `Reason`, και οι διορθώσεις σε playbooks και integrations που προέκυψαν από τα ευρήματα.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Monitor SOCHealth in the Microsoft Defender portal (preview)](https://learn.microsoft.com/en-us/defender-xdr/sochealth-overview) · [Create custom detection rules in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/custom-detection-rules) · [What's new in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/whats-new). Οι σελίδες του SOCHealth δεν έχουν εικόνα. Η εικόνα του άρθρου είναι από τη σελίδα Create custom detection rules και δείχνει τα πεδία του δυναμικού τίτλου του alert, που χρησιμοποιεί το βήμα 3. Το αρχείο mc.merill.net δεν ήταν προσβάσιμο στον έλεγχο αυτής της εβδομάδας, οπότε δεν ελέγχθηκε αν υπάρχει ανακοίνωση του Message Center. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 52/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w52/).

Τελευταίος έλεγχος στοιχείων: 24 Δεκ 2026.
