---
title: "Generally Available: Η έκδοση 101.26102.0009 του MDE για macOS"
seoTitle: "GA: MDE για macOS 101.26102.0009, τι αλλάζει"
slug: "defender-endpoint-macos-101-26102-0009"
date: 2027-01-01T08:15:00+02:00
lastmod: 2027-01-01T08:15:00+02:00
draft: true
keywords:
  - Microsoft Defender for Endpoint macOS
  - 101.26102.0009
  - macOS process exclusions
  - managed preferences MDM profiles
  - com.microsoft.wdav
  - AI agent runtime protection macOS
tags:
  - Microsoft Defender for Endpoint
  - macOS
  - Endpoint Security
  - Configuration Management
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Η έκδοση 101.26102.0009 του Defender for Endpoint για macOS είναι GA: process exclusions ανά σενάριο, ρυθμίσεις σε πολλά MDM profiles και Node.js στο TVM inventory."
seoDescription: "MDE για macOS 101.26102.0009 σε GA: process exclusions ανά σενάριο, managed preference keys σε πολλά MDM profiles, Node.js στο inventory. Πώς τη δοκιμάζεις."
summary: "Η έκδοση του Δεκεμβρίου του Defender for Endpoint για macOS φέρνει process exclusions ανά σενάριο και επιτρέπει να μοιράσεις τις ρυθμίσεις του Defender σε πολλά MDM profiles. Δες τι αλλάζει στη διαχείριση των Mac σου και πώς τη βγάζεις πρώτα σε ομάδα δοκιμής."
categories: ["Endpoint & Device"]
releases:
  - "generally-available"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-endpoint/media/mdatp-37-exclusions.png"
  alt: "Η σελίδα διαχείρισης εξαιρέσεων στην εφαρμογή Microsoft Defender για macOS"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Defender for Endpoint για macOS, έκδοση 101.26102.0009 (release version 20.126102.9.0)"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases#macos--december-2026--101261020009"
    verified: 2026-12-31
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["M1049", "M1051", "M1054"]
---

Στα Mac η διαχείριση του Defender for Endpoint γίνεται με MDM profiles, και δύο σημεία ήταν συχνά δύσκολα: οι εξαιρέσεις διεργασιών που ήταν πιο πλατιές απ' όσο χρειαζόταν, και οι ρυθμίσεις που έπρεπε να χωρέσουν σε ένα profile. Η σελίδα αντιμετώπισης προβλημάτων του Microsoft Learn γράφει ότι το macOS συγχωνεύει σωστά μόνο το πρώτο επίπεδο των profiles, οπότε δεν μπορούσες να μοιράσεις π.χ. τις ρυθμίσεις του `antivirusEngine` σε δύο profiles για το `com.microsoft.wdav`.

Η έκδοση **101.26102.0009** του Δεκεμβρίου 2026 είναι **Generally Available**, σύμφωνα με τη σελίδα «What's new» του Defender for Endpoint, και αγγίζει και τα δύο.

## Τι αλλάζει

| Στοιχείο | Τι λένε οι release notes |
|---|---|
| Φάση | GA, Δεκέμβριος 2026 |
| Εκδόσεις | Release 20.126102.9.0, engine 1.1.26100.9000, signature 1.463.291.0 |
| Antivirus | Επέκταση του Behavior Monitoring και του managed agent scanning, υποστήριξη για **scenario-scoped process exclusions**, βελτιώσεις στην απόδοση και την αξιοπιστία του scanning |
| Management | Υποστήριξη για **dot-separated managed preference keys**, ώστε να μοιράζεις τις ρυθμίσεις του Defender σε **πολλά MDM profiles** |
| EDR | Βελτιώσεις στο agent health reporting, στην κάλυψη του network inspection, στην απόδοση διεργασιών και στην αξιοπιστία της υπηρεσίας |
| TVM | Μεγαλύτερη κάλυψη του software inventory για εγκαταστάσεις Node.js |
| Security for AI | Ρυθμιζόμενοι έλεγχοι network inspection στο AI agent runtime protection |
| Network Protection | Πιο αξιόπιστες συνδέσεις στο τοπικό δίκτυο |
| Άδεια | Δεν αναφέρεται στις release notes |

## Τι πρέπει να προσέξεις

**Οι release notes δίνουν μόνο σύνοψη.** Η σελίδα δεν εξηγεί τη σύνταξη των dot-separated keys ούτε πώς ορίζεις μια process exclusion ανά σενάριο. Η σελίδα [Configure and validate exclusions for Microsoft Defender for Endpoint on macOS](https://learn.microsoft.com/en-us/defender-endpoint/mac-exclusions) περιγράφει, την ημέρα του ελέγχου, τις τέσσερις γνωστές μορφές εξαίρεσης: file extension, file, folder και process. Μην αλλάξεις τη δομή των profiles σου πριν η Microsoft τεκμηριώσει τη νέα σύνταξη στη σελίδα [Set preferences for Microsoft Defender for Endpoint on macOS](https://learn.microsoft.com/en-us/defender-endpoint/mac-preferences).

**Οι εξαιρέσεις παραμένουν κενά προστασίας.** Το Microsoft Learn θυμίζει ότι στο macOS οι εξαιρέσεις ισχύουν για το antivirus και όχι για το EDR, και ότι κάθε εξαίρεση μειώνει την προστασία. Μια εξαίρεση ανά σενάριο είναι ευκαιρία να στενέψεις όσες process exclusions έχεις σήμερα, όχι να προσθέσεις νέες.

**Node.js στο inventory.** Αν οι developers σου έχουν Node.js στα Mac τους, θα δεις περισσότερο λογισμικό και πιθανόν περισσότερες ευπάθειες στο Defender Vulnerability Management.

## Τι κάνεις τώρα

1. Στο device inventory του Defender portal φίλτραρε τα Mac και δες ποια έκδοση του Defender τρέχουν.
2. Βγάλε την έκδοση πρώτα σε μια ομάδα δοκιμής, μέσω του καναλιού ενημερώσεων που χρησιμοποιείς στο Microsoft AutoUpdate. Η σελίδα [Deploy updates for Microsoft Defender for Endpoint on macOS](https://learn.microsoft.com/en-us/defender-endpoint/mac-updates) έχει τα profiles για κάθε κανάλι.
3. Σε μια συσκευή της ομάδας τρέξε `mdatp health --field real_time_protection_enabled` και έλεγξε ότι επιστρέφει `true`. Τρέξε `mdatp exclusion list` για να δεις ποιες εξαιρέσεις ισχύουν.
4. Κατέγραψε τις process exclusions που έχεις σήμερα στα profiles σου, με αιτιολόγηση. Όταν τεκμηριωθεί η μορφή ανά σενάριο, αυτές είναι οι πρώτες που θα στενέψεις.
5. Στο Defender Vulnerability Management έλεγξε μετά από λίγες ημέρες τι νέο λογισμικό Node.js εμφανίστηκε στα Mac και ενημέρωσε τους υπευθύνους των συσκευών.
6. Όταν δεις ότι η ομάδα δοκιμής δεν έχει προβλήματα, απλώσε την έκδοση σε όλα τα Mac.

> 📖 **Θέλεις όλη την εικόνα;** Τι κάνει το Defender for Endpoint σε κάθε πλατφόρμα και πώς το αναπτύσσεις: **[Microsoft Defender for Endpoint: Τι είναι, τι κάνει και πώς να το αναπτύξετε στην πράξη](/posts/microsoft-defender-up-close-series/microsoft-defender-for-endpoint-deep-dive/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [17.γ](/kya-1689-2025/#17-γ):** εγκατάσταση ενημερώσεων ασφάλειας σε εύλογο χρόνο. Η νέα έκδοση φτάνει σε όλα τα Mac με τεκμηριωμένη δοκιμή πρώτα.
- **ΚΥΑ 1689/2025 [14.α](/kya-1689-2025/#14-α):** διαδικασίες και εργαλεία για την επιβολή ρυθμίσεων. Οι ρυθμίσεις του Defender στα Mac επιβάλλονται με MDM profiles, και η δομή τους αλλάζει.
- **Οδηγία NIS2 [21.2.ε](/nis2/#21-2-ε):** ασφάλεια στη συντήρηση των συστημάτων.
- **ISO/IEC 27001 [A.8.7](/iso-27001/#A-8-7) και [A.8.9](/iso-27001/#A-8-9):** protection against malware, configuration management.
- **GDPR [32.1.β](/gdpr/#32-1-β):** δυνατότητα διασφάλισης της ακεραιότητας και της διαθεσιμότητας των συστημάτων επεξεργασίας.

Τεκμήρια για τον ελεγκτή: η κατανομή των εκδόσεων του Defender στα Mac πριν και μετά την ενημέρωση, το αποτέλεσμα του ελέγχου real-time protection στην ομάδα δοκιμής, και η λίστα των process exclusions με αιτιολόγηση και υπεύθυνο.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Configure and validate exclusions for Microsoft Defender for Endpoint on macOS](https://learn.microsoft.com/en-us/defender-endpoint/mac-exclusions) · [Troubleshoot configuration issues for Microsoft Defender for Endpoint on macOS](https://learn.microsoft.com/en-us/defender-endpoint/mac-support-configuration). Οι release notes δεν έχουν εικόνα. Η εικόνα του άρθρου είναι από τη σελίδα για τις εξαιρέσεις στο macOS και δείχνει την εφαρμογή του Defender, όχι τη νέα λειτουργία. Σε αυτή την εκτέλεση το αρχείο mc.merill.net δεν ήταν προσβάσιμο, οπότε δεν ελέγχθηκε αν υπάρχει ανακοίνωση του Message Center. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 53/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w53/).

Τελευταίος έλεγχος στοιχείων: 31 Δεκ 2026.
