---
title: "Preview: Attack disruption κατά των agentic επιθέσεων (AOF)"
seoTitle: "Preview: Attack disruption για AOF, apps και servers"
slug: "defender-xdr-attack-disruption-aof-apps-servers"
date: 2027-01-01T08:10:00+02:00
lastmod: 2027-01-01T08:10:00+02:00
draft: true
keywords:
  - automatic attack disruption
  - agentic offensive framework
  - AOF
  - app compromise service principal
  - server isolation Defender for Endpoint
  - attack disruption exclusions
  - Microsoft Defender XDR
tags:
  - Microsoft Defender XDR
  - Microsoft Defender for Endpoint
  - Automatic Attack Disruption
  - Incident Response
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Σε Preview, το attack disruption απενεργοποιεί το service principal μιας παραβιασμένης εφαρμογής και μπορεί να απομονώσει servers, όταν η επίθεση χρησιμοποιεί AOF."
seoDescription: "Attack disruption σε Preview για agentic offensive frameworks: disable service principal στο Entra ID και απομόνωση servers. Τι ελέγχεις στις εξαιρέσεις."
summary: "Ως τώρα το automatic attack disruption απομόνωνε μόνο σταθμούς εργασίας. Όταν η επίθεση χρησιμοποιεί agentic offensive framework, το Defender μπορεί πλέον να απομονώσει και servers και να κλείσει το service principal μιας εφαρμογής. Δες ποιους servers και ποιες εφαρμογές πρέπει να ελέγξεις πριν συμβεί."
categories: ["Security Operations & XDR"]
releases:
  - "preview"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-xdr/media/automatic-attack-disruption/auto-attack-disruption.png"
  alt: "Incident στο Microsoft Defender portal με την κίτρινη μπάρα που δείχνει ότι το automatic attack disruption έκανε ενέργεια"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "App compromise: απενεργοποίηση του service principal μιας παραβιασμένης εφαρμογής στο Microsoft Entra ID, σε επιθέσεις με AOF"
    status: "Public Preview"
    license: "Συνδρομές του attack disruption, π.χ. Microsoft 365 E5"
    source: "https://learn.microsoft.com/en-us/defender-xdr/automatic-attack-disruption#app-compromise"
    verified: 2026-12-31
  - feature: "Απομόνωση servers από το attack disruption, μόνο όταν η παραβίαση περιλαμβάνει AOF"
    status: "Public Preview"
    license: "Συνδρομές του attack disruption, με Defender for Endpoint σε λειτουργία"
    source: "https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption#automatic-device-isolation-prerequisites-and-safeguards-preview"
    verified: 2026-12-31
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1021", "T1078.004", "T1550.001", "M1030"]
---

Οι επιθέσεις που οδηγεί ένα agentic offensive framework (AOF) κινούνται γρηγορότερα από μια βάρδια. Ως τώρα το automatic attack disruption απομόνωνε μόνο σταθμούς εργασίας, οπότε ένας παραβιασμένος server ή μια εφαρμογή με δικαιώματα στο Microsoft Entra ID έμεναν ανοιχτά μέχρι να φτάσει άνθρωπος.

Από τον **Δεκέμβριο 2026**, σε **Preview**, το Microsoft Defender XDR προσθέτει δύο ενέργειες για αυτές τις επιθέσεις: απενεργοποιεί το **service principal** μιας παραβιασμένης εφαρμογής και μπορεί να **απομονώσει servers**.

## Τι αλλάζει

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Preview και για τις δύο ενέργειες, σύμφωνα με τη σελίδα «What's new» του Δεκεμβρίου 2026 |
| App compromise | Το Defender απενεργοποιεί αυτόματα το service principal της παραβιασμένης εφαρμογής στο Microsoft Entra ID, σε επιθέσεις που χρησιμοποιούν AOF |
| Απομόνωση servers | Κανονικά απομονώνονται μόνο σταθμοί εργασίας. Servers απομονώνονται μόνο αν το Defender κρίνει ότι η παραβίαση περιλαμβάνει AOF |
| Τι κάνει η απομόνωση | Μπλοκάρει το μεγαλύτερο μέρος της κίνησης, κρατά τη σύνδεση με τις υπηρεσίες του Defender for Endpoint, αφορά μόνο τις συσκευές του incident και αναιρείται μόνη της μετά από ορισμένο χρόνο |
| Άδεια | Η πηγή δίνει τις συνδρομές του attack disruption συνολικά, π.χ. Microsoft 365 E5 ή A5, Microsoft 365 E3 με το Microsoft Defender Suite add-on, Defender for Endpoint Plan 2. Για τις δύο νέες ενέργειες δεν αναφέρει κάτι ξεχωριστό |

Ως service principal η σελίδα ορίζει την ταυτότητα που χρησιμοποιεί μια εφαρμογή για να έχει πρόσβαση σε πόρους του tenant σου. Αν ο επιτιθέμενος χρησιμοποιεί μια παραβιασμένη εφαρμογή μαζί με AOF, το Defender κλείνει αυτή την ταυτότητα.

## Τι πρέπει να προσέξεις

**Η απομόνωση ενός server είναι διακοπή υπηρεσίας.** Η σελίδα λέει ότι η ενέργεια αναιρείται μόνη της μετά από ορισμένο χρόνο και ότι ο αναλυτής μπορεί να απελευθερώσει τη συσκευή νωρίτερα. Για όσο διαρκεί, ο server δεν εξυπηρετεί. Αποφάσισε από πριν ποιοι servers μπορούν να απομονωθούν και ποιοι όχι.

**Δύο είδη εξαιρέσεων.** Με τα **selective isolation exclusions** του Defender for Endpoint αφήνεις μια απομονωμένη συσκευή να φτάνει σε συγκεκριμένες διεργασίες ή προορισμούς. Με τα **automatic attack disruption exclusions** εμποδίζεις εντελώς το disruption να απομονώσει επιλεγμένες συσκευές. Η σελίδα των εξαιρέσεων δίνει ως παράδειγμα την εξαίρεση ενός κρίσιμου server από την αυτόματη απομόνωση σε incident με AOF.

**Το remediation level των device groups μετράει.** Η σελίδα ρύθμισης προτείνει **Full - remediate threats automatically**. Με **No automated response** ένα device group βγαίνει από την αυτόματη ανάσχεση, αλλά η Microsoft γράφει ότι αυτό δεν συνιστάται και ότι πρέπει να μένει σε λίγες συσκευές. Η εξαίρεση ενός device group επηρεάζει και το automated investigation and response.

**Οι εφαρμογές σου θέλουν ιδιοκτήτη.** Αν απενεργοποιηθεί το service principal μιας εφαρμογής που στηρίζει μια ροή της επιχείρησης, η ροή σταματά. Χρειάζεσαι κάποιον που ξέρει τι κάνει η εφαρμογή και μπορεί να αποφασίσει γρήγορα αν θα ξαναενεργοποιηθεί.

**Το βλέπεις στο advanced hunting.** Το query της σελίδας [Details and results of an automatic attack disruption action](https://learn.microsoft.com/en-us/defender-xdr/autoad-results) για τον πίνακα `DisruptionAndResponseEvents` φέρνει και τις στήλες `ApplicationId` και `ServicePrincipalObjectId` (σε Preview), οπότε βλέπεις ποιο service principal στόχευσε μια ενέργεια:

```kusto
DisruptionAndResponseEvents
| where Timestamp > ago(30d)
| where ReportType in ("ActionRequestSucceeded", "ActionRequestFailed", "ActionRequestSkipped")
| project Timestamp, ActionType, ReportType, DeviceName, AccountObjectId, ApplicationId, ServicePrincipalObjectId, IpAddress, FailureReason, AlertId
| order by Timestamp desc
```

## Τι κάνεις τώρα

1. Φτιάξε λίστα με τους servers που δεν αντέχουν ούτε σύντομη απομόνωση, π.χ. domain controllers, servers πληρωμών, servers παραγωγής. Δίπλα σε κάθε έναν γράψε τον ιδιοκτήτη του.
2. Στο Defender portal πήγαινε **Settings → Microsoft Defender XDR**, και κάτω από **Automated response** επίλεξε **Devices**. Στην καρτέλα **Device groups** έλεγξε το automation level κάθε group. Άλλαξέ το μόνο για όσους servers της λίστας το δικαιολογεί η ανάλυση κινδύνου.
3. Για servers που πρέπει να συνεχίσουν να φτάνουν σε συγκεκριμένους προορισμούς όταν είναι απομονωμένοι, όρισε **selective isolation exclusions** στο Defender for Endpoint.
4. Έλεγξε ποιος μπορεί να αλλάξει τις εξαιρέσεις. Χωρίς unified RBAC για endpoints θέλει Security Administrator ή Global Administrator. Με unified RBAC θέλει Security Operator ή υψηλότερο, ή το δικαίωμα **Core security settings (manage)**.
5. Για τις εφαρμογές του Entra ID με υψηλά δικαιώματα, βεβαιώσου ότι κάθε μία έχει ιδιοκτήτη. Γράψε στο πλάνο απόκρισης ποιος αποφασίζει αν ένα service principal που απενεργοποίησε το Defender θα ενεργοποιηθεί ξανά.
6. Βάλε το query παραπάνω στα αποθηκευμένα queries του SOC και ενημέρωσε τη βάρδια ότι σε incident με tag **Attack Disruption** μπορεί να δει απομονωμένο server ή απενεργοποιημένη εφαρμογή.

> 📖 **Θέλεις όλη την εικόνα;** Πώς διαβάζεις το αποτέλεσμα κάθε ενέργειας του disruption: **[Preview: Το αποτέλεσμα του attack disruption στο advanced hunting](/posts/previews/defender-xdr-attack-disruption-action-outcomes/)**. Και πού μπαίνει το disruption στην αλυσίδα μιας επίθεσης: **[Η αλυσίδα μιας επίθεσης σε 3D: πού τη σταματά το Microsoft Defender](/posts/alysida-epithesis-3d-microsoft-defender/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [24.α](/kya-1689-2025/#24-α):** πλάνο ανίχνευσης, ανάλυσης και απόκρισης. Η αυτόματη απομόνωση servers και η απενεργοποίηση εφαρμογών μπαίνουν στο πλάνο, μαζί με το ποιος αποφασίζει την επαναφορά.
- **ΚΥΑ 1689/2025 [24.στ](/kya-1689-2025/#24-στ):** αξιολόγηση των διαδικασιών απόκρισης. Μια νέα αυτόματη ενέργεια είναι λόγος να ξαναδείς τις εξαιρέσεις και τα automation levels.
- **ΚΥΑ 1689/2025 [11.β](/kya-1689-2025/#11-β):** ταξινόμηση αγαθών με βάση τη διαθεσιμότητα. Από αυτή προκύπτει ποιοι servers εξαιρούνται από την αυτόματη απομόνωση.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β):** χειρισμός περιστατικών.
- **ISO/IEC 27001 [A.5.26](/iso-27001/#A-5-26) και [A.8.22](/iso-27001/#A-8-22):** response to information security incidents, segregation of networks.
- **GDPR [32.1.β](/gdpr/#32-1-β):** δυνατότητα διασφάλισης της ακεραιότητας και της διαθεσιμότητας των συστημάτων επεξεργασίας.

Τεκμήρια για τον ελεγκτή: η λίστα των servers που εξαιρούνται από την αυτόματη απομόνωση, με αιτιολόγηση και υπεύθυνο, στιγμιότυπο των automation levels ανά device group, η διαδικασία επαναφοράς service principal στο πλάνο απόκρισης, και το αποτέλεσμα του query για τις ενέργειες του disruption.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Automatic attack disruption in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/automatic-attack-disruption) · [Configure automatic attack disruption in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption) · [Exclude assets from automated responses in automatic attack disruption](https://learn.microsoft.com/en-us/defender-xdr/automatic-attack-disruption-exclusions) · [Details and results of an automatic attack disruption action](https://learn.microsoft.com/en-us/defender-xdr/autoad-results) · [What's new in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/whats-new). Η εικόνα του άρθρου είναι από τη σελίδα Automatic attack disruption in Microsoft Defender και δείχνει ένα incident με ενέργεια του disruption γενικά, όχι τις δύο νέες ενέργειες. Σε αυτή την εκτέλεση το αρχείο mc.merill.net δεν ήταν προσβάσιμο, οπότε δεν ελέγχθηκε αν υπάρχει ανακοίνωση του Message Center για την αλλαγή. Σύγκρινε με το Message Center του δικού σου tenant. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 53/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w53/).

Τελευταίος έλεγχος στοιχείων: 31 Δεκ 2026.
