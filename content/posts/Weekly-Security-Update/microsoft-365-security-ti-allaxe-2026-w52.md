---
title: "Microsoft 365 Security: τι άλλαξε (εβδομάδα 52/2026)"
slug: "microsoft-365-security-ti-allaxe-2026-w52"
date: 2026-12-27T19:20:00+02:00
lastmod: 2026-12-27T19:20:00+02:00
draft: false
keywords:
  - Microsoft Defender νέα
  - Defender for SQL on Machines MMA
  - Azure Arc SQL Server
  - predictive shielding
  - Remote Registry Hardening
  - SOCHealth advanced hunting
  - Microsoft Sentinel duplicate ingestion
  - ISOC Defender XDR tables
tags:
  - Microsoft Defender XDR
  - Microsoft Defender for Endpoint
  - Microsoft Defender for Cloud
  - Microsoft Sentinel
  - Advanced Hunting
  - Εβδομαδιαία σύνοψη
author: "Dimosthenis Atteia"
description: "Εβδομάδα 52/2026: τέλος της προστασίας SQL μέσω MMA στις 23/2/2027, Remote Registry Hardening στο MDE, SOCHealth για τους αυτοματισμούς και διπλό ingestion."
summary: "Η προστασία του Defender for SQL on Machines μέσω MMA σταματά στις 23 Φεβρουαρίου 2027, οπότε οι SQL Server εκτός Azure θέλουν Azure Arc. Το predictive shielding μπλοκάρει την αποθήκευση registry hives από απόσταση, ο πίνακας SOCHealth δείχνει ποιοι αυτοματισμοί απέτυχαν, και στο Sentinel σταματάς το διπλό ingestion ανά πίνακα."
categories: ["Security Operations & XDR"]
mitre: ["T1021", "M1035", "M1043", "M1047"]
series: ["Microsoft 365 Security Weekly"]
ShowToc: true
TocOpen: false
weight: -37
cover:
  image: "/images/WSUM365.webp"
  alt: "Weekly Security Update: εβδομαδιαία ενημέρωση για το Microsoft 365 Security"
  caption: "Microsoft 365 Security: εβδομαδιαία ενημέρωση"
  relative: false
  hidden: false
# Πλαίσιο «Last verified»: η ημερομηνία είναι ο έλεγχος του τεύχους (στιγμιότυπο της εβδομάδας)
verification:
  - feature: "Defender for Cloud: τέλος της προστασίας του Defender for SQL on Machines μέσω MMA"
    status: "Retirement"
    license: "Plan Defender for SQL on Machines"
    source: "https://learn.microsoft.com/en-us/azure/defender-for-cloud/identify-sql-servers-protected-by-monitor-agent"
    verified: 2026-12-27
  - feature: "Defender for Endpoint: Remote Registry Hardening στο predictive shielding"
    status: "Public Preview"
    license: "Άδεια Defender for Endpoint"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts#remote-registry-hardening"
    verified: 2026-12-27
  - feature: "Defender XDR: ο πίνακας SOCHealth για την υγεία των αυτοματισμών"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/sochealth-overview"
    verified: 2026-12-27
  - feature: "Microsoft Sentinel: τέλος στο διπλό ingestion ανά πίνακα του Defender XDR και export των συστάσεων"
    status: "Not stated"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention-isoc#stop-duplicate-ingestion-for-one-defender-xdr-table"
    verified: 2026-12-27
---

## Με μια ματιά

Η αλλαγή της εβδομάδας που θέλει ενέργεια είναι στο Defender for Cloud: στις **23 Φεβρουαρίου 2027** σταματά η προστασία του **Defender for SQL on Machines** που βασίζεται στον Microsoft Monitoring Agent (MMA). Αν έχεις SQL Server εκτός Azure που προστατεύονται ακόμα μέσω MMA, τους συνδέεις με **Azure Arc** πριν από την ημερομηνία, αλλιώς μένουν χωρίς προστασία. Στο Defender for Endpoint, το predictive shielding μπορεί πλέον να μπλοκάρει την **αποθήκευση των registry hives από απόσταση**. Στο Defender XDR, ο νέος πίνακας **SOCHealth** δείχνει ποιοι αυτοματισμοί απέτυχαν, και στο Microsoft Sentinel σταματάς το **διπλό ingestion** έναν πίνακα του Defender XDR κάθε φορά.

## Οι αλλαγές της εβδομάδας

### 1. Defender for Cloud: τέλος της προστασίας του Defender for SQL on Machines μέσω MMA

**Φάση:** απόσυρση, ανακοινώθηκε στις 23 Δεκεμβρίου 2026 ως «Upcoming deprecation» · **Άδεια:** αφορά όσους έχουν το plan Defender for SQL on Machines. Η σελίδα σημειώνει ότι η μετάβαση στον νέο agent μπορεί να αλλάξει τη χρέωση.

**Τι αλλάζει.** Στις 23 Φεβρουαρίου 2027 αποσύρεται η προστασία μέσω MMA, μόνο για το plan Defender for SQL on Machines, στο Azure Public και στο Azure Government. Όσα instances του SQL Server εκτός Azure προστατεύονται μέσω MMA χάνουν την προστασία, και σταματά και η χρέωση του plan για αυτά. Με το Azure Arc, τα instances περνούν αυτόματα στον νέο agent. Η χρέωση αλλάζει από ανά vCore σε ανά instance. Μπορείς να επαναφέρεις την προστασία και αργότερα, όταν ολοκληρώσεις τη μετάβαση.

**Τι να κάνεις.** Βρες τα instances που επηρεάζονται. Στο Azure portal άνοιξε το **Azure Resource Graph Explorer** και τρέξε το query της σελίδας του Microsoft Learn, ή χρησιμοποίησε το workbook **SQL Servers on Machines MMA Helper**. Σύνδεσε κάθε μηχάνημα με Azure Arc, ένα-ένα ή μαζικά με service principal. Αν η συνδρομή είναι άλλη από εκείνη του Log Analytics workspace, έλεγξε ότι το Defender for SQL Servers on Machines είναι ενεργό και εκεί. Στο τέλος επιβεβαίωσε την προστασία κάθε instance, και ενημέρωσε το οικονομικό τμήμα για την αλλαγή στη χρέωση.

**Πηγή:** [Identify SQL Servers protected by Microsoft Monitoring Agent](https://learn.microsoft.com/en-us/azure/defender-for-cloud/identify-sql-servers-protected-by-monitor-agent) · [What's new in Defender for Cloud features](https://learn.microsoft.com/en-us/azure/defender-for-cloud/release-notes#defender-for-sql-on-machines-protection-based-on-microsoft-monitoring-agent-mma-retirement)

### 2. Defender for Endpoint: Remote Registry Hardening στο predictive shielding

**Φάση:** Preview, όπως και όλο το predictive shielding · **Άδεια:** οι ενέργειες του predictive shielding βασίζονται στο Defender for Endpoint και θέλουν άδεια Defender for Endpoint. Η πηγή δεν διευκρινίζει plan.

**Τι αλλάζει.** Όταν το predictive shielding κρίνει ότι μια συσκευή Windows κινδυνεύει από κλοπή διαπιστευτηρίων, το Defender for Endpoint μπορεί να μπλοκάρει έναν απομακρυσμένο υπολογιστή που προσπαθεί να αποθηκεύσει τα registry hives της. Η πολιτική προστατεύει τον προβλεπόμενο στόχο, που μπορεί να είναι άλλη συσκευή από εκείνη που έβγαλε το alert. Δεν απενεργοποιεί την υπηρεσία Remote Registry και δεν αγγίζει τις τοπικές λειτουργίες του registry. Οι αλλαγές πολιτικής και τα μπλοκαρίσματα γράφονται στον `DisruptionAndResponseEvents` με `PolicyName` `RemoteRegistryHardening`.

**Τι να κάνεις.** Ενημέρωσε τη βάρδια ότι σε incidents με tag **Predictive Shielding** θα δει και αυτή την ενέργεια, με **Performed by: Attack Disruption** στην καρτέλα **Activities**. Αν έχεις εργαλεία διαχείρισης που διαβάζουν το registry από απόσταση, ξέρε ότι η ενέργεια αναιρείται από την καρτέλα **Activity** του incident ή από το **Action center**. Βάλε το query του Microsoft Learn για το `RemoteRegistryRpcBlocked` στα αποθηκευμένα queries του SOC.

**Αναλυτικά:** [Preview: Remote Registry Hardening στο predictive shielding](/posts/previews/defender-endpoint-remote-registry-hardening/)

**Πηγή:** [Take response actions on a device: Remote Registry Hardening](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts#remote-registry-hardening) · [Manage predictive shielding in Microsoft Defender (Preview)](https://learn.microsoft.com/en-us/defender-xdr/shield-predict-threats-manage#investigate-remote-registry-hardening) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint)

### 3. Defender XDR: ο πίνακας SOCHealth δείχνει ποιοι αυτοματισμοί απέτυχαν

**Φάση:** Preview · **Άδεια:** δεν αναφέρεται στην πηγή. Χρειάζεσαι πρόσβαση στο advanced hunting, και για το alert rule δικαίωμα διαχείρισης custom detections.

**Τι αλλάζει.** Ο νέος πίνακας `SOCHealth` του advanced hunting συγκεντρώνει την υγεία των actions και των playbooks που τρέχουν ως Microsoft Defender actions. Τα ξεκινά χρήστης, automation rule, detection rule, agent ή το automatic attack disruption. Κάθε εκτέλεση έχει ένα `OperationId`, και η τελική εγγραφή δείχνει στο `Status` και στο `Reason` αν πέτυχε, αν απέτυχε και γιατί, ή αν περιμένει έγκριση (`Pending`). Δεν θέλει ενεργοποίηση, κρατά δεδομένα 90 ημερών και δεν έχει τα παλαιότερα. Τα playbooks που τρέχουν μέσω του connector του Microsoft Sentinel δεν είναι μέσα. Αυτά συνεχίζουν στον `SentinelHealth`.

**Τι να κάνεις.** Τρέξε το query του Microsoft Learn για τις αποτυχίες των τελευταίων 24 ωρών και το query για τις ενέργειες που περιμένουν έγκριση. Μετά φτιάξε το έτοιμο custom detection rule της σελίδας, ώστε να σε ειδοποιεί κάθε ώρα για αποτυχίες. Προσοχή: όποιος τρέχει advanced hunting βλέπει όλες τις εγγραφές του tenant.

**Αναλυτικά:** [Preview: SOCHealth, η υγεία των αυτοματισμών στο Defender](/posts/previews/defender-xdr-sochealth-automation-health/)

**Πηγή:** [Monitor SOCHealth in the Microsoft Defender portal (preview)](https://learn.microsoft.com/en-us/defender-xdr/sochealth-overview) · [SOCHealth (Preview)](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-sochealth-table) · [Monitor automation health in Microsoft Defender (preview)](https://learn.microsoft.com/en-us/defender-xdr/sochealth-monitor-automation) · [What's new in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/whats-new)

### 4. Microsoft Sentinel: σταματάς το διπλό ingestion έναν πίνακα κάθε φορά

**Φάση:** δεν αναφέρεται για τη δυνατότητα. Η σελίδα των συστάσεων SOC optimization για το ISOC είναι σε Preview · **Άδεια:** δεν αναφέρεται στην πηγή. Για να σταματήσεις το streaming χρειάζεσαι δικαίωμα αλλαγής ρυθμίσεων πινάκων στο workspace, π.χ. **Log Analytics Contributor**. Για το export χρειάζεσαι το **Security data basics (read)** του Defender unified RBAC.

**Τι αλλάζει.** Όταν το workspace εξακολουθεί να κάνει ingest έναν πίνακα του Defender XDR στο Log Analytics, πληρώνεις τα ίδια δεδομένα δύο φορές. Τώρα σταματάς το streaming για έναν μόνο πίνακα, μόλις ενημερώσεις το περιεχόμενο που τον χρησιμοποιεί, χωρίς να περιμένεις όλους τους πίνακες. Τα δεδομένα μένουν στο advanced hunting για 90 ημέρες. Δεν υπάρχει κουμπί επαναφοράς. Για να ξαναρχίσει το streaming ορίζεις ξανά analytics retention, με χρέωση. Οι συστάσεις **Lower Defender data costs** κατεβαίνουν επίσης σε ένα αρχείο Excel, με κάθε analytics rule, workbook και Logic App playbook που χρησιμοποιεί πίνακα του Defender XDR.

**Τι να κάνεις.** Κατέβασε το Excel από τη σελίδα **SOC optimization** και μοίρασε τους πίνακες σε υπευθύνους. Πριν σταματήσεις το streaming ενός πίνακα, έλεγξε ότι κανένα rule, workbook, playbook, summary rule ή DCR δεν τον χρειάζεται στο Log Analytics. Έλεγξε επίσης ότι οι 90 ημέρες καλύπτουν τον χρόνο τήρησης που έχεις ορίσει στην πολιτική καταγραφών. Μετά πήγαινε στο **Setup & Configuration → Data management → Data & connectors**, καρτέλα **Tables**, άνοιξε τον πίνακα και στην καρτέλα **Retention** επίλεξε **Stop streaming to Log Analytics**.

**Πηγή:** [Manage tables, tiers, and retention in ISOC](https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention-isoc#stop-duplicate-ingestion-for-one-defender-xdr-table) · [Review Microsoft Sentinel SOC optimization recommendations for ISOC (Preview)](https://learn.microsoft.com/en-us/azure/sentinel/transition-soc-optimization-recommendations#export-your-recommendations-to-excel) · [What's new in Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/whats-new)

## Προσοχή αυτή την εβδομάδα

**iOS 27, Defender for Endpoint.** Ένα site που μπλοκάρει το Web Protection μπορεί να ανοίξει σε iPhone με iOS 27, επειδή το Connectivity Assist της Apple περνά την κίνηση από το Wi-Fi στα δεδομένα κινητής. Διόρθωση δεν έχει ανακοινωθεί. Κράτα το Web Protection ενεργό και ζήτησε από τους χρήστες να κλείσουν το Connectivity Assist στο **Settings → Wi-Fi**, για τη συσκευή και για κάθε δίκτυο από το ⓘ. Πηγή: [MC1603750](https://mc.merill.net/message/MC1603750).

**6 Ιανουαρίου 2027, Defender for Cloud Apps.** Αποσύρονται τα DLP file policies για SharePoint και OneDrive, σε λιγότερο από δύο εβδομάδες. Για εφαρμογές εκτός Microsoft η ημερομηνία είναι η 30ή Απριλίου 2027. Τα βήματα της μετάβασης στο Microsoft Purview είναι στο [τεύχος 50](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w50/). Πηγή: [Migrate file policies to Microsoft Purview](https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview).

**31 Ιανουαρίου 2027, Defender for Endpoint για Linux.** Ως αυτή την ημερομηνία η Microsoft κλείνει το παλιό network protection στις συσκευές όπου το είχε ανοίξει η ίδια. Αν το άνοιξες εσύ με JSON, βγάλε τη ρύθμιση πριν από την έκδοση `101.27012.*`, όπως γράψαμε στο [τεύχος 51](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w51/). Πηγή: [Network protection for Linux (preview)](https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux#deprecation-of-the-legacy-network-protection-feature).

**23 Φεβρουαρίου 2027, Defender for Cloud.** Τέλος της προστασίας του Defender for SQL on Machines μέσω MMA (αλλαγή 1). Η σύνδεση με Azure Arc θέλει χρόνο για servers on-premises ή σε άλλα clouds, οπότε βάλ' τη στο πλάνο του Ιανουαρίου.

Όλες οι προθεσμίες, και στο Outlook σου: [Ημερολόγιο προθεσμιών](/prothesmies/).

## Σύνδεση με την ΚΥΑ 1689/2025

- **[11.α](/kya-1689-2025/#11-α), κατάλογος αγαθών:** βρίσκεις ποια instances του SQL Server εκτός Azure προστατεύονται ακόμα μέσω MMA (αλλαγή 1).
- **[14.δ](/kya-1689-2025/#14-δ), αξιολόγηση της ασφαλούς παραμετροποίησης με νέες εκδόσεις:** η προστασία των SQL Server περνά στον νέο agent μέσω Azure Arc (αλλαγή 1).
- **[19.η](/kya-1689-2025/#19-η), περιορισμός δικτυακών υπηρεσιών:** η αποθήκευση registry hives από απόσταση μπλοκάρεται στις συσκευές που κινδυνεύουν (αλλαγή 2).
- **[24.α](/kya-1689-2025/#24-α), πλάνο ανίχνευσης και απόκρισης:** η αυτόματη ενέργεια του predictive shielding και η αναίρεσή της μπαίνουν στις διαδικασίες της βάρδιας (αλλαγή 2).
- **[24.ε](/kya-1689-2025/#24-ε), συνθήκες ειδοποίησης για αυτοματοποιημένους ελέγχους:** custom detection που σε ειδοποιεί όταν αποτυγχάνει αυτοματισμός (αλλαγή 3).
- **[24.στ](/kya-1689-2025/#24-στ), αξιολόγηση των διαδικασιών απόκρισης:** μετράς πόσα actions και playbooks πέτυχαν και γιατί απέτυχαν τα υπόλοιπα (αλλαγή 3).
- **[24.δ](/kya-1689-2025/#24-δ), τήρηση των καταγραφών για προκαθορισμένο χρόνο:** πριν σταματήσεις το streaming ενός πίνακα, ελέγχεις ότι οι 90 ημέρες του advanced hunting καλύπτουν την πολιτική σου (αλλαγή 4).

Όλες οι απαιτήσεις της ΚΥΑ 1689/2025 με την αντιστοίχισή τους βρίσκονται στον [οδηγό της ΚΥΑ 1689/2025](/kya-1689-2025/).

Στον οδηγό για την **[Οδηγία NIS2](/nis2/)** οι αλλαγές της εβδομάδας αντιστοιχούν στα [21.2.β](/nis2/#21-2-β), [21.2.ε](/nis2/#21-2-ε) και [21.2.στ](/nis2/#21-2-στ). Στο **[ISO/IEC 27001](/iso-27001/)** αντιστοιχούν στα [A.5.9](/iso-27001/#A-5-9), [A.5.26](/iso-27001/#A-5-26), [A.8.9](/iso-27001/#A-8-9), [A.8.15](/iso-27001/#A-8-15), [A.8.16](/iso-27001/#A-8-16) και [A.8.20](/iso-27001/#A-8-20), και στον **[GDPR](/gdpr/)** στα [32.1.β](/gdpr/#32-1-β) και [32.1.δ](/gdpr/#32-1-δ). Ο καθένας έχει checklist σε Excel.

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Για αυτό το τεύχος ελέγχθηκαν μέσω του Microsoft Learn οι σελίδες «What's new» των Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity, Defender for Cloud Apps, Defender for Cloud και Microsoft Sentinel, και οι σελίδες λεπτομερειών για κάθε αλλαγή.

Στο αρχείο mc.merill.net, οι αναρτήσεις από τις 19 έως τις 25 Δεκεμβρίου έχουν μία ανακοίνωση για το Defender, την MC1603750 για το iOS 27, και καμία για το Sentinel. Για τις αλλαγές 1 έως 4 δεν βρέθηκε ανακοίνωση. Το mc.merill.net είναι ένα δημόσιο αρχείο του Microsoft 365 Message Center που το συντηρεί ο Merill Fernando και όχι η Microsoft. Οι ανακοινώσεις διαφέρουν από tenant σε tenant, γι' αυτό σύγκρινέ τες με το δικό σου Message Center. Η αναζήτηση στα blogs του Microsoft Defender XDR και του Microsoft Sentinel στο Tech Community δεν έδωσε αναρτήσεις αυτής της εβδομάδας.

Τι βρέθηκε στις σελίδες «What's new»: του Defender for Cloud έχει την αλλαγή 1, με ημερομηνία 23 Δεκεμβρίου 2026. Του Defender for Endpoint έχει για τον Δεκέμβριο την αλλαγή 2, νέα από το προηγούμενο τεύχος. Τα υπόλοιπα του Δεκεμβρίου τα καλύψαμε στα [τεύχη 49](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/), [50](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w50/) και [51](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w51/). Του Defender XDR έχει για τον Δεκέμβριο την αλλαγή 3 και το `DisruptionAndResponseEvents` του τεύχους 51. Του Microsoft Sentinel έχει για τον Δεκέμβριο τις δύο δυνατότητες της αλλαγής 4. Του Defender for Cloud Apps και του Defender for Office 365 δεν έχουν κάτι νέο μετά το τεύχος 50, και του Defender for Identity η νεότερη ενότητα είναι του Νοεμβρίου.

Τελευταίος έλεγχος αδειών και στοιχείων: 27 Δεκ 2026.
