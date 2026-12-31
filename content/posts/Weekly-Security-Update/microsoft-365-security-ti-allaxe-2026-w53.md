---
title: "Microsoft 365 Security: τι άλλαξε (εβδομάδα 53/2026)"
slug: "microsoft-365-security-ti-allaxe-2026-w53"
date: 2027-01-01T08:00:00+02:00
lastmod: 2027-01-01T08:00:00+02:00
draft: true
keywords:
  - Microsoft Defender νέα
  - automatic attack disruption AOF
  - agentic offensive framework
  - απομόνωση servers Defender
  - service principal attack disruption
  - Defender for Endpoint macOS 101.26102.0009
  - Defender for Cloud Apps file policies 6 Ιανουαρίου
tags:
  - Microsoft Defender XDR
  - Microsoft Defender for Endpoint
  - Automatic Attack Disruption
  - macOS
  - Εβδομαδιαία σύνοψη
author: "Dimosthenis Atteia"
description: "Εβδομάδα 53/2026: το attack disruption απομονώνει servers και κλείνει εφαρμογές σε επιθέσεις με AOF, νέα έκδοση του MDE για macOS και η προθεσμία της 6/1."
summary: "Σε επιθέσεις με agentic offensive framework, το attack disruption μπορεί πλέον να απομονώσει servers και να απενεργοποιήσει το service principal μιας εφαρμογής. Η έκδοση 101.26102.0009 του Defender για macOS είναι GA, και στις 6 Ιανουαρίου αποσύρονται τα file policies του Defender for Cloud Apps."
categories: ["Security Operations & XDR"]
mitre: ["T1021", "T1078.004", "T1550.001", "M1030", "M1049", "M1051", "M1054"]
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
  - feature: "Defender XDR: το attack disruption απομονώνει servers και κλείνει εφαρμογές σε επιθέσεις με AOF"
    status: "Public Preview"
    license: "Συνδρομές του attack disruption, π.χ. Microsoft 365 E5"
    source: "https://learn.microsoft.com/en-us/defender-xdr/automatic-attack-disruption#app-compromise"
    verified: 2026-12-31
  - feature: "Defender for Endpoint: έκδοση 101.26102.0009 για macOS"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases#macos--december-2026--101261020009"
    verified: 2026-12-31
---

## Με μια ματιά

Εβδομάδα γιορτών, με δύο πραγματικές αλλαγές. Η σημαντικότερη είναι στο Defender XDR: όταν μια επίθεση χρησιμοποιεί **agentic offensive framework (AOF)**, το automatic attack disruption μπορεί πλέον να **απομονώσει servers** και να **απενεργοποιήσει το service principal** μιας παραβιασμένης εφαρμογής στο Microsoft Entra ID. Πριν συμβεί, αποφάσισε ποιοι servers δεν πρέπει να απομονωθούν. Στο Defender for Endpoint, η έκδοση **101.26102.0009 για macOS** είναι GA. Και η πρώτη προθεσμία του 2027 είναι σε πέντε ημέρες: στις **6 Ιανουαρίου** αποσύρονται τα DLP file policies του Defender for Cloud Apps για SharePoint και OneDrive.

## Οι αλλαγές της εβδομάδας

### 1. Defender XDR: το attack disruption απομονώνει servers και κλείνει εφαρμογές σε επιθέσεις με AOF

**Φάση:** Preview, σύμφωνα με τη σελίδα «What's new» του Δεκεμβρίου 2026 · **Άδεια:** η σελίδα ρύθμισης δίνει τις συνδρομές του attack disruption συνολικά, π.χ. Microsoft 365 E5 ή A5, Microsoft 365 E3 με το Microsoft Defender Suite add-on, Defender for Endpoint Plan 2. Για τις δύο νέες ενέργειες δεν αναφέρει κάτι ξεχωριστό. Η απομόνωση θέλει το Defender for Endpoint σε λειτουργία.

**Τι αλλάζει.** Δύο νέες ενέργειες του automatic attack disruption, μόνο για επιθέσεις με AOF. Η πρώτη, **App compromise**, απενεργοποιεί αυτόματα το service principal της παραβιασμένης εφαρμογής στο Microsoft Entra ID. Η δεύτερη αφορά την απομόνωση: κανονικά απομονώνονται μόνο σταθμοί εργασίας, αλλά αν το Defender κρίνει ότι η παραβίαση περιλαμβάνει AOF, μπορεί να απομονώσει και **servers**. Η απομόνωση μπλοκάρει το μεγαλύτερο μέρος της κίνησης, κρατά τη σύνδεση με τις υπηρεσίες του Defender for Endpoint, αφορά μόνο τις συσκευές του incident και αναιρείται μόνη της μετά από ορισμένο χρόνο. Ο αναλυτής μπορεί να απελευθερώσει τη συσκευή νωρίτερα.

**Τι να κάνεις.** Φτιάξε λίστα με τους servers που δεν αντέχουν ούτε σύντομη απομόνωση, με ιδιοκτήτη για τον καθένα. Μετά πήγαινε **Settings → Microsoft Defender XDR**, κάτω από **Automated response** επίλεξε **Devices**, και στην καρτέλα **Device groups** έλεγξε το automation level κάθε group. Για όσους servers πρέπει να φτάνουν σε συγκεκριμένους προορισμούς όταν είναι απομονωμένοι, όρισε selective isolation exclusions. Για τις εφαρμογές του Entra ID με υψηλά δικαιώματα, γράψε στο πλάνο απόκρισης ποιος αποφασίζει αν ένα service principal που έκλεισε το Defender θα ενεργοποιηθεί ξανά.

**Αναλυτικά:** [Preview: Attack disruption κατά των agentic επιθέσεων (AOF)](/posts/previews/defender-xdr-attack-disruption-aof-apps-servers/)

**Πηγή:** [Automatic attack disruption in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/automatic-attack-disruption#app-compromise) · [Configure automatic attack disruption: Automatic device isolation prerequisites and safeguards](https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption#automatic-device-isolation-prerequisites-and-safeguards-preview) · [Exclude assets from automated responses in automatic attack disruption](https://learn.microsoft.com/en-us/defender-xdr/automatic-attack-disruption-exclusions) · [What's new in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/whats-new)

### 2. Defender for Endpoint: έκδοση 101.26102.0009 για macOS

**Φάση:** Generally Available, σύμφωνα με τη σελίδα «What's new» του Δεκεμβρίου 2026 · **Άδεια:** δεν αναφέρεται στην πηγή.

**Τι αλλάζει.** Η έκδοση του Δεκεμβρίου (release 20.126102.9.0) φέρνει **scenario-scoped process exclusions** στο antivirus και υποστήριξη για **dot-separated managed preference keys**, ώστε να μοιράζεις τις ρυθμίσεις του Defender σε πολλά MDM profiles. Ως τώρα, το macOS συγχώνευε σωστά μόνο το πρώτο επίπεδο των profiles. Το TVM καλύπτει περισσότερες εγκαταστάσεις Node.js στο software inventory, και το AI agent runtime protection αποκτά ρυθμιζόμενους ελέγχους network inspection. Οι release notes δίνουν μόνο σύνοψη και δεν εξηγούν τη νέα σύνταξη.

**Τι να κάνεις.** Βγάλε την έκδοση πρώτα σε ομάδα δοκιμής μέσω του Microsoft AutoUpdate. Μην αλλάξεις τη δομή των MDM profiles πριν τεκμηριωθεί η νέα σύνταξη στη σελίδα των preferences. Στο μεταξύ κατέγραψε τις process exclusions που έχεις σήμερα, με αιτιολόγηση: αυτές θα στενέψεις πρώτες. Ενημέρωσε όσους παρακολουθούν το Defender Vulnerability Management ότι μπορεί να δουν περισσότερο λογισμικό Node.js στα Mac των developers.

**Αναλυτικά:** [Generally Available: Η έκδοση 101.26102.0009 του MDE για macOS](/posts/generally-available/defender-endpoint-macos-101-26102-0009/)

**Πηγή:** [Microsoft Defender for Endpoint release notes: macOS December 2026](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-releases#macos--december-2026--101261020009) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint)

## Προσοχή αυτή την εβδομάδα

**6 Ιανουαρίου 2027, Defender for Cloud Apps.** Αποσύρονται τα DLP file policies για SharePoint και OneDrive, την ερχόμενη Τετάρτη. Για εφαρμογές εκτός Microsoft η ημερομηνία είναι η 30ή Απριλίου 2027. Αν δεν έχεις τελειώσει, στο **Cloud apps → Policies → Policy management**, καρτέλα **All policies**, το κουμπί **Migrate** του banner ανοίγει το εργαλείο μετάβασης στο Microsoft Purview. Τα βήματα είναι στο [τεύχος 50](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w50/). Πηγή: [Migrate file policies to Microsoft Purview](https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview).

**31 Ιανουαρίου 2027, Defender for Endpoint για Linux.** Ως αυτή την ημερομηνία η Microsoft κλείνει το παλιό network protection στις συσκευές όπου το είχε ανοίξει η ίδια. Η ρύθμιση στο portal πρέπει να γίνει **Not configured**, και αν το άνοιξες με JSON, βγάλε τη ρύθμιση πριν από την έκδοση `101.27012.*`. Πηγή: [Network protection for Linux (preview)](https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux#deprecation-of-the-legacy-network-protection-feature).

**23 Φεβρουαρίου 2027, Defender for Cloud.** Τέλος της προστασίας του Defender for SQL on Machines μέσω MMA. Η σύνδεση των SQL Server με Azure Arc θέλει χρόνο, όπως γράψαμε στο [τεύχος 52](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w52/). Πηγή: [Identify SQL Servers protected by Microsoft Monitoring Agent](https://learn.microsoft.com/en-us/azure/defender-for-cloud/identify-sql-servers-protected-by-monitor-agent).

Όλες οι προθεσμίες, και στο Outlook σου: [Ημερολόγιο προθεσμιών](/prothesmies/).

## Σύνδεση με την ΚΥΑ 1689/2025

- **[24.α](/kya-1689-2025/#24-α), πλάνο ανίχνευσης και απόκρισης:** η αυτόματη απομόνωση servers και η απενεργοποίηση εφαρμογών μπαίνουν στο πλάνο, μαζί με το ποιος αποφασίζει την επαναφορά (αλλαγή 1).
- **[24.στ](/kya-1689-2025/#24-στ), αξιολόγηση των διαδικασιών απόκρισης:** μια νέα αυτόματη ενέργεια είναι λόγος να ξαναδείς τις εξαιρέσεις και τα automation levels (αλλαγή 1).
- **[11.β](/kya-1689-2025/#11-β), ταξινόμηση αγαθών:** η ταξινόμηση με βάση τη διαθεσιμότητα δείχνει ποιοι servers εξαιρούνται από την αυτόματη απομόνωση (αλλαγή 1).
- **[17.γ](/kya-1689-2025/#17-γ), ενημερώσεις ασφάλειας σε εύλογο χρόνο:** η νέα έκδοση του Defender φτάνει σε όλα τα Mac, με δοκιμή πρώτα (αλλαγή 2).
- **[14.α](/kya-1689-2025/#14-α), επιβολή ρυθμίσεων:** οι ρυθμίσεις του Defender στα Mac επιβάλλονται με MDM profiles, και η δομή τους αλλάζει (αλλαγή 2).

Όλες οι απαιτήσεις της ΚΥΑ 1689/2025 με την αντιστοίχισή τους βρίσκονται στον [οδηγό της ΚΥΑ 1689/2025](/kya-1689-2025/).

Στον οδηγό για την **[Οδηγία NIS2](/nis2/)** οι αλλαγές της εβδομάδας αντιστοιχούν στα [21.2.β](/nis2/#21-2-β) και [21.2.ε](/nis2/#21-2-ε). Στο **[ISO/IEC 27001](/iso-27001/)** αντιστοιχούν στα [A.5.26](/iso-27001/#A-5-26), [A.8.7](/iso-27001/#A-8-7), [A.8.9](/iso-27001/#A-8-9) και [A.8.22](/iso-27001/#A-8-22), και στον **[GDPR](/gdpr/)** στο [32.1.β](/gdpr/#32-1-β). Ο καθένας έχει checklist σε Excel.

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Για αυτό το τεύχος ελέγχθηκαν μέσω του Microsoft Learn οι σελίδες «What's new» των Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity, Defender for Cloud Apps, Defender for Cloud και Microsoft Sentinel, οι release notes του Defender for Endpoint, και οι σελίδες λεπτομερειών για κάθε αλλαγή. Οι προθεσμίες της ενότητας «Προσοχή» επιβεβαιώθηκαν ξανά στις πηγές τους.

Το αρχείο mc.merill.net δεν ήταν προσβάσιμο σε αυτή την εκτέλεση, οπότε οι ανακοινώσεις του Message Center της εβδομάδας δεν ελέγχθηκαν. Σύγκρινε με το Message Center του δικού σου tenant. Η αναζήτηση στα blogs του Microsoft Defender XDR και του Microsoft Sentinel στο Tech Community δεν έδωσε αναρτήσεις αυτής της εβδομάδας.

Τι βρέθηκε στις σελίδες «What's new»: του Defender XDR έχει για τον Δεκέμβριο την αλλαγή 1, νέα από τα προηγούμενα τεύχη. Το SOCHealth και το `DisruptionAndResponseEvents` τα καλύψαμε στα [τεύχη 51](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w51/) και [52](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w52/). Του Defender for Endpoint έχει για τον Δεκέμβριο την αλλαγή 2, και τα υπόλοιπα του μήνα τα καλύψαμε ήδη. Του Defender for Cloud η νεότερη εγγραφή είναι της 23ης Δεκεμβρίου, από το τεύχος 52. Του Microsoft Sentinel, του Defender for Cloud Apps και του Defender for Office 365 δεν έχουν κάτι νέο μετά τα προηγούμενα τεύχη, και του Defender for Identity η νεότερη ενότητα είναι του Νοεμβρίου.

Τελευταίος έλεγχος αδειών και στοιχείων: 31 Δεκ 2026.
