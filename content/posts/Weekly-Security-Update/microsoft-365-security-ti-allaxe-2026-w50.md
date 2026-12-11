---
title: "Microsoft 365 Security: τι άλλαξε (εβδομάδα 50/2026)"
slug: "microsoft-365-security-ti-allaxe-2026-w50"
date: 2026-12-11T08:00:00+02:00
lastmod: 2026-12-11T08:00:00+02:00
draft: false
keywords:
  - Microsoft Defender νέα
  - SSPM Defender for Cloud Apps
  - SaaS security posture management
  - memory scan Linux
  - Defender for Endpoint Linux
  - DeviceNetworkEvents RemoteUrl
  - Magento Defender Vulnerability Management
tags:
  - Microsoft Defender XDR
  - Microsoft Defender for Endpoint
  - Microsoft Defender for Cloud Apps
  - Microsoft Defender Vulnerability Management
  - Εβδομαδιαία σύνοψη
author: "Dimosthenis Atteia"
description: "Εβδομάδα 50/2026: SSPM από προεπιλογή στο Defender for Cloud Apps, memory scan σε GA στο MDE για Linux και domain στο RemoteUrl για Linux."
summary: "Το Defender for Cloud Apps ανοίγει από προεπιλογή το SSPM στους υποστηριζόμενους app connectors, οπότε νέες συστάσεις για SaaS εφαρμογές θα εμφανιστούν στο Secure Score. Στο Defender for Endpoint για Linux το memory scan περνά σε GA, και η νέα έκδοση γράφει το domain στις εξερχόμενες συνδέσεις του advanced hunting."
categories: ["Security Operations & XDR"]
mitre: ["T1071.001", "T1190", "M1016", "M1040", "M1049", "M1054"]
series: ["Microsoft 365 Security Weekly"]
ShowToc: true
TocOpen: false
weight: -16
cover:
  image: "/images/WSUM365.webp"
  alt: "Weekly Security Update: εβδομαδιαία ενημέρωση για το Microsoft 365 Security"
  caption: "Microsoft 365 Security: εβδομαδιαία ενημέρωση"
  relative: false
  hidden: false
# Πλαίσιο «Last verified»: η ημερομηνία είναι ο έλεγχος του τεύχους (στιγμιότυπο της εβδομάδας)
verification:
  - feature: "Defender for Cloud Apps: SSPM ενεργό από προεπιλογή στους υποστηριζόμενους app connectors"
    status: "Not stated"
    license: "Defender for Cloud Apps"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes"
    verified: 2026-12-11
  - feature: "Defender for Endpoint: memory scan για Linux"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/linux-preferences#advanced-scan-options"
    verified: 2026-12-11
  - feature: "Defender for Endpoint: domain στο RemoteUrl και ανίχνευση Magento στο Linux 101.26102.0001"
    status: "Not stated"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases#linux-releases"
    verified: 2026-12-11
---

## Με μια ματιά

Η αλλαγή της εβδομάδας που θα δεις χωρίς να κάνεις τίποτα είναι στο Defender for Cloud Apps: το **SSPM ανοίγει από προεπιλογή** σε όλους τους υποστηριζόμενους app connectors, και σε όσους έχεις ήδη συνδέσει. Νέες συστάσεις για τις SaaS εφαρμογές σου θα εμφανιστούν στο Secure Score και στο Exposure Management, και ο βαθμός σου μπορεί να αλλάξει. Στο Defender for Endpoint για Linux το **memory scan** περνά σε GA, αλλά μένει κλειστό μέχρι να το ανοίξεις, και η νέα έκδοση του agent γράφει πλέον το **domain** στις εξερχόμενες συνδέσεις του advanced hunting.

## Οι αλλαγές της εβδομάδας

### 1. Defender for Cloud Apps: το SSPM ανοίγει από προεπιλογή στους app connectors

**Φάση:** δεν αναφέρεται στην πηγή, πρόκειται για αλλαγή προεπιλογής που ξεκινά τον Δεκέμβριο 2026 · **Άδεια:** η σελίδα του SSPM ζητά άδειες Microsoft Defender for Cloud Apps και συνδεδεμένη εφαρμογή μέσω app connector.

**Τι αλλάζει.** Από τον Δεκέμβριο 2026, το Defender for Cloud Apps ενεργοποιεί από προεπιλογή το SaaS security posture management (SSPM) για τους υποστηριζόμενους app connectors. Η αλλαγή αφορά και τις εφαρμογές που θα συνδέσεις στο μέλλον και όσες έχεις ήδη συνδέσει. Καθώς γίνεται η διάθεση, οι συστάσεις ασφάλειας για αυτές τις εφαρμογές θα αρχίσουν να εμφανίζονται στο Microsoft Secure Score και στο Microsoft Security Exposure Management. Ως τώρα, η ρύθμιση **Security recommendations** ανοιγόταν χειροκίνητα ανά instance. Στη λίστα του Microsoft Learn, SSPM έχουν μεταξύ άλλων οι connectors για Microsoft 365, Salesforce, ServiceNow, Okta, GitHub, Google Workspace, Atlassian, Dropbox, DocuSign και Zendesk.

[![Ένα instance app connector στο Defender for Cloud Apps με ενεργή τη ρύθμιση Secure Score recommendations](https://learn.microsoft.com/en-us/defender-cloud-apps/media/posture-overview/screenshot-of-an-instance-where-secure-score-recommendations-are-turned-on.png)](https://learn.microsoft.com/en-us/defender-cloud-apps/media/posture-overview/screenshot-of-an-instance-where-secure-score-recommendations-are-turned-on.png)
> 📷 **Εικόνα 1:** Ένα instance app connector με ενεργό το **Security recommendations**, στο **Settings → Cloud Apps → Connected apps → App Connectors**. Στην εικόνα η ρύθμιση εμφανίζεται ως **Secure Score recommendations: On**, ενώ το κείμενο του Microsoft Learn την αναφέρει ως **Security recommendations**. Από τον Δεκέμβριο ανοίγει από προεπιλογή στους υποστηριζόμενους connectors. Πηγή εικόνας: Microsoft Learn.

**Τι να κάνεις.** Κράτα σήμερα ένα στιγμιότυπο του Secure Score, ώστε να εξηγήσεις μια πτώση που οφείλεται σε νέες συστάσεις και όχι σε χειρότερη θέση. Άνοιξε **Settings → Cloud Apps → Connected apps → App Connectors** και δες ποιοι connectors έχουν ήδη **Security recommendations** ενεργό. Όταν εμφανιστούν οι νέες συστάσεις, φίλτραρε το **Recommended actions** του Secure Score ανά product, όρισε ιδιοκτήτη για κάθε SaaS εφαρμογή και ξεκίνα από το **SaaS Security Initiative** στο Exposure Management.

**Πηγή:** [What's new in Microsoft Defender for Cloud Apps](https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes) · [SaaS security posture management (SSPM) overview](https://learn.microsoft.com/en-us/defender-cloud-apps/posture-overview) · [Connect apps to get visibility and control](https://learn.microsoft.com/en-us/defender-cloud-apps/protect-connected-apps)

### 2. Defender for Endpoint: memory scan για Linux σε GA

**Φάση:** Generally Available, σύμφωνα με τη σελίδα «What's new» του Δεκεμβρίου 2026. Τον Σεπτέμβριο ήταν σε Preview στο Insiders-slow channel · **Άδεια:** δεν αναφέρεται για το memory scan. Για onboarding στο Linux, οι servers θέλουν άδεια server (Defender for Servers Plan 1 ή Plan 2, Defender for Endpoint for servers ή Defender for Business servers) και τα desktops Defender for Endpoint P2.

**Τι αλλάζει.** Το memory scan ελέγχει τη μνήμη των processes για γνωστές κακόβουλες συμπεριφορές και απειλές που ζουν μόνο στη μνήμη, όπως in-memory malware και code injection, που αφήνουν ελάχιστο ίχνος στον δίσκο. Θέλει Defender `101.26071.0005` ή νεότερο και kernel από μια ελάχιστη έκδοση ανά διανομή, π.χ. RHEL 8.3+ με `4.18.0-240`, Ubuntu 20.10+ με `5.15.0`, Debian 11+ με `6.1.0`. Η προεπιλογή είναι **Disabled**. Το επίπεδο προστασίας εξαρτάται από τις ρυθμίσεις σου: με Behavior Monitoring και antivirus σε Real-time έχεις προστασία, με Audit έχεις ανίχνευση χωρίς αποκατάσταση, και σε Passive ή On-demand έχεις μόνο ορατότητα EDR.

[![Η σελίδα Endpoint security policies του Microsoft Defender portal με τις καρτέλες ανά λειτουργικό σύστημα](https://learn.microsoft.com/en-us/defender-endpoint/media/endpoint-security-policies.png)](https://learn.microsoft.com/en-us/defender-endpoint/media/endpoint-security-policies.png)
> 📷 **Εικόνα 2:** Η σελίδα **Endpoint security policies** του Defender portal. Στην καρτέλα **Linux policies**, η πολιτική με template **Microsoft Defender Antivirus** έχει τη ρύθμιση **Memory scan** στα **Advanced Settings**. Η σελίδα του Microsoft Learn για το memory scan δεν έχει δική της εικόνα. Πηγή εικόνας: Microsoft Learn.

**Τι να κάνεις.** Ενεργοποίησέ το πρώτα σε μια ομάδα δοκιμής, με το κλειδί `MemoryScan` στο `mdatp_managed.json` ή με τη ρύθμιση **Memory scan** στα Advanced Settings της πολιτικής του Defender portal. Το Microsoft Learn προειδοποιεί ότι οι advanced scan επιλογές μπορεί να επηρεάσουν την απόδοση, οπότε μέτρησε CPU και μνήμη πριν το απλώσεις. Έλεγξε επίσης σε ποιο enforcement level είναι οι servers σου: αν είναι σε Passive, το memory scan δίνει μόνο ορατότητα.

**Αναλυτικά:** [Generally Available: Memory scan στο MDE για Linux](/posts/generally-available/defender-endpoint-linux-memory-scan/)

**Πηγή:** [Configure security settings in Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/linux-preferences#advanced-scan-options) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Prerequisites for Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites)

### 3. Defender for Endpoint: domain στο RemoteUrl και ανίχνευση Magento στο Linux

**Φάση:** δεν αναφέρεται, πρόκειται για βελτιώσεις της έκδοσης Linux `101.26102.0001` (Δεκέμβριος 2026) · **Άδεια:** δεν αναφέρεται στην πηγή. Ο πίνακας `DeviceNetworkEvents` γεμίζει από το Defender for Endpoint.

**Τι αλλάζει.** Σύμφωνα με τα release notes της έκδοσης `101.26102.0001`, τα γεγονότα εξερχόμενων συνδέσεων από Linux περιέχουν πλέον το domain του προορισμού στη στήλη `RemoteUrl` του πίνακα `DeviceNetworkEvents` στο advanced hunting. Ως τώρα, σε πολλές συνδέσεις είχες μόνο IP. Η ίδια έκδοση εντοπίζει εγκαταστάσεις Magento Open Source σε συσκευές Linux για το vulnerability management και διορθώνει ένα πρόβλημα όπου μια διακοπτόμενη αναβάθμιση πακέτου στο Debian μπορούσε να απεγκαταστήσει το Defender for Endpoint.

[![Αποτελέσματα advanced hunting με επιτυχημένες συνδέσεις δικτύου προς μια διεύθυνση IP](https://learn.microsoft.com/en-us/defender-xdr/media/advanced-hunting-query-builder/18-hunt-for-ips.png)](https://learn.microsoft.com/en-us/defender-xdr/media/advanced-hunting-query-builder/18-hunt-for-ips.png)
> 📷 **Εικόνα 3:** Αποτελέσματα advanced hunting για επιτυχημένες συνδέσεις δικτύου (`ConnectionSuccess` του `DeviceNetworkEvents`). Η εικόνα είναι γενικό παράδειγμα του Microsoft Learn και όχι από συσκευή Linux. Πηγή εικόνας: Microsoft Learn.

**Τι να κάνεις.** Ενημέρωσε τους Linux agents στην `101.26102.0001`, ειδικά στο Debian λόγω της διόρθωσης. Ξανακοίτα τα queries και τα custom detections που ψάχνουν επικοινωνία με γνωστά κακόβουλα domains: όπου έκαναν join μόνο σε IP, μπορούν τώρα να ελέγξουν και το `RemoteUrl` στο Linux. Αν έχεις e-shop σε Magento πάνω σε Linux, έλεγξε μετά την αναβάθμιση ότι εμφανίζεται στο software inventory του Defender Vulnerability Management και δες ποιες ευπάθειες έχει.

**Πηγή:** [Microsoft Defender for Endpoint release notes (Linux)](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases#linux-releases) · [DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)

## Προσοχή αυτή την εβδομάδα

**Δεκέμβριος 2026, Defender for Cloud Apps.** Ξεκινά η σταδιακή ενεργοποίηση του SSPM από προεπιλογή (αλλαγή 1). Δεν χρειάζεται ενέργεια για να ανοίξει, αλλά ενημέρωσε όσους παρακολουθούν το Secure Score ότι θα δουν νέες συστάσεις.

**6 Ιανουαρίου 2027, Defender for Cloud Apps.** Αποσύρονται τα DLP file policies για SharePoint και OneDrive, σε λιγότερο από τέσσερις εβδομάδες. Για εφαρμογές εκτός Microsoft η ημερομηνία είναι η 30ή Απριλίου 2027. Η προστασία αρχείων περνά στο Microsoft Purview. Στο **Cloud apps → Policies → Policy management**, καρτέλα **All policies**, το banner έχει κουμπί **Migrate** που ανοίγει το εργαλείο **DLP to Purview migration** και δημιουργεί τις πολιτικές στο Purview σε **Test with notifications** mode. Για το Purview DLP η σελίδα ζητά Microsoft 365 E5, Microsoft 365 E5 Compliance ή αντίστοιχη standalone άδεια. Με τις γιορτές στη μέση, βάλε τη μετάβαση στο πλάνο αυτής της εβδομάδας. Πηγή: [What's new in Microsoft Defender for Cloud Apps](https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes) · [Migrate file policies to Microsoft Purview](https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview).

Οι προθεσμίες που αναφέραμε στο [τεύχος 49](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/) για το App governance και τους πίνακες `SubmissionEvents` και `SubmissionResults` ισχύουν όπως τις γράψαμε εκεί. Δες τις ανακοινώσεις στο δικό σου Message Center, γιατί οι ημερομηνίες μπορεί να διαφέρουν ανά tenant.

## Σύνδεση με την ΚΥΑ 1689/2025

- **[14.β](/kya-1689-2025/#14-β), ασφαλής παραμετροποίηση με πρότυπα κατασκευαστών:** το SSPM συγκρίνει τις ρυθμίσεις των SaaS εφαρμογών με τα benchmarks της Microsoft (αλλαγή 1).
- **[14.δ](/kya-1689-2025/#14-δ), περιοδική αξιολόγηση της ασφαλούς παραμετροποίησης:** οι συστάσεις στο Secure Score ενημερώνονται συνεχώς, χωρίς χειροκίνητο έλεγχο ανά εφαρμογή (αλλαγή 1).
- **[20.α](/kya-1689-2025/#20-α), ανίχνευση κακόβουλου λογισμικού σε σταθμούς εργασίας και διακομιστές:** το memory scan πιάνει απειλές που δεν γράφουν αρχείο στον δίσκο (αλλαγή 2).
- **[24.γ](/kya-1689-2025/#24-γ), καταγραφή δραστηριοτήτων:** οι εξερχόμενες συνδέσεις από Linux καταγράφονται πλέον με το domain προορισμού (αλλαγή 3).
- **[17.ε](/kya-1689-2025/#17-ε), περιοδικές σαρώσεις ευπαθειών με αυτοματοποιημένα εργαλεία:** οι εγκαταστάσεις Magento σε Linux μπαίνουν στην αξιολόγηση ευπαθειών (αλλαγή 3).

Όλες οι απαιτήσεις της ΚΥΑ 1689/2025 με την αντιστοίχισή τους βρίσκονται στον [οδηγό της ΚΥΑ 1689/2025](/kya-1689-2025/).

Στον οδηγό για την **[Οδηγία NIS2](/nis2/)** οι αλλαγές της εβδομάδας αντιστοιχούν στα [21.2.β](/nis2/#21-2-β), [21.2.δ](/nis2/#21-2-δ), [21.2.ε](/nis2/#21-2-ε) και [21.2.στ](/nis2/#21-2-στ). Στο **[ISO/IEC 27001](/iso-27001/)** αντιστοιχούν στα [A.5.23](/iso-27001/#A-5-23), [A.8.7](/iso-27001/#A-8-7), [A.8.8](/iso-27001/#A-8-8), [A.8.9](/iso-27001/#A-8-9), [A.8.15](/iso-27001/#A-8-15) και [A.8.16](/iso-27001/#A-8-16), και στον **[GDPR](/gdpr/)** στα [32.1.β](/gdpr/#32-1-β) και [32.1.δ](/gdpr/#32-1-δ). Ο καθένας έχει checklist σε Excel.

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Για αυτό το τεύχος ελέγχθηκαν μέσω του Microsoft Learn οι σελίδες «What's new» των Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity, Defender for Cloud Apps, Defender for Cloud (και η σελίδα για recommendations και alerts) και Microsoft Sentinel, τα release notes του Defender for Endpoint και οι σελίδες λεπτομερειών για κάθε αλλαγή.

Το αρχείο mc.merill.net, τα blogs του Microsoft Defender XDR, του Microsoft Sentinel και του Microsoft Defender for Cloud στο Tech Community και το Microsoft Security Blog δεν ήταν προσβάσιμα σε αυτόν τον έλεγχο. Γι' αυτό το τεύχος δεν αναφέρει αναρτήσεις Message Center ούτε νέους πόρους (webinars, videos) της εβδομάδας. Δες το δικό σου Message Center για ανακοινώσεις σχετικές με τις αλλαγές 1 έως 3.

Τι βρέθηκε στις σελίδες «What's new»: του Defender for Cloud Apps έχει για τον Δεκέμβριο την αλλαγή 1 και το Unified RBAC στο App governance σε Preview, που καλύψαμε στο [τεύχος 47](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w47/). Του Defender for Endpoint έχει για τον Δεκέμβριο την αλλαγή 2, το build `101.26102.0009` για macOS, και τα Linux desktops και το tamper protection σε audit mode που καλύψαμε στο [τεύχος 49](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/). Η αλλαγή 3 βρέθηκε στα release notes του Linux. Του Defender for Office 365 έχει για τον Δεκέμβριο μόνο το Continue in Advanced Hunting, που καλύψαμε στο τεύχος 49. Του Defender XDR δεν έχει ακόμα ενότητα Δεκεμβρίου. Του Defender for Identity η νεότερη ενότητα είναι του Νοεμβρίου, για τα government clouds. Του Defender for Cloud η νεότερη καταχώριση είναι της 4ης Νοεμβρίου, και στις recommendations και alerts της 24ης Νοεμβρίου, για ένα alert του Defender for SQL σε Preview που δεν μπήκε στο τεύχος. Του Microsoft Sentinel η νεότερη ενότητα είναι του Νοεμβρίου, για την τιμολόγηση του SAP solution σε πελάτες ISOC.

Τελευταίος έλεγχος αδειών και στοιχείων: 11 Δεκ 2026.
