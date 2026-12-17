---
title: "Preview: Το αποτέλεσμα του attack disruption στο advanced hunting"
seoTitle: "Preview: Αποτέλεσμα του attack disruption στο hunting"
slug: "defender-xdr-attack-disruption-action-outcomes"
date: 2026-12-18T08:15:00+02:00
lastmod: 2026-12-18T08:15:00+02:00
draft: false
keywords:
  - automatic attack disruption
  - DisruptionAndResponseEvents
  - ActionRequestFailed
  - FailureReason
  - Microsoft Defender XDR advanced hunting
  - contain user contain device
  - αυτόματη απόκριση SOC
tags:
  - Microsoft Defender XDR
  - Automatic Attack Disruption
  - Advanced Hunting
  - Incident Response
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Ο πίνακας DisruptionAndResponseEvents δείχνει πλέον αν πέτυχε, απέτυχε ή παραλείφθηκε κάθε ενέργεια του automatic attack disruption, με το alert και τον λόγο αποτυχίας."
seoDescription: "DisruptionAndResponseEvents σε Preview: αποτέλεσμα κάθε ενέργειας του attack disruption, AlertId και FailureReason. Βρες τα κενά της αυτόματης απόκρισης."
summary: "Στηρίζεσαι στο automatic attack disruption να απομονώσει μια συσκευή ή να κλειδώσει έναν λογαριασμό τη στιγμή που μετράει. Τώρα το advanced hunting σου λέει αν το έκανε, και αν όχι, γιατί. Δες ποια queries τρέχεις για να βρεις τα κενά πριν από το επόμενο περιστατικό."
categories: ["Security Operations & XDR"]
releases:
  - "preview"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-xdr/media/autoad-results/activities-tab-status.png"
  alt: "Η καρτέλα Activities ενός incident στο Microsoft Defender portal με τη στήλη Policy status και καταστάσεις Active και Inactive για ενέργειες του attack disruption"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Αποτέλεσμα κάθε αιτήματος ενέργειας του attack disruption στο DisruptionAndResponseEvents, με AlertId και FailureReason"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-disruptionandresponseevents-table"
    verified: 2026-12-17
  - feature: "Ενέργειες σε συσκευές, λογαριασμούς, εφαρμογές και service principals στον ίδιο πίνακα"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-disruptionandresponseevents-table#disruptionandresponseevents-table-considerations"
    verified: 2026-12-17
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1021", "T1078", "M1047"]
---

Το automatic attack disruption είναι η δικλίδα που δουλεύει όταν δεν κοιτάει κανείς: απομονώνει μια συσκευή, περιορίζει έναν χρήστη ή απενεργοποιεί έναν λογαριασμό, ενώ η επίθεση εξελίσσεται. Το ερώτημα που ως τώρα δύσκολα απαντούσες ήταν το αντίστροφο: πόσες φορές το disruption **ήθελε** να κάνει κάτι και **δεν** το έκανε, και γιατί;

Από τον **Δεκέμβριο 2026**, σε **Preview**, ο πίνακας `DisruptionAndResponseEvents` του advanced hunting καταγράφει το **αποτέλεσμα κάθε αιτήματος ενέργειας** του automatic attack disruption, μαζί με το alert που το ξεκίνησε.

## Τι αλλάζει

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Preview. Ο ίδιος ο πίνακας είναι GA από τον Ιούνιο 2026, οι νέες στήλες και τιμές είναι σε Preview |
| Νέες τιμές `ReportType` | `ActionRequestSucceeded`, `ActionRequestFailed`, `ActionRequestSkipped` |
| Νέες στήλες | `AlertId`, `FailureReason`, `AccountObjectId`, `ApplicationId`, `ApplicationObjectId`, `ServicePrincipalObjectId` |
| `ActionType` | Της μορφής `<Action>Request<Outcome>`, π.χ. `ContainDeviceRequestSucceeded`, `DisableUserRequestFailed`, `IsolateDeviceRequestSkipped` |
| Εύρος | Ενέργειες σε συσκευές, λογαριασμούς χρηστών, εφαρμογές και άλλες οντότητες, όχι μόνο ελέγχους του Defender for Endpoint |
| Άδεια | Δεν αναφέρεται στην πηγή |

## Πώς διαβάζεις το αποτέλεσμα

**«Succeeded» σημαίνει «ξεκίνησε».** Η σελίδα το λέει ρητά: ένα επιτυχημένο αίτημα σημαίνει ότι η ενέργεια ξεκίνησε, όχι ότι η πολιτική εφαρμόστηκε σε κάθε συσκευή. Τι επιβλήθηκε πραγματικά το δείχνουν τα γεγονότα block και policy application των συσκευών, και το Action center κρατά την πλήρη εικόνα.

**Το `FailureReason` είναι η πιο χρήσιμη στήλη.** Οι τιμές που δίνει το Microsoft Learn:

| FailureReason | Τι σημαίνει για σένα |
|---|---|
| `ScenarioNotSupported` | Η ενέργεια δεν υποστηρίζεται για αυτή την οντότητα ή το σενάριο |
| `MDIIsNotEnabledOrConfigured` | Το Defender for Identity δεν είναι ενεργό ή ρυθμισμένο. Το disable λογαριασμών του attack disruption γίνεται με τις remediation actions του Defender for Identity |
| `TenantIsNotLicensed` | Ο tenant δεν έχει την απαιτούμενη άδεια |
| `IntegrationNotFound` | Λείπει απαραίτητη integration ή connector τρίτου |
| `UserIsExcludedFromAutomatedActions`, `DeviceIsExcludedFromAutomatedActions` | Ο χρήστης ή η συσκευή έχει εξαιρεθεί από τις αυτόματες ενέργειες |
| `UserAlreadyContained`, `DeviceAlreadyContained`, `IPAlreadyContained`, `IsolateDeviceAlreadyApplied` | Η προστασία ήταν ήδη ενεργή |
| `PolicyExtended` | Μια υπάρχουσα προστασία παρατάθηκε αντί να εφαρμοστεί ξανά |

Οι τέσσερις πρώτες γραμμές είναι κενά στη ρύθμισή σου. Οι εξαιρέσεις είναι αποφάσεις που κάποιος πήρε και που αξίζει να ξαναδείς. Οι υπόλοιπες είναι αναμενόμενες.

Το query του Microsoft Learn για τις ενέργειες που δεν ολοκληρώθηκαν:

```kusto
DisruptionAndResponseEvents
| where Timestamp > ago(30d)
| where ReportType in ("ActionRequestFailed", "ActionRequestSkipped")
| summarize Count = count() by ActionType, FailureReason
| order by Count desc
```

Με το `AlertId` ενώνεις τα γεγονότα με τους πίνακες `AlertInfo` και `AlertEvidence`, για να δεις ποιο alert ζήτησε κάθε ενέργεια. Η σελίδα [Details and results of an automatic attack disruption action](https://learn.microsoft.com/en-us/defender-xdr/autoad-results) έχει έτοιμο και αυτό το query.

## Τι κάνεις τώρα

1. Στο Defender portal, **Hunting → Advanced hunting**, τρέξε το query παραπάνω για τις τελευταίες 30 ημέρες.
2. Για κάθε `MDIIsNotEnabledOrConfigured`, `IntegrationNotFound` ή `TenantIsNotLicensed`, άνοιξε ενέργεια διόρθωσης: ρύθμιση του Defender for Identity, σύνδεση της integration, ή απόφαση για την άδεια.
3. Για κάθε `UserIsExcludedFromAutomatedActions` ή `DeviceIsExcludedFromAutomatedActions`, έλεγξε αν η εξαίρεση είναι ακόμα αναγκαία και ποιος την ενέκρινε.
4. Σε ένα incident με tag **Attack Disruption**, σύγκρινε τα γεγονότα του πίνακα με την καρτέλα **Activities**, φιλτραρισμένη σε **Performed by: AttackDisruption**, και με το **Action center**, για να μάθει η ομάδα πώς διαβάζονται μαζί.
5. Αν θέλεις συνεχή παρακολούθηση, κάνε το query custom detection που σε ειδοποιεί για νέα `ActionRequestFailed`.
6. Βάλε το αποτέλεσμα του query στη μηνιαία αναφορά του SOC προς τη διοίκηση.

> 📖 **Θέλεις όλη την εικόνα;** Πού μπαίνει το automatic attack disruption στην αλυσίδα μιας επίθεσης: **[Η αλυσίδα μιας επίθεσης σε 3D: πού τη σταματά το Microsoft Defender](/posts/alysida-epithesis-3d-microsoft-defender/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [24.στ](/kya-1689-2025/#24-στ):** περιοδική αξιολόγηση των διαδικασιών απόκρισης. Μετράς πόσες αυτόματες ενέργειες εκτελέστηκαν και γιατί απέτυχαν οι υπόλοιπες.
- **ΚΥΑ 1689/2025 [24.α](/kya-1689-2025/#24-α):** πλάνο ανίχνευσης και απόκρισης. Οι αυτόματες ενέργειες είναι μέρος του πλάνου, και τώρα έχεις στοιχεία για το αν δουλεύουν.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β) και [21.2.στ](/nis2/#21-2-στ):** χειρισμός περιστατικών και αξιολόγηση της αποτελεσματικότητας των μέτρων.
- **ISO/IEC 27001 [A.5.26](/iso-27001/#A-5-26) και [A.8.16](/iso-27001/#A-8-16):** response to information security incidents, monitoring activities.
- **GDPR [32.1.δ](/gdpr/#32-1-δ):** διαδικασία για τακτική δοκιμή και αξιολόγηση της αποτελεσματικότητας των μέτρων.

Τεκμήρια για τον ελεγκτή: το αποτέλεσμα του query ανά `FailureReason` για κάθε μήνα, η λίστα των εξαιρέσεων από automated actions με αιτιολόγηση και υπεύθυνο, και οι ενέργειες διόρθωσης που άνοιξαν από τα ευρήματα.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Details and results of an automatic attack disruption action](https://learn.microsoft.com/en-us/defender-xdr/autoad-results) · [What's new in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/whats-new). Η εικόνα του άρθρου είναι από τη σελίδα Details and results of an automatic attack disruption action και δείχνει την καρτέλα Activities, όχι τον πίνακα του advanced hunting. Στο αρχείο mc.merill.net δεν βρέθηκε ανακοίνωση του Message Center για αυτή την αλλαγή, από τις 11 έως τις 16 Δεκεμβρίου 2026. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 51/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w51/).

Τελευταίος έλεγχος στοιχείων: 17 Δεκ 2026.
