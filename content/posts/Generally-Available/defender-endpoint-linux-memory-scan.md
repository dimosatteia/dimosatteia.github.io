---
title: "Generally Available: Memory scan στο MDE για Linux"
seoTitle: "GA: Memory scan στο Defender for Endpoint για Linux"
slug: "defender-endpoint-linux-memory-scan"
date: 2026-12-11T08:05:00+02:00
lastmod: 2026-12-11T08:05:00+02:00
draft: false
keywords:
  - Microsoft Defender for Endpoint Linux
  - memory scan Linux
  - MemoryScan mdatp_managed.json
  - in-memory malware Linux
  - fileless επιθέσεις Linux
  - enforcement level Linux
tags:
  - Microsoft Defender for Endpoint
  - Linux
  - Antivirus
  - Endpoint Security
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Το memory scan του Defender for Endpoint για Linux περνά σε GA. Τι ελέγχει, τι εκδόσεις και kernels θέλει και πώς το ανοίγεις, αφού είναι κλειστό από προεπιλογή."
seoDescription: "Memory scan σε GA στο Defender for Endpoint για Linux: προϋποθέσεις, kernels, επίπεδα προστασίας και ενεργοποίηση σε ομάδα δοκιμής."
summary: "Οι επιθέσεις που τρέχουν μόνο στη μνήμη δεν αφήνουν αρχείο για να το βρει η κλασική σάρωση. Το memory scan του Defender for Endpoint για Linux ελέγχει τη μνήμη των processes και είναι πλέον σε GA, αλλά μένει κλειστό μέχρι να το ανοίξεις. Δες τι χρειάζεται και πώς το απλώνεις χωρίς εκπλήξεις στην απόδοση."
categories: ["Endpoint & Device"]
releases:
  - "generally-available"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-endpoint/media/endpoint-security-policies.png"
  alt: "Η σελίδα Endpoint Security Policies του Microsoft Defender portal με τις καρτέλες Windows, macOS και Linux policies"
  caption: "Πηγή εικόνας: Microsoft Learn. Στην καρτέλα Linux policies, η πολιτική Microsoft Defender Antivirus έχει τη ρύθμιση Memory scan στα Advanced Settings."
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Memory scan για Defender for Endpoint σε Linux"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/linux-preferences#advanced-scan-options"
    verified: 2026-12-11
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["M1040", "M1049"]
---

Η κλασική σάρωση antivirus ψάχνει αρχεία. Ένας επιτιθέμενος που φορτώνει τον κώδικά του κατευθείαν στη μνήμη ενός process, ή κάνει code injection σε ένα νόμιμο process, αφήνει ελάχιστο ή καθόλου ίχνος στον δίσκο. Σε Linux servers, όπου τρέχουν web εφαρμογές, βάσεις και containers, αυτό το κενό μετράει.

Από τον **Δεκέμβριο 2026**, σε **Generally Available**, το Microsoft Defender for Endpoint για Linux έχει **memory scan**: ελέγχει τη μνήμη των processes για γνωστές κακόβουλες συμπεριφορές και απειλές που ζουν μόνο στη μνήμη.

## Τι αλλάζει

Το memory scan ήταν σε Preview από τον Σεπτέμβριο 2026, μόνο στο Insiders-slow channel. Τώρα η σελίδα «What's new» του Defender for Endpoint το δίνει ως GA.

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Generally Available (σελίδα «What's new», Δεκέμβριος 2026) |
| Έκδοση | Defender `101.26071.0005` ή νεότερη |
| Προεπιλογή | **Disabled**. Πρέπει να το ενεργοποιήσεις εσύ |
| Ρύθμιση σε JSON | Κλειδί `MemoryScan`, τιμές `Disabled` ή `Enabled` |
| Ρύθμιση στο Defender portal | **Memory scan**, μέσα στα **Advanced Settings** της πολιτικής, με τιμές Not Configured, Disabled, Enabled |
| Άδεια | Δεν αναφέρεται για το memory scan. Για onboarding σε Linux: servers με Defender for Servers Plan 1 ή Plan 2, Defender for Endpoint for servers ή Defender for Business servers, desktops με Defender for Endpoint P2 |

Το Microsoft 365 E3 περιλαμβάνει μόνο Defender for Endpoint Plan 1, που δεν αναφέρεται ως επιλογή για Linux στη σελίδα των προϋποθέσεων.

## Πώς δουλεύει και τι να προσέξεις

**Το επίπεδο προστασίας εξαρτάται από τις άλλες ρυθμίσεις σου.** Το Microsoft Learn δίνει τρία σενάρια:

- **Protection:** Behavior Monitoring ενεργό και antivirus enforcement level σε Real-time.
- **Detection χωρίς αποκατάσταση:** Behavior Monitoring ενεργό και enforcement level σε Audit.
- **Μόνο ορατότητα EDR, χωρίς σάρωση AV:** enforcement level σε Passive ή On-demand, ανεξάρτητα από το Behavior Monitoring.

Η προεπιλογή του antivirus στο Linux είναι Passive. Αν δεν την έχεις αλλάξει, το memory scan θα σου δώσει μόνο ορατότητα, όχι προστασία. Τρέξε `mdatp health --field antivirus_enforcement_level` για να δεις πού είσαι.

**Ο kernel μετράει.** Η σελίδα δίνει ελάχιστες εκδόσεις ανά διανομή:

| Διανομή | Έκδοση | Ελάχιστος kernel |
|---|---|---|
| RHEL, Rocky, Alma, CentOS | 8.3+ | `4.18.0-240` (μέσω backports) |
| Ubuntu | 20.10+ | `5.15.0` |
| Debian | 11+ | `6.1.0` |
| Amazon Linux | 2 (2022 update) | `5.10.0` (θέλει AMI με 5.10+) |
| Amazon Linux | 2023 | `6.1.0` |
| Oracle Linux | 8+ (UEK7) | `5.15.0` |
| SLES | 15 SP3+ | `5.3.18-150300` (μέσω backports) |
| Fedora | 33+ | `5.8.0` |
| Azure Linux (CBL) | 2.0+ | `5.15.0` |

**Η απόδοση.** Για τις advanced scan επιλογές, το Microsoft Learn γράφει ότι μπορεί να επηρεάσουν την απόδοση της συσκευής και προτείνει τις προεπιλεγμένες τιμές, εκτός αν το Microsoft Support προτείνει άλλα. Αυτό δεν σημαίνει «μην το ανοίξεις». Σημαίνει ότι το απλώνεις σταδιακά και μετράς.

## Τι κάνεις τώρα

1. Βρες τους Linux servers και desktops με έκδοση `101.26071.0005` ή νεότερη. Στο Defender portal, **Assets → Devices**, δες το πεδίο **Defender engine version**, ή τρέξε στο advanced hunting `DeviceTvmSoftwareInventory | where SoftwareName == "defender_for_linux"`.
2. Σύγκρινε τον kernel κάθε ομάδας με τον πίνακα παραπάνω (`uname -r`).
3. Έλεγξε το enforcement level με `mdatp health --field antivirus_enforcement_level`. Αποφάσισε αν θέλεις προστασία (Real-time) ή μόνο ανίχνευση (Audit) στους servers όπου ενεργοποιείς το memory scan.
4. Ενεργοποίησέ το σε μια μικρή ομάδα δοκιμής: με το κλειδί `MemoryScan` στο `mdatp_managed.json` που μοιράζεις με Ansible, Puppet ή άλλο εργαλείο, ή με τη ρύθμιση **Memory scan** στα **Advanced Settings** της πολιτικής antivirus για Linux στο Defender portal.
5. Μέτρησε CPU και μνήμη στις συσκευές δοκιμής για μία ή δύο εβδομάδες, ειδικά σε βάσεις και servers με πολλά processes.
6. Αν δεν δεις πρόβλημα, άπλωσέ το ανά ομάδα και κατέγραψε την αλλαγή στο configuration baseline για Linux.

> 📖 **Θέλεις όλη την εικόνα;** Πώς δουλεύει το Defender for Endpoint, από το onboarding ως την απόκριση: **[Microsoft Defender for Endpoint: Μια πρακτική περιήγηση](/posts/microsoft-defender-up-close-series/microsoft-defender-for-endpoint-deep-dive/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [20.α](/kya-1689-2025/#20-α):** τεχνολογίες ανίχνευσης και εξουδετέρωσης κακόβουλου λογισμικού σε σταθμούς εργασίας και διακομιστές. Το memory scan καλύπτει απειλές που η σάρωση αρχείων δεν βλέπει.
- **ΚΥΑ 1689/2025 [14.β](/kya-1689-2025/#14-β):** ασφαλής παραμετροποίηση. Το memory scan και το enforcement level είναι ρυθμίσεις που ανήκουν στο τεκμηριωμένο baseline για Linux.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β):** χειρισμός περιστατικών. Η ανίχνευση in-memory απειλών δίνει νωρίτερο σήμα σε επιθέσεις που αλλιώς θα περνούσαν απαρατήρητες.
- **ISO/IEC 27001 [A.8.7](/iso-27001/#A-8-7) και [A.8.9](/iso-27001/#A-8-9):** protection against malware, configuration management.
- **GDPR [32.1.β](/gdpr/#32-1-β):** ακεραιότητα και ανθεκτικότητα των συστημάτων επεξεργασίας. Οι Linux servers συχνά φιλοξενούν τις βάσεις με τα προσωπικά δεδομένα.

Τεκμήρια για τον ελεγκτή: η πολιτική ή το `mdatp_managed.json` με το `MemoryScan` ενεργό και ημερομηνία αλλαγής, η λίστα των servers που καλύπτονται και όσων εξαιρούνται λόγω kernel με αιτιολόγηση, η έξοδος του `mdatp health --field antivirus_enforcement_level` από δείγμα συσκευών, και οι μετρήσεις απόδοσης της ομάδας δοκιμής.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Prerequisites for Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites) · [Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-linux). Οι σελίδες του Microsoft Learn για το memory scan δεν έχουν screenshot, γι' αυτό η εικόνα του άρθρου είναι η σελίδα Endpoint Security Policies, από τη σελίδα [Manage endpoint security policies in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/endpoint-security-policies-configure). Το αρχείο mc.merill.net δεν ήταν προσβάσιμο σε αυτόν τον έλεγχο, οπότε δεν αναφέρεται ανακοίνωση του Message Center. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 50/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w50/).

Τελευταίος έλεγχος στοιχείων: 11 Δεκ 2026.
