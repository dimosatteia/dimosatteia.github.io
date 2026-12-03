---
title: "Microsoft 365 Security: τι άλλαξε (εβδομάδα 49/2026)"
slug: "microsoft-365-security-ti-allaxe-2026-w49"
date: 2026-12-04T08:00:00+02:00
lastmod: 2026-12-04T08:00:00+02:00
draft: true
keywords:
  - Microsoft Defender νέα
  - tamper protection Linux audit mode
  - Defender for Endpoint Linux desktops
  - Continue in Advanced Hunting Threat Explorer
  - App governance unified RBAC
  - IdentityDirectoryEvents DRSR
  - Defender for Identity advanced hunting
tags:
  - Microsoft Defender XDR
  - Microsoft Defender for Endpoint
  - Microsoft Defender for Office 365
  - Microsoft Defender for Cloud Apps
  - Microsoft Defender for Identity
  - Εβδομαδιαία σύνοψη
author: "Dimosthenis Atteia"
description: "Εβδομάδα 49/2026: tamper protection σε audit mode από προεπιλογή στο MDE για Linux, Linux desktops σε GA και Continue in Advanced Hunting στο MDO."
summary: "Το Defender for Endpoint για Linux ανοίγει από προεπιλογή το tamper protection σε audit mode και υποστηρίζει πλέον και Linux desktops. Στο Defender for Office 365 περνάς από το Threat Explorer στο advanced hunting με ένα κλικ, το App governance δέχεται Unified RBAC σε preview, και τα identity tables παίρνουν νέα γεγονότα Active Directory."
categories: ["Security Operations & XDR"]
mitre: ["T1003.006", "T1087.002", "T1566", "T1685", "M1026", "M1040", "M1047", "M1049"]
series: ["Microsoft 365 Security Weekly"]
ShowToc: true
TocOpen: false
weight: -6
cover:
  image: "/images/WSUM365.webp"
  alt: "Weekly Security Update: εβδομαδιαία ενημέρωση για το Microsoft 365 Security"
  caption: "Microsoft 365 Security: εβδομαδιαία ενημέρωση"
  relative: false
  hidden: false
# Πλαίσιο «Last verified»: η ημερομηνία είναι ο έλεγχος του τεύχους (στιγμιότυπο της εβδομάδας)
verification:
  - feature: "Defender for Endpoint: tamper protection σε audit mode για Linux, ενεργό από προεπιλογή"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-linux-audit-mode"
    verified: 2026-12-03
  - feature: "Defender for Endpoint: υποστήριξη για Linux desktops"
    status: "Generally Available"
    license: "Defender for Endpoint P2 (και με Microsoft 365 E5 ή E7)"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites"
    verified: 2026-12-03
  - feature: "Defender for Office 365: Continue in Advanced Hunting από Threat Explorer και Campaigns"
    status: "New Feature"
    license: "Threat Explorer και Campaigns: Defender for Office 365 Plan 2"
    source: "https://learn.microsoft.com/en-us/defender-office-365/defender-for-office-365-whats-new"
    verified: 2026-12-03
  - feature: "Defender for Cloud Apps: App governance με Unified RBAC"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes"
    verified: 2026-12-03
  - feature: "Defender XDR: νέα γεγονότα Active Directory στα identity tables του advanced hunting"
    status: "Not stated"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    verified: 2026-12-03
---

## Με μια ματιά

Η σημαντικότερη αλλαγή της εβδομάδας αφορά όσους έχουν Linux: το Defender for Endpoint ενεργοποιεί από προεπιλογή το **tamper protection σε audit mode**, με σταδιακή διάθεση από τις αρχές Δεκεμβρίου 2026, και υποστηρίζει πλέον και **Linux desktops** σε GA. Όποιος πειράξει τον agent, ακόμα και με root, θα αφήσει πια alert. Στα υπόλοιπα: **Continue in Advanced Hunting** στο Defender for Office 365, **Unified RBAC** στο App governance σε preview και νέα γεγονότα Active Directory στο advanced hunting.

## Οι αλλαγές της εβδομάδας

### 1. Defender for Endpoint: tamper protection σε audit mode για Linux, από προεπιλογή

**Φάση:** Generally Available, σύμφωνα με τη σελίδα «What's new» του Δεκεμβρίου 2026 · **Άδεια:** δεν αναφέρεται στην πηγή.

**Τι αλλάζει.** Στο Linux, το tamper protection εντοπίζει αλλαγές στα αρχεία ρυθμίσεων, διαγραφή ή μετακίνηση αρχείων και binaries του Defender, και τερματισμό των processes ή restart των services του, ακόμα κι όταν τα κάνει ο root. Βγάζει alert, δεν μπλοκάρει. Θέλει έκδοση `101.26102.0001` ή νεότερη, πρόσβαση στο `https://config.edge.skype.com/config/v1` και kernel με eBPF και BTF. Σύμφωνα με το Microsoft Learn, ενεργοποιείται από προεπιλογή με σταδιακή διάθεση από τις αρχές Δεκεμβρίου 2026, χωρίς ρύθμιση από εσένα. Η σελίδα «Tamper protection overview» γράφει ακόμα ότι για Linux είναι σε Preview, οπότε η τεκμηρίωση δεν έχει ευθυγραμμιστεί πλήρως.

**Τι να κάνεις.** Τρέξε `mdatp health --details tamper_protection` σε μερικούς servers. Αν βλέπεις `disabled`, έλεγξε έκδοση, kernel και πρόσβαση στο URL. Ενημέρωσε όσους κάνουν αλλαγές στο `mdatp_managed.json` με scripts ή Ansible ότι θα δουν alerts, και φτιάξε alert tuning rules για τις εγκεκριμένες αλλαγές αντί να αγνοείτε τα alerts.

**Αναλυτικά:** [Generally Available: Tamper protection σε audit mode για Linux](/posts/generally-available/defender-endpoint-linux-tamper-protection-audit-mode/)

**Πηγή:** [Use tamper protection in audit mode for Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-linux-audit-mode) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint)

### 2. Defender for Endpoint: Linux desktops σε GA

**Φάση:** Generally Available · **Άδεια:** για desktops, Defender for Endpoint P2, που υπάρχει και στα Microsoft 365 E5 και E7. Για servers χρειάζεσαι άδεια server (Defender for Servers Plan 1 ή Plan 2, Defender for Endpoint for servers ή Defender for Business servers). Το Microsoft 365 E3 έχει μόνο Plan 1, που δεν αναφέρεται ως επιλογή για Linux desktops.

**Τι αλλάζει.** Από την έκδοση `101.26102.0001`, όλες οι διανομές που υποστηρίζονται σε servers υποστηρίζονται και σε desktops, με τα ίδια πακέτα, μεθόδους εγκατάστασης και δυνατότητες. Ο Defender αποφασίζει μόνος του αν μια συσκευή Linux είναι Server ή Workstation, από σήματα όπως τα μεταδεδομένα του λειτουργικού και τα στοιχεία άδειας. Όταν τα σήματα δεν αρκούν, τη χαρακτηρίζει Server. Όσες συσκευές μπαίνουν μέσω Defender for Servers Plan 1 ή Plan 2 χαρακτηρίζονται πάντα servers.

**Τι να κάνεις.** Βρες τα Linux laptops των developers και των admins, που συνήθως μένουν έξω από το EDR. Κάνε onboarding σε μια ομάδα δοκιμής με το Defender deployment tool και έλεγξε στο device inventory πώς ταξινομήθηκαν. Αν ένα desktop εμφανίζεται ως Server, ξέρεις ότι η ταξινόμηση έπεσε στην προεπιλογή.

**Αναλυτικά:** [Generally Available: Το MDE υποστηρίζει πλέον Linux desktops](/posts/generally-available/defender-endpoint-linux-desktops-support/)

**Πηγή:** [Prerequisites for Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint)

### 3. Defender for Office 365: Continue in Advanced Hunting

**Φάση:** New Feature, στη σελίδα «What's new» του Δεκεμβρίου 2026, χωρίς τη σήμανση preview · **Άδεια:** το Threat Explorer και τα Campaigns θέλουν Defender for Office 365 Plan 2. Η άδεια για το ίδιο το κουμπί δεν αναφέρεται στην πηγή.

**Τι αλλάζει.** Μια έρευνα για email ξεκινά συνήθως στο Threat Explorer ή στα Campaigns και συνεχίζει στο advanced hunting, όπου ως τώρα ξανάγραφες φίλτρα, entities και εύρος από την αρχή. Το νέο **Continue in Advanced Hunting** ανοίγει το advanced hunting με το πλαίσιο της έρευνας ήδη μέσα στο query.

**Τι να κάνεις.** Δοκίμασε το στην επόμενη έρευνα phishing και κράτα το query που προκύπτει. Αν το query είναι χρήσιμο, αποθήκευσέ το ή κάν' το custom detection, ώστε η επόμενη παρόμοια καμπάνια να βγάλει alert μόνη της. Ενημέρωσε το playbook phishing με το νέο βήμα.

**Αναλυτικά:** [New Feature: Continue in Advanced Hunting στο MDO](/posts/new-features/defender-office-365-continue-in-advanced-hunting/)

**Πηγή:** [What's new in Microsoft Defender for Office 365](https://learn.microsoft.com/en-us/defender-office-365/defender-for-office-365-whats-new) · [Campaigns in Microsoft Defender for Office 365](https://learn.microsoft.com/en-us/defender-office-365/campaigns)

### 4. Defender for Cloud Apps: App governance με Unified RBAC

**Φάση:** Public Preview, Δεκέμβριος 2026 · **Άδεια:** δεν αναφέρεται στην πηγή.

**Τι αλλάζει.** Το App governance δέχεται πλέον custom roles του Unified RBAC του Microsoft Defender, εκτός από τους ρόλους του Microsoft Entra ID. Δίνεις πρόσβαση στο App governance ανάλογα με τις αρμοδιότητες της ομάδας, από ένα σημείο στο Defender. Η σελίδα «Configure SaaS security admin access» γράφει ακόμα ότι σχεδόν όλο το App governance ελέγχεται μόνο από ρόλους του Entra, οπότε περίμενε να ευθυγραμμιστεί.

**Τι να κάνεις.** Δες ποιοι custom roles του Unified RBAC για το Defender for Cloud Apps υπάρχουν ήδη, γιατί αυτοί θα δουν το App governance. Αν κάποιοι έχουν ευρύ ρόλο του Entra μόνο και μόνο για να βλέπουν το App governance, εδώ μπορείς να τον αντικαταστήσεις με στενότερο custom role. Δοκίμασέ το πρώτα, αφού είναι ακόμα preview.

**Αναλυτικά:** [Generally Available: Αλλάζουν τα δικαιώματα των ρόλων του Entra στο App Governance του Defender for Cloud Apps](/posts/generally-available/defender-cloud-apps-app-governance-roles-unified-rbac/)

**Πηγή:** [What's new in Microsoft Defender for Cloud Apps](https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes) · [Configure SaaS security admin access in Microsoft Defender](https://learn.microsoft.com/en-us/defender-cloud-apps/manage-admins)

### 5. Defender XDR: νέα γεγονότα Active Directory στο advanced hunting

**Φάση:** δεν αναφέρεται στην πηγή (σελίδα «What's new» του Νοεμβρίου 2026) · **Άδεια:** δεν αναφέρεται. Τα identity tables γεμίζουν από το Defender for Identity, χωρίς αυτό τα queries δεν φέρνουν αποτελέσματα.

**Τι αλλάζει.** Το `IdentityDirectoryEvents` έχει πλέον γεγονότα DRSR και GPO update, το `IdentityQueryEvents` γεγονότα LDAP search και LDAP ping, και το `IdentityLogonEvents` extended γεγονότα Kerberos και LDAP bind. Το DRSR είναι το πρωτόκολλο replication που καταχράται το DCSync.

**Τι να κάνεις.** Άνοιξε το in-portal schema reference και δες τα νέα `ActionType`. Ξανακοίτα τα custom detections σου για DCSync, LDAP reconnaissance και αλλαγές GPO: ίσως τώρα μπορείς να γράψεις κάτι πιο ακριβές. Η αλλαγή αυτή ήταν στη σελίδα του Νοεμβρίου και δεν την είχαμε καλύψει σε προηγούμενο τεύχος.

**Πηγή:** [What's new in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/whats-new) · [IdentityDirectoryEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-identitydirectoryevents-table)

## Προσοχή αυτή την εβδομάδα

**Αρχές Δεκεμβρίου 2026, Defender for Endpoint για Linux.** Ξεκινά η σταδιακή ενεργοποίηση του tamper protection σε audit mode από προεπιλογή (αλλαγή 1). Δεν χρειάζεται ενέργεια για να ανοίξει, χρειάζεται όμως να ξέρει η βάρδια τι alerts θα δει.

**6 Ιανουαρίου 2027, Defender for Cloud Apps.** Αποσύρονται τα file policies. Η προστασία αρχείων περνά στο Microsoft Purview, οπότε ξαναφτιάξε τα file policies σου ως Purview DLP ή auto-labeling policies πριν από την ημερομηνία. Πηγή: [What's new in Microsoft Defender for Cloud Apps](https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes).

Οι προθεσμίες από τις ανακοινώσεις του Message Center που γράψαμε στο [τεύχος 48](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w48/), όπως η μετάβαση στο Defender RBAC, δεν ξαναελέγχθηκαν αυτή την εβδομάδα. Δες τις στο δικό σου Message Center.

## Σύνδεση με την ΚΥΑ 1689/2025

- **[20.α](/kya-1689-2025/#20-α), ανίχνευση κακόβουλου λογισμικού σε σταθμούς εργασίας και διακομιστές:** τα Linux desktops μπαίνουν πλέον στην ίδια προστασία με τους servers, και το tamper protection δείχνει αν κάποιος προσπαθεί να την απενεργοποιήσει (αλλαγές 1 και 2).
- **[11.α](/kya-1689-2025/#11-α), κατάλογος αγαθών:** τα Linux desktops εμφανίζονται στο device inventory με ταξινόμηση Server ή Workstation (αλλαγή 2).
- **[24.γ](/kya-1689-2025/#24-γ), καταγραφή δραστηριοτήτων:** περισσότερα γεγονότα Active Directory καταγράφονται στο advanced hunting (αλλαγή 5).
- **[24.ε](/kya-1689-2025/#24-ε), έλεγχος καταγραφών και όρια ειδοποίησης:** τα alerts για tampering και η ταχύτερη μετάβαση από το Threat Explorer στο advanced hunting κάνουν τον έλεγχο πιο γρήγορο (αλλαγές 1 και 3).
- **[13.γ](/kya-1689-2025/#13-γ) και [13.δ](/kya-1689-2025/#13-δ), least privilege και περιορισμός προνομιούχων λογαριασμών:** με custom roles του Unified RBAC δίνεις πρόσβαση στο App governance χωρίς ευρείς ρόλους του Entra (αλλαγή 4).

Όλες οι απαιτήσεις της ΚΥΑ 1689/2025 με την αντιστοίχισή τους βρίσκονται στον [οδηγό της ΚΥΑ 1689/2025](/kya-1689-2025/).

Στον οδηγό για την **[Οδηγία NIS2](/nis2/)** οι αλλαγές της εβδομάδας αντιστοιχούν στα [21.2.β](/nis2/#21-2-β) και [21.2.θ](/nis2/#21-2-θ). Στο **[ISO/IEC 27001](/iso-27001/)** αντιστοιχούν στα [A.5.18](/iso-27001/#A-5-18), [A.5.25](/iso-27001/#A-5-25), [A.8.1](/iso-27001/#A-8-1), [A.8.2](/iso-27001/#A-8-2), [A.8.7](/iso-27001/#A-8-7), [A.8.9](/iso-27001/#A-8-9), [A.8.15](/iso-27001/#A-8-15) και [A.8.16](/iso-27001/#A-8-16), και στον **[GDPR](/gdpr/)** στα [32.1.β](/gdpr/#32-1-β), [32.4](/gdpr/#32-4) και [33.1](/gdpr/#33-1). Ο καθένας έχει checklist σε Excel.

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Για αυτό το τεύχος ελέγχθηκαν οι σελίδες «What's new» των Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity, Defender for Cloud Apps, Defender for Cloud και Microsoft Sentinel, και οι σελίδες λεπτομερειών του Microsoft Learn για κάθε αλλαγή.

**Το αρχείο mc.merill.net δεν ήταν προσβάσιμο σε αυτόν τον έλεγχο**, οπότε το τεύχος δεν βασίζεται σε ανακοινώσεις του Message Center και δεν αναφέρει αριθμούς MC. Ούτε τα blogs του Tech Community και το Microsoft Security Blog μπόρεσαν να ανοιχτούν. Πριν από τη δημοσίευση, δες στο δικό σου Message Center αν υπάρχουν ανακοινώσεις για Defender ή Sentinel αυτής της εβδομάδας.

Τι βρέθηκε στις σελίδες «What's new»: του Defender for Endpoint έχει για τον Δεκέμβριο τις αλλαγές 1 και 2. Του Defender for Office 365 έχει την αλλαγή 3, και για τον Νοέμβριο τον πίνακα `SyntheticMediaDetectionEvents`, που καλύψαμε στο [τεύχος 47](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w47/). Του Defender for Cloud Apps έχει την αλλαγή 4. Του Defender XDR δεν έχει ακόμα ενότητα Δεκεμβρίου, και από τον Νοέμβριο κρατάμε την αλλαγή 5. Του Defender for Identity έχει για τον Νοέμβριο μόνο το sensor v3.x χωρίς Defender for Endpoint στα government clouds, που δεν αφορά οργανισμούς στην Ελλάδα. Του Defender for Cloud δεν έχει κάτι νέο μετά τις 4 Νοεμβρίου. Του Microsoft Sentinel έχει για τον Νοέμβριο την τιμολόγηση του SAP solution για πελάτες ISOC, που δεν μπήκε στο τεύχος.

Τελευταίος έλεγχος αδειών και στοιχείων: 3 Δεκ 2026.
