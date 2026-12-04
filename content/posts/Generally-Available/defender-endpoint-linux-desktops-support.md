---
title: "Generally Available: Το MDE υποστηρίζει πλέον Linux desktops"
seoTitle: "GA: Defender for Endpoint σε Linux desktops"
slug: "defender-endpoint-linux-desktops-support"
date: 2026-12-04T08:10:00+02:00
lastmod: 2026-12-04T08:10:00+02:00
draft: false
keywords:
  - Microsoft Defender for Endpoint Linux desktop
  - Linux workstation EDR
  - Defender for Endpoint P2 Linux
  - Server ή Workstation ταξινόμηση
  - Defender deployment tool Linux
  - Ubuntu Fedora desktop Defender
tags:
  - Microsoft Defender for Endpoint
  - Linux
  - Endpoint Security
  - Asset Management
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Το Defender for Endpoint υποστηρίζει πλέον Linux desktops σε GA, με τις ίδιες διανομές και δυνατότητες με τους servers. Ποια άδεια θέλει, πώς ταξινομείται η συσκευή και πώς ξεκινάς."
seoDescription: "Defender for Endpoint σε Linux desktops, σε GA: άδεια P2, ταξινόμηση Server ή Workstation και onboarding με το Defender deployment tool."
summary: "Τα Linux laptops των developers και των admins ήταν συχνά το τυφλό σημείο του EDR. Από τον Δεκέμβριο το Defender for Endpoint τα υποστηρίζει επίσημα, με άδεια P2. Δες πώς αποφασίζει αν μια συσκευή είναι Server ή Workstation και γιατί αυτό μετρά."
categories: ["Endpoint & Device"]
releases:
  - "generally-available"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-endpoint/media/linux-install-with-defender-deployment-tool/deployment-tool-download-package.png"
  alt: "Η σελίδα Onboarding του Defender portal με Linux και το κουμπί Download package για το Defender deployment tool"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Υποστήριξη του Defender for Endpoint σε Linux desktops, έκδοση 101.26102.0001 και νεότερες"
    status: "Generally Available"
    license: "Defender for Endpoint P2 (και με Microsoft 365 E5 ή E7)"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites"
    verified: 2026-12-04
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["M1040", "M1049"]
---

Σε πολλούς οργανισμούς οι Linux servers είναι στο EDR, αλλά τα Linux laptops όχι. Είναι λίγα, ανήκουν σε developers και admins, και συχνά μένουν «εκτός πολιτικής». Είναι όμως ακριβώς τα μηχανήματα με SSH keys, πρόσβαση στην παραγωγή και credentials για το cloud.

Από τον **Δεκέμβριο 2026**, σε **Generally Available**, το Microsoft Defender for Endpoint υποστηρίζει επίσημα **Linux desktops**. Σε preview ήταν από τον Σεπτέμβριο 2026.

## Τι αλλάζει

Από την έκδοση `101.26102.0001`, κάθε διανομή που υποστηρίζεται σε servers υποστηρίζεται και σε desktops. Η υποστήριξη εξαρτάται από τη διανομή και τον kernel, όχι από το desktop environment. Τα πακέτα, οι μέθοδοι εγκατάστασης και οι δυνατότητες είναι ίδια σε servers και desktops.

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Generally Available (σελίδα «What's new», Δεκέμβριος 2026) |
| Έκδοση | `101.26102.0001` και νεότερες |
| Άδεια για desktops | Microsoft Defender for Endpoint P2, που υπάρχει και στα Microsoft 365 E5 και E7 |
| Άδεια για servers | Defender for Servers Plan 1 ή Plan 2, Defender for Endpoint for servers, ή Defender for Business servers |
| Εγκατάσταση | Προτείνεται το Defender deployment tool, ισχύει για servers και desktops |

Για όποιον έχει Microsoft 365 E3: το E3 περιέχει Defender for Endpoint Plan 1. Το Microsoft Learn αναφέρει μόνο το P2 ως επιλογή για Linux desktops.

## Server ή Workstation

Το Defender for Endpoint αποφασίζει μόνο του αν μια συσκευή Linux είναι **Server** ή **Workstation**. Εξετάζει με συγκεκριμένη σειρά σήματα όπως τα μεταδεδομένα του λειτουργικού, τα στοιχεία της διανομής, τα στοιχεία συνδρομής και άδειας, τα μεταδεδομένα cloud και vendor, τα image SKUs και τα Ubuntu Pro contracts. Δύο κανόνες έχουν σημασία:

- Όταν τα σήματα δεν δείχνουν καθαρά Workstation, η συσκευή χαρακτηρίζεται **Server**. Η Microsoft το περιγράφει ως σχεδιασμένη συμπεριφορά.
- Όσες συσκευές Linux μπαίνουν αυτόματα μέσω Defender for Servers Plan 1 ή Plan 2 χαρακτηρίζονται πάντα **Server**.

Γιατί σε νοιάζει: η άδεια για servers και η άδεια για desktops είναι διαφορετικές. Αν ένα laptop εμφανιστεί ως Server, θέλεις να το ξέρεις πριν από την επόμενη καταμέτρηση αδειών.

## Τι να προσέξεις

- **Fanotify.** Το Defender for Endpoint σε Linux δεν υποστηρίζεται μαζί με άλλες λύσεις ασφάλειας που χρησιμοποιούν fanotify σε blocking mode. Οι εφαρμογές αυτές φαίνονται στο πεδίο `conflicting_applications` του `mdatp health`.
- **Proxy.** Δεν υποστηρίζονται PAC, WPAD, authenticated proxies και SSL inspection. Σε laptops που δουλεύουν και εκτός γραφείου, έλεγξε τη σύνδεση στα URLs του streamlined connectivity.
- **Διανομές.** Ό,τι δεν είναι στη λίστα δεν υποστηρίζεται. Παράγωγα των γνωστών διανομών μπορεί να δουλεύουν, αλλά αντιμετωπίζονται ως custom OS στην υποστήριξη.

## Τι κάνεις τώρα

1. Βρες τα Linux desktops σου. Αν δεν τα ξέρεις, ρώτα τις ομάδες ανάπτυξης και υποδομών, και ψάξε στο **Assets → Devices** για συσκευές Linux με **Onboarding status** «Can be onboarded».
2. Έλεγξε ότι έχεις άδειες Defender for Endpoint P2 για τους χρήστες τους.
3. Στο **Settings → Endpoints → Device management → Onboarding**, διάλεξε **Linux** και κατέβασε το πακέτο του **Defender deployment tool**.
4. Σε μια ομάδα δοκιμής, τρέξε πρώτα `sudo ./defender_deployment_tool.sh --pre-req` και μετά την εγκατάσταση.
5. Μόλις εμφανιστούν στο **Assets → Devices**, έλεγξε αν ταξινομήθηκαν ως Workstation. Όσα βγήκαν Server, σημείωσέ τα.
6. Τρέξε `mdatp health` και κοίτα το `conflicting_applications` πριν από την ευρεία διάθεση.

> 📖 **Θέλεις όλη την εικόνα;** Πώς δουλεύει το Defender for Endpoint, από το onboarding ως την απόκριση: **[Microsoft Defender for Endpoint: Μια πρακτική περιήγηση](/posts/microsoft-defender-up-close-series/microsoft-defender-for-endpoint-deep-dive/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [20.α](/kya-1689-2025/#20-α):** ανίχνευση και εξουδετέρωση κακόβουλου λογισμικού σε σταθμούς εργασίας και διακομιστές. Τα Linux desktops ήταν συχνά το κενό.
- **ΚΥΑ 1689/2025 [11.α](/kya-1689-2025/#11-α):** ακριβής κατάλογος αγαθών. Η ταξινόμηση Server ή Workstation είναι μέρος της ακρίβειας.
- **Οδηγία NIS2 [21.2.θ](/nis2/#21-2-θ):** διαχείριση πάγιων στοιχείων.
- **ISO/IEC 27001 [A.8.1](/iso-27001/#A-8-1) και [A.8.7](/iso-27001/#A-8-7):** user end point devices, protection against malware.
- **GDPR [32.1.β](/gdpr/#32-1-β):** οι συσκευές με πρόσβαση στην παραγωγή είναι μέρος των συστημάτων επεξεργασίας.

Τεκμήρια για τον ελεγκτή: λίστα Linux desktops με κατάσταση onboarding και ταξινόμηση, με ημερομηνία, τεκμηρίωση των αδειών P2, και σχέδιο για όσα δεν μπορούν να μπουν (μη υποστηριζόμενη διανομή ή σύγκρουση με άλλη λύση).

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Deploy Microsoft Defender endpoint security to Linux devices using the Defender deployment tool](https://learn.microsoft.com/en-us/defender-endpoint/linux-install-with-defender-deployment-tool). Η σελίδα των prerequisites δεν έχει screenshot, οπότε η εικόνα είναι από τη σελίδα του Defender deployment tool για Linux. Στο αρχείο mc.merill.net δεν βρέθηκε ανακοίνωση του Message Center για τη δυνατότητα, στις αναρτήσεις από τις 27 Νοεμβρίου έως τις 4 Δεκεμβρίου 2026. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 49/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/).

Τελευταίος έλεγχος στοιχείων: 4 Δεκ 2026.
