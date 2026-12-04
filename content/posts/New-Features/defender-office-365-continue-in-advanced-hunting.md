---
title: "New Feature: Continue in Advanced Hunting στο MDO"
seoTitle: "MDO: Continue in Advanced Hunting από Threat Explorer"
slug: "defender-office-365-continue-in-advanced-hunting"
date: 2026-12-04T08:15:00+02:00
lastmod: 2026-12-04T08:15:00+02:00
draft: false
keywords:
  - Microsoft Defender for Office 365
  - Continue in Advanced Hunting
  - Threat Explorer
  - Campaigns
  - advanced hunting email
  - phishing investigation
tags:
  - Microsoft Defender for Office 365
  - Microsoft Defender XDR
  - Advanced Hunting
  - Threat Explorer
  - Email Security
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Στο Defender for Office 365, το Continue in Advanced Hunting ανοίγει το advanced hunting με το πλαίσιο της έρευνας από το Threat Explorer ή τα Campaigns. Τι κάνει και πώς το βάζεις στο playbook."
seoDescription: "Continue in Advanced Hunting στο Defender for Office 365: από Threat Explorer και Campaigns στο advanced hunting χωρίς να ξαναγράφεις φίλτρα."
summary: "Μια έρευνα phishing ξεκινά στο Threat Explorer και συνεχίζει στο advanced hunting, όπου ως τώρα ξανάγραφες τα φίλτρα από την αρχή. Το νέο κουμπί μεταφέρει το πλαίσιο στο query. Δες τι ξέρουμε, τι δεν λέει η πηγή και πώς το αξιοποιείς."
categories: ["Email & Collaboration"]
releases:
  - "new-features"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-office-365/media/te-rtd-all-email-view.png"
  alt: "Η προβολή All email του Threat Explorer στο Microsoft Defender portal"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Continue in Advanced Hunting από Threat Explorer και Campaigns"
    status: "New Feature"
    license: "Threat Explorer και Campaigns: Defender for Office 365 Plan 2"
    source: "https://learn.microsoft.com/en-us/defender-office-365/defender-for-office-365-whats-new"
    verified: 2026-12-04
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1566", "T1566.002"]
---

Μια τυπική έρευνα phishing: ο χρήστης αναφέρει ένα μήνυμα, ανοίγεις το Threat Explorer, φιλτράρεις με αποστολέα και URL, βλέπεις πόσοι το έλαβαν και πόσοι έκαναν κλικ. Μετά θέλεις να δεις τι έγινε στις συσκευές τους ή στα sign-ins τους, και αυτό είναι δουλειά για το advanced hunting. Εκεί, μέχρι τώρα, ξανάγραφες σε KQL όσα είχες ήδη φιλτράρει.

Από τον **Δεκέμβριο 2026**, το Microsoft Defender for Office 365 έχει το κουμπί **Continue in Advanced Hunting**.

## Τι αλλάζει

Από το **Threat Explorer** ή τα **Campaigns**, επιλέγεις **Continue in Advanced Hunting** και ανοίγει το advanced hunting με το πλαίσιο της έρευνας, δηλαδή φίλτρα, entities και εύρος, ήδη μέσα στο query.

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Νέα δυνατότητα, στη σελίδα «What's new» του Δεκεμβρίου 2026, χωρίς τη σήμανση preview που η σελίδα βάζει στα preview |
| Από πού | Threat Explorer και Campaigns |
| Άδεια | Το Threat Explorer και τα Campaigns θέλουν Defender for Office 365 Plan 2 (π.χ. μέσω Microsoft 365 E5). Η άδεια για το ίδιο το κουμπί δεν αναφέρεται |
| Real-time detections (Plan 1) | Δεν αναφέρεται στην ανακοίνωση |

## Τι δεν ξέρουμε ακόμα

Η πηγή είναι μία παράγραφος στη σελίδα «What's new». Οι σελίδες του Microsoft Learn για το Threat Explorer και τα Campaigns δεν περιγράφουν ακόμα το κουμπί, ούτε πού ακριβώς βρίσκεται, ούτε ποια φίλτρα μεταφέρονται. Δεν λέει επίσης αν υπάρχει στο Real-time detections του Plan 1. Αν το δεις στο tenant σου, κράτα σημειώσεις για το τι μεταφέρθηκε, ώστε το playbook να γράφει ό,τι ισχύει στην πράξη.

## Τι κάνεις τώρα

1. Στο **Email & collaboration → Explorer**, άνοιξε την προβολή **All email** και φίλτραρε ένα πρόσφατο phishing που έχεις ήδη ερευνήσει.
2. Επίλεξε **Continue in Advanced Hunting** και σύγκρινε το query με τα φίλτρα που είχες βάλει.
3. Πρόσθεσε στο query join με πίνακες συσκευών ή sign-ins, π.χ. για τους παραλήπτες που έκαναν κλικ, για να δεις τι έγινε μετά.
4. Αν το query αξίζει να τρέχει συνέχεια, αποθήκευσέ το ή κάν' το custom detection rule.
5. Κάνε το ίδιο από το **Email & collaboration → Campaigns** για μια καμπάνια που στόχευσε τον οργανισμό σου.
6. Ενημέρωσε το playbook phishing: βήμα «μετάβαση στο advanced hunting» με το νέο κουμπί.

> 📖 **Θέλεις όλη την εικόνα;** Πώς δουλεύει το Defender for Office 365, από τις πολιτικές ως την έρευνα: **[Microsoft Defender for Office 365: Από τις preset policies στην προχωρημένη παραμετροποίηση](/posts/microsoft-defender-up-close-series/microsoft-defender-for-office-365-deep-dive/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [24.ε](/kya-1689-2025/#24-ε):** τακτικός έλεγχος των καταγραφών για ύποπτη δραστηριότητα. Η γρηγορότερη μετάβαση από το email στις υπόλοιπες καταγραφές κάνει τον έλεγχο πληρέστερο.
- **ΚΥΑ 1689/2025 [20.γ](/kya-1689-2025/#20-γ):** φιλτράρισμα και έλεγχος των email για κακόβουλα μηνύματα. Τα queries που προκύπτουν μπορούν να γίνουν detections.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β):** χειρισμός περιστατικών.
- **ISO/IEC 27001 [A.5.25](/iso-27001/#A-5-25) και [A.8.16](/iso-27001/#A-8-16):** assessment and decision on information security events, monitoring activities.
- **GDPR [33.1](/gdpr/#33-1):** για να γνωστοποιήσεις μια παραβίαση εντός 72 ωρών, πρέπει να ξέρεις γρήγορα ποιοι επηρεάστηκαν.

Τεκμήρια για τον ελεγκτή: το ενημερωμένο playbook phishing, ένα παράδειγμα έρευνας με το query που προέκυψε, και τα custom detections που δημιουργήθηκαν από αυτό.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Campaigns in Microsoft Defender for Office 365](https://learn.microsoft.com/en-us/defender-office-365/campaigns) · [About Threat Explorer and Real-time detections in Microsoft Defender for Office 365](https://learn.microsoft.com/en-us/defender-office-365/threat-explorer-real-time-detections-about). Στο αρχείο mc.merill.net δεν βρέθηκε ανακοίνωση του Message Center για τη δυνατότητα, στις αναρτήσεις από τις 27 Νοεμβρίου έως τις 4 Δεκεμβρίου 2026. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 49/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/).

Τελευταίος έλεγχος στοιχείων: 4 Δεκ 2026.
