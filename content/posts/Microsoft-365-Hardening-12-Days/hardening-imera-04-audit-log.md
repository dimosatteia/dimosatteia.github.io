---
title: "12 ημέρες hardening, Ημέρα 4: Έλεγξε ότι το audit log γράφει"
seoTitle: "Hardening Ημέρα 4: Microsoft Purview Audit ενεργό"
slug: "hardening-imera-04-audit-log"
date: 2026-12-16T08:00:00+02:00
lastmod: 2026-12-16T08:00:00+02:00
draft: false
homeHighlight: true
weight: -24
keywords:
  - Microsoft Purview Audit
  - unified audit log
  - UnifiedAuditLogIngestionEnabled
  - Get-AdminAuditLogConfig
  - audit log retention 180 days
  - Microsoft 365 Business Premium auditing
tags:
  - Microsoft Purview
  - Audit
  - Logging
  - Incident Response
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 4 από 12: επιβεβαιώνεις ότι το unified audit log είναι ενεργό και πόσο κρατά τα αρχεία. Στα Business πακέτα δεν ανοίγει μόνο του."
seoDescription: "Έλεγξε και ενεργοποίησε το unified audit log στο Microsoft Purview: PowerShell, retention ανά άδεια και τεκμήρια για ΚΥΑ 1689/2025 και GDPR."
summary: "Σε ένα περιστατικό, η πρώτη ερώτηση είναι «τι έγινε και πότε». Αν το audit log δεν κατέγραφε, δεν υπάρχει απάντηση. Στα Microsoft 365 Business Basic, Standard και Premium το auditing δεν ανοίγει μόνο του. Σήμερα το ελέγχεις σε πέντε λεπτά."
categories: ["Security Operations & XDR"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-04-purview-audit-portal.webp"
  alt: "Η σελίδα Audit στο Microsoft Purview portal"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 4"
  relative: false
verification:
  - feature: "Microsoft Purview Audit (Standard): unified audit log"
    status: "Generally Available"
    license: "Audit (Standard) στις συνδρομές Microsoft 365 και Office 365· διατήρηση 180 ημερών, 1 έτος για Entra ID, Exchange, SharePoint και OneDrive με E5"
    source: "https://learn.microsoft.com/en-us/purview/audit-log-enable-disable"
    verified: 2026-12-16
mitre: ["M1047", "T1078.004", "T1070.008", "T1114.003"]
---

> 🎄 **Ημέρα 4 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Τις τρεις πρώτες ημέρες έκλεισες πόρτες. Σήμερα βεβαιώνεσαι ότι, αν κάποιος περάσει από μια πόρτα που δεν έκλεισες, θα το μάθεις. Το **unified audit log** του Microsoft 365 καταγράφει τι έκαναν χρήστες και διαχειριστές: ποιος έφτιαξε ένα inbox rule, ποιος άλλαξε μια πολιτική, ποιος κατέβασε αρχεία από το SharePoint.

Πολλοί υποθέτουν ότι αυτό λειτουργεί από μόνο του. Η Microsoft γράφει ότι το auditing είναι ενεργό από προεπιλογή στις enterprise συνδρομές, αλλά **όχι** στα Microsoft 365 Business Basic, Business Standard και Business Premium, ούτε σε unmanaged tenants με δωρεάν δοκιμές enterprise αδειών. Εκεί το ενεργοποιείς εσύ.

## Τι χρειάζεσαι

- **Ρόλος:** τον ρόλο **Audit Logs** στο Exchange Online. Τον έχουν από προεπιλογή οι role groups **Compliance Management** και **Organization Management**.
- **Exchange Online PowerShell** για τον έλεγχο.

## Βήμα 1: Έλεγξε με PowerShell

1. Άνοιξε PowerShell και συνδέσου στο Exchange Online:

   ```powershell
   Connect-ExchangeOnline
   ```

2. Τρέξε:

   ```powershell
   Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled
   ```

3. Αν βλέπεις `True`, το auditing είναι ενεργό. Αν βλέπεις `False`, πήγαινε στο Βήμα 2.

Τρέξε την εντολή στο **Exchange Online PowerShell**. Στο Security & Compliance PowerShell η ίδια ιδιότητα δείχνει πάντα `False`, ακόμα και όταν το auditing είναι ενεργό.

Τον ίδιο έλεγχο τον κάνεις και χωρίς PowerShell. Άνοιξε το [Microsoft Purview portal](https://purview.microsoft.com) και την κάρτα **Audit**. Αν δεν εμφανίζεται banner που σου προτείνει να ξεκινήσεις την καταγραφή, το auditing είναι ενεργό.

## Βήμα 2: Ενεργοποίησε το auditing, αν χρειάζεται

Από το portal:

1. Άνοιξε το [Microsoft Purview portal](https://purview.microsoft.com).
2. Επίλεξε την κάρτα **Audit**. Αν δεν φαίνεται, πάτα **View all solutions** και διάλεξε **Audit** από την ενότητα **Core**.
3. Αν το auditing δεν είναι ενεργό, βλέπεις banner που σου προτείνει να ξεκινήσεις την καταγραφή. Πάτα **Start recording user and admin activity**.

Ή από το PowerShell:

```powershell
Set-AdminAuditLogConfig -UnifiedAuditLogIngestionEnabled $true
```

Η ενεργοποίηση μπορεί να χρειαστεί έως 60 λεπτά, και τα γεγονότα μπορεί να γίνουν αναζητήσιμα μετά από μερικές ώρες.

## Βήμα 3: Μάθε πόσο καιρό κρατιούνται τα αρχεία

Η διάρκεια εξαρτάται από την άδεια κάθε χρήστη:

| Άδεια χρήστη | Διατήρηση από προεπιλογή |
|---|---|
| Office 365 E5 ή Microsoft 365 E5 (ή Purview Suite, ή E5 eDiscovery and Audit add-on) | 1 έτος για Entra ID, Exchange, SharePoint και OneDrive. Με audit log retention policies, έως 1 έτος και για άλλες υπηρεσίες |
| Κάθε άλλη άδεια Office 365 ή Microsoft 365 | 180 ημέρες |

Αν η πολιτική σου για τα logs ζητά περισσότερο από 180 ημέρες και δεν έχεις E5, χρειάζεσαι άλλη λύση, π.χ. εξαγωγή σε SIEM. Γράψ' το στο μητρώο κινδύνων.

## Πώς ελέγχεις ότι δουλεύει

Κάνε μια δοκιμαστική αναζήτηση με τις δικές σου ενέργειες:

1. Στο Purview, άνοιξε το **Audit** και τη σελίδα **Search**.
2. Στο **Date and time range (UTC)**, βάλε **Start** τη χθεσινή ημερομηνία και **End** τη σημερινή.
3. Στο **Users**, γράψε τον λογαριασμό σου και διάλεξέ τον από τη λίστα.
4. Στο **Search name**, δώσε ένα όνομα, π.χ. `Έλεγχος audit log`, και πάτα **Search**.
5. Η αναζήτηση δεν δείχνει αποτελέσματα αμέσως. Μπαίνει στη λίστα στο κάτω μέρος της σελίδας, πρώτα ως **Queued**, μετά ως **In progress**, και σε λίγα λεπτά ως **Completed**.
6. Όταν δεις **Completed**, πάτα το όνομα της αναζήτησης. Ανοίγει η λίστα με τα αποτελέσματα.

[![Μια αναζήτηση στο Audit του Microsoft Purview με κατάσταση Completed](/images/Hardening-12-Days/hardening-04-purview-audit-search-completed.webp)](/images/Hardening-12-Days/hardening-04-purview-audit-search-completed.webp)
> 📷 **Εικόνα 1:** Η αναζήτηση στη λίστα με κατάσταση **Completed**. Τα αποτελέσματα ανοίγουν με κλικ στο όνομά της.

Πρέπει να δεις τις ενέργειές σου, π.χ. τα sign-ins ή τις αλλαγές πολιτικών των προηγούμενων ημερών. Αν η λίστα είναι κενή, ενώ ξέρεις ότι έκανες αλλαγές, το auditing δεν καταγράφει και ξαναγυρνάς στο Βήμα 2.

[![Τα αποτελέσματα μιας αναζήτησης στο Audit του Microsoft Purview](/images/Hardening-12-Days/hardening-04-purview-audit-search-results.webp)](/images/Hardening-12-Days/hardening-04-purview-audit-search-results.webp)
> 📷 **Εικόνα 2:** Τα αποτελέσματα της αναζήτησης για το τελευταίο 24ωρο.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [24.γ](/kya-1689-2025/#24-γ):** καταγραφή δραστηριοτήτων σε συστήματα και εφαρμογές.
- **ΚΥΑ 1689/2025 [24.δ](/kya-1689-2025/#24-δ):** τήρηση των καταγραφών για προκαθορισμένο χρόνο.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β):** χειρισμός περιστατικών.
- **ISO/IEC 27001 [A.8.15](/iso-27001/#A-8-15):** logging.
- **GDPR [33.1](/gdpr/#33-1):** γνωστοποίηση παραβίασης. Χωρίς audit log δεν μπορείς να πεις τι επηρεάστηκε.

Τεκμήρια για τον ελεγκτή: η έξοδος του `Get-AdminAuditLogConfig` ή screenshot της σελίδας **Audit** χωρίς banner, με ημερομηνία, ένα δείγμα αναζήτησης στο Audit, και η τεκμηριωμένη διάρκεια διατήρησης ανά κατηγορία χρηστών.

**Αύριο, Ημέρα 5:** τα preset security policies του Defender for Office 365.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search) · [Manage audit log retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies).

Τελευταίος έλεγχος στοιχείων: 16 Δεκ 2026.
