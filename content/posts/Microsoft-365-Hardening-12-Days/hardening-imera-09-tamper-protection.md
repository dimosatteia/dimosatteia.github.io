---
title: "12 ημέρες hardening, Ημέρα 9: Tamper protection παντού"
seoTitle: "Hardening Ημέρα 9: Tamper protection σε όλο τον tenant"
slug: "hardening-imera-09-tamper-protection"
date: 2026-12-21T08:00:00+02:00
lastmod: 2026-12-21T08:00:00+02:00
draft: false
homeHighlight: true
weight: -34
keywords:
  - tamper protection
  - Microsoft Defender Antivirus tamper protection
  - Optional features Defender portal
  - Get-MpComputerStatus IsTamperProtected
  - ransomware disable antivirus
  - troubleshooting mode
tags:
  - Microsoft Defender for Endpoint
  - Microsoft Defender Antivirus
  - Tamper Protection
  - Ransomware
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 9 από 12: ενεργοποιείς το tamper protection για όλο τον tenant από το Defender portal και βρίσκεις τις συσκευές όπου δεν ισχύει."
seoDescription: "Tamper protection σε όλο τον tenant από το Microsoft Defender portal: προϋποθέσεις, προτεραιότητα του Intune, έλεγχος με PowerShell και advanced hunting."
summary: "Πριν κρυπτογραφήσει, ένα ransomware προσπαθεί να σβήσει το antivirus, το real-time protection και το cloud protection. Το tamper protection κλειδώνει αυτές τις ρυθμίσεις, ακόμα και για τοπικό διαχειριστή. Σήμερα το ανοίγεις για όλους και ελέγχεις ότι ισχύει."
categories: ["Endpoint & Device"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-09-defender-advanced-features-tamper-protection.webp"
  alt: "Ο διακόπτης Tamper protection στη σελίδα Optional features του Microsoft Defender portal"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 9"
  relative: false
verification:
  - feature: "Tamper protection για Microsoft Defender Antivirus (Windows)"
    status: "Generally Available"
    license: "Η σελίδα cloud protection το αναφέρει στο Defender for Endpoint Plan 2· διαθέσιμο και στο Defender for Business"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-windows-configure"
    verified: 2026-12-20
mitre: ["T1685", "T1486", "M1040", "M1054"]
---

> 🎄 **Ημέρα 9 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Ένας επιτιθέμενος που έχει αποκτήσει δικαιώματα διαχειριστή σε έναν υπολογιστή θέλει πρώτα να κάνει το antivirus τυφλό. Απενεργοποιεί το real-time protection, το behavior monitoring και το cloud protection, και μετά τρέχει ό,τι θέλει. Χθες έβαλες ASR rules. Σήμερα κλειδώνεις το ίδιο το antivirus. Χωρίς tamper protection, ένας τοπικός διαχειριστής κλείνει το real-time protection με μία εντολή.

Το **tamper protection** κλειδώνει τις βασικές ρυθμίσεις του Microsoft Defender Antivirus στις ασφαλείς τιμές τους. Αλλαγές από εφαρμογές, scripts ή τον τοπικό διαχειριστή μπορεί να φαίνεται ότι πέτυχαν, αλλά δεν εφαρμόζονται. Σε νέες εγκαταστάσεις είναι ήδη ενεργό ως μέρος του built-in protection. Σε παλιότερες, δεν το ξέρεις μέχρι να το ελέγξεις.

## Τι χρειάζεσαι

- **Άδεια:** η σελίδα του Microsoft Learn για το cloud protection το κατατάσσει στο Defender for Endpoint Plan 2. Το Defender for Business το έχει επίσης στα **Advanced features**.
- **Ρόλος:** δικαίωμα **Core security settings (manage)** στο unified RBAC του Defender, που το έχουν οι ρόλοι Security Administrator και Security Operator.
- **Συσκευές onboarded στο Defender for Endpoint.** Σε συσκευή που δεν είναι onboarded, το tamper protection εμφανίζεται ως **Not applicable**.
- **Cloud-delivered protection ενεργό.** Από την έκδοση πλατφόρμας `4.18.2111.5` και μετά, το tamper protection το ενεργοποιεί μόνο του.
- **Έκδοση Defender Antivirus:** platform `4.18.2010.7` και engine `1.1.17600.5` ή νεότερες.

## Βήμα 1: Ενεργοποίησε το για όλο τον tenant

1. Άνοιξε το [Microsoft Defender portal](https://security.microsoft.com) και πήγαινε στο **Settings → Endpoints → General → Optional features**. Στο Microsoft Learn η ίδια σελίδα λέγεται ακόμα **Advanced features**. Ή άνοιξε απευθείας το https://security.microsoft.com/preferences2/endpoints.
2. Βρες το **Tamper protection** και γύρισε τον διακόπτη σε **On**.
3. Πάτα **Save preferences** στο κάτω μέρος της σελίδας.

[![Ο διακόπτης Tamper protection σε On στη σελίδα Optional features](/images/Hardening-12-Days/hardening-09-defender-advanced-features-tamper-protection.webp)](/images/Hardening-12-Days/hardening-09-defender-advanced-features-tamper-protection.webp)
> 📷 **Εικόνα 1:** Το **Tamper protection** σε **On** στη σελίδα **Optional features**.

Αν διαχειρίζεσαι το tamper protection και με πολιτική Intune, η πολιτική έχει προτεραιότητα. Η ρύθμιση του portal δεν αλλάζει ό,τι ορίζει το Intune. Έλεγξε στο Intune ότι καμία πολιτική **Antivirus** δεν το έχει κλειστό.

Στο Intune μπορεί να δεις τη ρύθμιση με νέο όνομα: **Configuration protection (Device)** αντί για **Tamper Protection**. Είναι το configuration protection, που είναι σε Preview. Αν το ενεργοποιήσεις, το tamper protection κλείνει, εκτός αν άλλη πολιτική το κρατά ρητά σε **On**. Γι' αυτό μπορεί να δεις συσκευές ως μη συμμορφούμενες στο query του Βήματος 2.

## Βήμα 2: Βρες τις συσκευές όπου δεν ισχύει

Σε μία συσκευή, τρέξε σε PowerShell:

```powershell
Get-MpComputerStatus | Select-Object IsTamperProtected, RealTimeProtectionEnabled
```

Και τα δύο πρέπει να δείχνουν `True`.

Για όλες τις συσκευές μαζί, τρέξε στο **Advanced hunting**:

```kusto
DeviceTvmSecureConfigurationAssessment
| summarize arg_max(Timestamp, *) by DeviceId, ConfigurationId
| join kind=inner (
    DeviceTvmSecureConfigurationAssessmentKB
    | where ConfigurationName has "tamper"
    | project ConfigurationId, ConfigurationName
  ) on ConfigurationId
| where IsApplicable == 1 and IsCompliant == 0
| project DeviceName, OSPlatform, ConfigurationName, Timestamp
```

Το query παίρνει τους ελέγχους ασφαλούς παραμετροποίησης του Defender Vulnerability Management που αφορούν το tamper protection, χωρίς να χρειάζεται να ξέρεις τον κωδικό τους. Όσες συσκευές βγαίνουν εδώ θέλουν διερεύνηση. Μπορεί να έχουν πολιτική που το κλείνει, παλιά έκδοση πλατφόρμας ή configuration protection χωρίς tamper protection.

## Πώς ελέγχεις ότι δουλεύει

Σε μια συσκευή δοκιμής, άνοιξε PowerShell ως διαχειριστής.

1. Βεβαιώσου πρώτα ότι το tamper protection ισχύει στη συσκευή. Το `IsTamperProtected` πρέπει να είναι `True`, αλλιώς η επόμενη εντολή κλείνει πραγματικά το real-time protection:
   ```powershell
   Get-MpComputerStatus | Select-Object IsTamperProtected, RealTimeProtectionEnabled
   ```
2. Δοκίμασε να κλείσεις το real-time protection και ξαναδές την κατάσταση:
   ```powershell
   Set-MpPreference -DisableRealtimeMonitoring $true
   Get-MpComputerStatus | Select-Object IsTamperProtected, RealTimeProtectionEnabled
   ```

Και τα δύο πρέπει να μείνουν `True`. Η προσπάθεια καταγράφεται και στο **Advanced hunting**:

```kusto
DeviceEvents
| where Timestamp > ago(10d)
| where ActionType == "TamperingAttempt"
```

Αν χρειαστεί ποτέ να αλλάξεις μια προστατευμένη ρύθμιση για διάγνωση, η Microsoft προτείνει το **troubleshooting mode** και όχι το κλείσιμο του tamper protection.

[![Η έξοδος του Get-MpComputerStatus με IsTamperProtected και RealTimeProtectionEnabled True πριν και μετά το Set-MpPreference](/images/Hardening-12-Days/hardening-09-powershell-get-mpcomputerstatus-real-time-protection.webp)](/images/Hardening-12-Days/hardening-09-powershell-get-mpcomputerstatus-real-time-protection.webp)
> 📷 **Εικόνα 2:** Το `Get-MpComputerStatus` μετά την προσπάθεια απενεργοποίησης: το real-time protection μένει ενεργό.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [20.α](/kya-1689-2025/#20-α):** τεχνολογίες ανίχνευσης και εξουδετέρωσης κακόβουλου λογισμικού. Ένα antivirus που μπορεί να κλείσει ο επιτιθέμενος δεν ικανοποιεί την απαίτηση.
- **ΚΥΑ 1689/2025 [14.α](/kya-1689-2025/#14-α):** επιβολή ρυθμίσεων και αποτροπή αλλαγών.
- **Οδηγία NIS2 [21.2.ε](/nis2/#21-2-ε):** ασφάλεια στη συντήρηση των συστημάτων.
- **ISO/IEC 27001 [A.8.7](/iso-27001/#A-8-7) και [A.8.9](/iso-27001/#A-8-9):** protection against malware, configuration management.
- **GDPR [32.1.β](/gdpr/#32-1-β):** ακεραιότητα και ανθεκτικότητα των συστημάτων.

Τεκμήρια για τον ελεγκτή: screenshot της σελίδας **Optional features**, το αποτέλεσμα του query με τις μη συμμορφούμενες συσκευές, και τι έγινε για την καθεμία.

**Αύριο, Ημέρα 10:** Windows LAPS, ώστε κάθε υπολογιστής να έχει άλλο τοπικό password.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Tamper protection overview](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-overview) · [Configure cloud protection in Microsoft Defender Antivirus](https://learn.microsoft.com/en-us/defender-endpoint/cloud-protection-configure) · [Review and edit settings in Microsoft Defender for Business](https://learn.microsoft.com/en-us/defender-business/mdb-portal-advanced-feature-settings).

Τελευταίος έλεγχος στοιχείων: 20 Δεκ 2026.
