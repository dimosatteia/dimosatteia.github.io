---
title: "Preview: Remote Registry Hardening στο predictive shielding"
seoTitle: "Preview: Remote Registry Hardening στο Defender"
slug: "defender-endpoint-remote-registry-hardening"
date: 2026-12-25T08:10:00+02:00
lastmod: 2026-12-25T08:10:00+02:00
draft: true
keywords:
  - Remote Registry Hardening
  - predictive shielding
  - Microsoft Defender for Endpoint
  - registry hives
  - κλοπή διαπιστευτηρίων
  - DisruptionAndResponseEvents
  - RemoteRegistryRpcBlocked
tags:
  - Microsoft Defender for Endpoint
  - Microsoft Defender XDR
  - Predictive Shielding
  - Automatic Attack Disruption
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Το predictive shielding του Defender for Endpoint μπλοκάρει πλέον την αποθήκευση των registry hives από απόσταση σε συσκευές Windows που κινδυνεύουν από κλοπή διαπιστευτηρίων."
seoDescription: "Remote Registry Hardening σε Preview: το predictive shielding μπλοκάρει την απομακρυσμένη αποθήκευση registry hives. Πώς το βλέπεις, το ψάχνεις και το αναιρείς."
summary: "Όταν το Defender προβλέπει ότι ένας επιτιθέμενος θα κλέψει διαπιστευτήρια από μια συσκευή Windows, μπορεί πλέον να μπλοκάρει την αποθήκευση των registry hives της από απόσταση. Δες τι αλλάζει, πώς το βλέπει η βάρδια και πώς το ελέγχεις στο advanced hunting."
categories: ["Endpoint & Device"]
releases:
  - "preview"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-xdr/media/shield-predict-threats-manage/shield-predict-threats-view-activities.png"
  alt: "Η καρτέλα Activities ενός incident στο Microsoft Defender portal, φιλτραρισμένη στην κατηγορία Response, με ενέργειες του predictive shielding όπως Contain User, GPO Hardening και SafeBoot Hardening"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Remote Registry Hardening: μπλοκάρισμα της απομακρυσμένης αποθήκευσης registry hives σε συσκευές Windows που κινδυνεύουν"
    status: "Public Preview"
    license: "Άδεια Defender for Endpoint"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts#remote-registry-hardening"
    verified: 2026-12-24
  - feature: "Γεγονότα RemoteRegistryHardening στο DisruptionAndResponseEvents"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/shield-predict-threats-manage#investigate-remote-registry-hardening"
    verified: 2026-12-24
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1021", "M1035", "M1043"]
---

Σε μια επίθεση στο Active Directory, το επόμενο βήμα μετά από μια παραβιασμένη συσκευή είναι συχνά τα διαπιστευτήρια μιας άλλης. Το **predictive shielding** του Microsoft Defender προσπαθεί να το προλάβει: προβλέπει ποιες συσκευές είναι οι επόμενοι στόχοι και τις θωρακίζει πριν φτάσει εκεί ο επιτιθέμενος.

Από τον **Δεκέμβριο 2026**, σε **Preview**, η θωράκιση αυτή έχει μια ακόμα ενέργεια: το **Remote Registry Hardening**. Όταν μια συσκευή Windows κινδυνεύει από κλοπή διαπιστευτηρίων, το Defender for Endpoint μπλοκάρει την αποθήκευση των registry hives της από απομακρυσμένο υπολογιστή.

## Τι αλλάζει

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Preview, όπως και όλο το predictive shielding |
| Πότε ενεργοποιείται | Όταν το predictive shielding κρίνει ότι μια συσκευή Windows κινδυνεύει από κλοπή διαπιστευτηρίων |
| Τι μπλοκάρει | Την αποθήκευση των registry hives της συσκευής από απομακρυσμένο υπολογιστή |
| Τι δεν αλλάζει | Η υπηρεσία Remote Registry μένει ενεργή, και οι τοπικές λειτουργίες του registry δεν επηρεάζονται |
| Ποια συσκευή προστατεύεται | Ο προβλεπόμενος στόχος, που μπορεί να είναι άλλη συσκευή από εκείνη που έβγαλε το alert |
| Άδεια | Οι ενέργειες του predictive shielding βασίζονται στο Defender for Endpoint και θέλουν άδεια Defender for Endpoint. Η πηγή δεν διευκρινίζει plan |
| Ημερομηνίες | Η σελίδα «What's new» το καταγράφει τον Δεκέμβριο 2026, χωρίς ημερομηνίες διάθεσης |

## Πώς δουλεύει στην πράξη

**Δεν ρυθμίζεις τίποτα.** Όπως και το automatic attack disruption, το predictive shielding αποφασίζει μόνο του πότε θα εφαρμόσει μια πολιτική. Συνδυάζει την ενεργή δραστηριότητα της επίθεσης με το exposure graph του οργανισμού: ποιες συσκευές και ταυτότητες συνδέονται, ποια δικαιώματα έχουν, ποιες ευπάθειες υπάρχουν. Μπορείς όμως να το ξεκινήσεις και από δικό σου custom detection, με τα protection actions του rule.

**Η βάρδια το βλέπει στο incident.** Στη σελίδα **Incidents** φιλτράρεις με το tag **Predictive Shielding**. Στην καρτέλα **Activities** του incident, με κατηγορία **Response**, η στήλη **Type** δείχνει τις ενέργειες και η στήλη **Policy status** ποιες πολιτικές ισχύουν τώρα. Προσοχή: η στήλη **Performed by** γράφει **Attack Disruption** και για τις ενέργειες του predictive shielding.

**Το ελέγχεις στο advanced hunting.** Τα γεγονότα γράφονται στον `DisruptionAndResponseEvents` με `PolicyName` `RemoteRegistryHardening`:

| ActionType | Τι σημαίνει |
|---|---|
| `RemoteRegistryRpcBlocked` | Μπλοκαρίστηκε αποθήκευση του registry από απόσταση (`ReportType` = `Prevented`) |
| `RemoteRegistryHardeningPolicyApplied` | Η συσκευή εφάρμοσε την πολιτική (`ReportType` = `PolicyUpdated`, `IsPolicyOn` = `true`) |
| `RemoteRegistryHardeningPolicyRemoved` | Η συσκευή αφαίρεσε την πολιτική (`ReportType` = `PolicyUpdated`, `IsPolicyOn` = `false`) |

Μόνο το πρώτο δείχνει πραγματικό μπλοκάρισμα. Τα άλλα δύο είναι αλλαγές πολιτικής. Το query του Microsoft Learn για μία συσκευή:

```kusto
let affectedDevice = "YOUR_DEVICE_ID";
DisruptionAndResponseEvents
| where Timestamp > ago(7d) and DeviceId == affectedDevice
| where PolicyName == "RemoteRegistryHardening"
| where (ReportType == "Prevented" and ActionType == "RemoteRegistryRpcBlocked")
    or (ReportType == "PolicyUpdated" and ActionType in ("RemoteRegistryHardeningPolicyApplied", "RemoteRegistryHardeningPolicyRemoved"))
| project Timestamp, DeviceName, ActionType, ReportType, IsPolicyOn
| order by Timestamp asc
```

**Αναιρείται.** Από την καρτέλα **Activity** του incident επιλέγεις την ενέργεια, ή την αναιρείς από το **Action center**.

**Το Defender for Identity βοηθά.** Η Microsoft προτείνει τον sensor του Defender for Identity, που προσθέτει usernames, στοιχεία του Active Directory και group memberships στα alerts και κάνει την πρόβλεψη πιο ακριβή.

## Τι κάνεις τώρα

1. Στο Defender portal, **Investigation & response → Incidents**, φίλτραρε με το tag **Predictive Shielding** και δες αν έχεις ήδη τέτοια incidents.
2. Ενημέρωσε το runbook της βάρδιας: τι σημαίνει το **Remote Registry Hardening** στην καρτέλα **Activities**, ότι το **Performed by** γράφει **Attack Disruption**, και ποιος αποφασίζει την αναίρεση.
3. Κατέγραψε τα εργαλεία διαχείρισης ή backup που αποθηκεύουν registry από απόσταση, για να ξέρει η βάρδια τι να ελέγξει αν μια τέτοια εργασία αποτύχει σε συσκευή με ενεργή πολιτική.
4. Στο **Hunting → Advanced hunting**, αποθήκευσε τα queries του Microsoft Learn για τα `RemoteRegistryRpcBlocked` και για τις συσκευές με ενεργή πολιτική ανά domain.
5. Αν δεν έχεις τον sensor του Defender for Identity στους domain controllers, βάλ' τον στο πλάνο, μαζί με τον έλεγχο της άδειας που θέλει.

> 📖 **Θέλεις όλη την εικόνα;** Πού μπαίνουν το attack disruption και η κλοπή διαπιστευτηρίων στην αλυσίδα μιας επίθεσης: **[Η αλυσίδα μιας επίθεσης σε 3D: πού τη σταματά το Microsoft Defender](/posts/alysida-epithesis-3d-microsoft-defender/)**. Για τον πίνακα `DisruptionAndResponseEvents`: **[Preview: Το αποτέλεσμα του attack disruption στο advanced hunting](/posts/previews/defender-xdr-attack-disruption-action-outcomes/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [19.η](/kya-1689-2025/#19-η):** περιορισμός των δικτυακών υπηρεσιών στο απολύτως απαραίτητο. Η αποθήκευση του registry από απόσταση κόβεται εκεί που ο κίνδυνος είναι υψηλός.
- **ΚΥΑ 1689/2025 [24.α](/kya-1689-2025/#24-α):** πλάνο ανίχνευσης και απόκρισης. Η αυτόματη ενέργεια και ο τρόπος αναίρεσής της γράφονται στο runbook.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β):** χειρισμός περιστατικών.
- **ISO/IEC 27001 [A.5.26](/iso-27001/#A-5-26) και [A.8.20](/iso-27001/#A-8-20):** response to information security incidents, networks security.
- **GDPR [32.1.β](/gdpr/#32-1-β):** διασφάλιση του απορρήτου και της ακεραιότητας των συστημάτων επεξεργασίας. Τα διαπιστευτήρια ανοίγουν τον δρόμο προς τα προσωπικά δεδομένα.

Τεκμήρια για τον ελεγκτή: το runbook με την ενέργεια και τον υπεύθυνο αναίρεσης, το αποτέλεσμα του query για τα `RemoteRegistryRpcBlocked` ανά μήνα, και για κάθε αναίρεση η αιτιολόγηση και ποιος την ενέκρινε.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Predictive shielding in Microsoft Defender (Preview)](https://learn.microsoft.com/en-us/defender-xdr/shield-predict-threats) · [Manage predictive shielding in Microsoft Defender (Preview)](https://learn.microsoft.com/en-us/defender-xdr/shield-predict-threats-manage) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint). Η εικόνα του άρθρου είναι από τη σελίδα Manage predictive shielding και δείχνει ενέργειες του predictive shielding γενικά, όχι ειδικά το Remote Registry Hardening. Το αρχείο mc.merill.net δεν ήταν προσβάσιμο στον έλεγχο αυτής της εβδομάδας, οπότε δεν ελέγχθηκε αν υπάρχει ανακοίνωση του Message Center. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 52/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w52/).

Τελευταίος έλεγχος στοιχείων: 24 Δεκ 2026.
