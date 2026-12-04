---
title: "Generally Available: Tamper protection σε audit mode για Linux"
seoTitle: "GA: Tamper protection σε audit mode στο MDE για Linux"
slug: "defender-endpoint-linux-tamper-protection-audit-mode"
date: 2026-12-04T08:05:00+02:00
lastmod: 2026-12-04T08:05:00+02:00
draft: false
keywords:
  - Microsoft Defender for Endpoint Linux
  - tamper protection Linux
  - audit mode
  - mdatp health tamper_protection
  - TamperingAttempt advanced hunting
  - eBPF BTF kernel
  - alert tuning tampering
tags:
  - Microsoft Defender for Endpoint
  - Linux
  - Tamper Protection
  - Endpoint Security
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Το Defender for Endpoint για Linux ενεργοποιεί από προεπιλογή το tamper protection σε audit mode, σε GA. Τι εντοπίζει, τι προϋποθέσεις έχει και πώς ετοιμάζεις τη βάρδια για τα alerts."
seoDescription: "Tamper protection σε audit mode για Linux στο Defender for Endpoint, ενεργό από προεπιλογή. Προϋποθέσεις, έλεγχος με mdatp και alert tuning."
summary: "Ο root σε έναν Linux server μπορούσε ως τώρα να σταματήσει ή να πειράξει τον Defender χωρίς να το ξέρεις. Με το tamper protection σε audit mode, ενεργό από προεπιλογή από τις αρχές Δεκεμβρίου, κάθε τέτοια προσπάθεια αφήνει alert. Δες τι χρειάζεται και πώς ελέγχεις ότι δουλεύει."
categories: ["Endpoint & Device"]
releases:
  - "generally-available"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-endpoint/media/tampering-sensor-portal.png"
  alt: "Το alert Tampering with the Microsoft Defender for Endpoint sensor στο Microsoft Defender portal"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Tamper protection σε audit mode για Defender for Endpoint σε Linux, ενεργό από προεπιλογή"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-linux-audit-mode"
    verified: 2026-12-04
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1685", "M1047"]
---

Ο πρώτος στόχος ενός επιτιθέμενου που αποκτά root σε έναν Linux server είναι συχνά ο ίδιος ο EDR. Σταματά το service, αλλάζει το αρχείο ρυθμίσεων, σβήνει ένα binary. Στα Windows αυτό το εμποδίζει το tamper protection εδώ και χρόνια. Στο Linux ως τώρα μπορούσε να γίνει χωρίς να το δεις, εκτός αν κάποιος πρόσεχε ότι η συσκευή σταμάτησε να αναφέρει.

Από τον **Δεκέμβριο 2026**, σε **Generally Available**, το Microsoft Defender for Endpoint για Linux έχει tamper protection σε **audit mode**, ενεργό από προεπιλογή.

## Τι αλλάζει

Το audit mode εντοπίζει και βγάζει alert για τις εξής ενέργειες, από οποιονδήποτε χρήστη, και από τον root:

- αλλαγή στα αρχεία ρυθμίσεων του Defender for Endpoint,
- διαγραφή αρχείων ρυθμίσεων, state files και binaries,
- μετονομασία ή μετακίνηση των ίδιων αρχείων,
- τερματισμό των processes του Defender, και restart των services του.

Δεν μπλοκάρει τίποτα. Η ενέργεια γίνεται, αλλά καταγράφεται.

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Generally Available (σελίδα «What's new», Δεκέμβριος 2026) |
| Έκδοση | `101.26102.0001` (Dec 2026) ή νεότερη |
| Ενεργοποίηση | Από προεπιλογή, με σταδιακή διάθεση από τις αρχές Δεκεμβρίου 2026. Δεν χρειάζεται ρύθμιση |
| Δίκτυο | Πρόσβαση στο `https://config.edge.skype.com/config/v1` |
| Kernel | eBPF με BPF Type Format (BTF), με ελάχιστη έκδοση ανά διανομή |
| Άδεια | Δεν αναφέρεται ειδικά |

Μια παρατήρηση για τη φάση: η σελίδα «What's new» και η σελίδα του audit mode το δίνουν ως GA και ενεργό από προεπιλογή, ενώ η γενική σελίδα «Tamper protection overview» γράφει ακόμα ότι στο Linux είναι σε Preview. Η τεκμηρίωση δεν έχει ευθυγραμμιστεί πλήρως.

## Τι να προσέξεις

**Ο kernel.** Το tamper protection χρειάζεται kernel με BTF. Το Microsoft Learn δίνει πίνακα με ελάχιστες εκδόσεις, π.χ. RHEL 9 από `5.14.0-70`, Debian 12 από `6.1.0-9`, Ubuntu 24.04 από `6.8.0`. Για Ubuntu 20.04 και 22.04, οι generic kernels `5.15.0-144`, `5.15.0-150`, `5.15.0-151` και `5.15.0-152` δεν υποστηρίζονται. Σε παλιότερες διανομές, το tamper protection απλά δεν θα ενεργοποιηθεί.

**Οι νόμιμες αλλαγές.** Αν τα εργαλεία διαχείρισης ρυθμίσεων (Ansible, Puppet, scripts) αλλάζουν το `mdatp_managed.json` ή κάνουν restart στο service, θα βγάζουν alerts. Το Microsoft Learn προτείνει alert tuning rules για τη γνωστή και εγκεκριμένη δραστηριότητα. Μην τα αγνοείς χωρίς κανόνα: αν η βάρδια συνηθίσει να κλείνει alerts tampering, θα κλείσει και το πραγματικό.

**Όχι κάθε προσπάθεια γίνεται alert.** Σύμφωνα με τη γενική σελίδα για το tamper protection, δραστηριότητα που δεν συσχετίζεται με κάτι ύποπτο μπορεί να μη βγάλει δικό της alert. Μένει όμως στο device timeline και στο advanced hunting, στον πίνακα `DeviceEvents` με `ActionType == "TamperingAttempt"`.

## Τι κάνεις τώρα

1. Σε μερικούς Linux servers, τρέξε `mdatp health --details tamper_protection`. Περιμένεις `tamper_protection_enforcement_level : "audit"` και κενό `tamper_protection_errors`.
2. Αν βλέπεις `disabled`, έλεγξε την έκδοση του agent, τον kernel σε σχέση με τον πίνακα του Microsoft Learn και την πρόσβαση στο `config.edge.skype.com`.
3. Σε μηχάνημα δοκιμής, άνοιξε με `sudo vim /etc/opt/microsoft/mdatp/managed/mdatp_managed.json`, άλλαξε κάτι και αποθήκευσε. Δες το alert στο **Assets → Devices →** συσκευή **→ Incidents and alerts** και στο **Timeline**.
4. Στο **Advanced hunting**, τρέξε το query του `DeviceEvents` με `ActionType == "TamperingAttempt"` για τις τελευταίες ημέρες και φίλτραρε με το device ID (`mdatp health --field edr_device_id`).
5. Για κάθε εργαλείο που αλλάζει νόμιμα τις ρυθμίσεις, φτιάξε alert tuning rule με συγκεκριμένο process και συσκευές, όχι γενική εξαίρεση.
6. Πρόσθεσε στο runbook της βάρδιας τι σημαίνει ένα alert tampering σε Linux και ποιον ειδοποιεί.

> 📖 **Θέλεις όλη την εικόνα;** Πώς δουλεύει το Defender for Endpoint, από το onboarding ως την απόκριση: **[Microsoft Defender for Endpoint: Μια πρακτική περιήγηση](/posts/microsoft-defender-up-close-series/microsoft-defender-for-endpoint-deep-dive/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [20.α](/kya-1689-2025/#20-α):** η προστασία από κακόβουλο λογισμικό σε διακομιστές μετρά μόνο αν παραμένει ενεργή. Το tamper protection δείχνει πότε κάποιος προσπαθεί να τη σβήσει.
- **ΚΥΑ 1689/2025 [24.ε](/kya-1689-2025/#24-ε):** κατάλληλα όρια και συνθήκες ειδοποίησης. Τα alert tuning rules για τις εγκεκριμένες αλλαγές είναι ακριβώς αυτό.
- **Οδηγία NIS2 [21.2.β](/nis2/#21-2-β):** χειρισμός περιστατικών. Η απενεργοποίηση του EDR είναι συχνά το πρώτο βήμα μιας επίθεσης.
- **ISO/IEC 27001 [A.8.7](/iso-27001/#A-8-7), [A.8.9](/iso-27001/#A-8-9) και [A.8.16](/iso-27001/#A-8-16):** protection against malware, configuration management, monitoring activities.
- **GDPR [32.1.β](/gdpr/#32-1-β):** η ακεραιότητα των συστημάτων επεξεργασίας περιλαμβάνει και την ακεραιότητα των μέτρων που τα προστατεύουν.

Τεκμήρια για τον ελεγκτή: έξοδος του `mdatp health --details tamper_protection` από δείγμα servers με ημερομηνία, λίστα των servers όπου δεν ενεργοποιήθηκε και γιατί, τα alert tuning rules με την αιτιολόγησή τους, και ένα alert από τη δοκιμή του βήματος 3.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Tamper protection overview](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-overview) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Configure tamper protection for Microsoft Defender for Endpoint on macOS](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-macos-configure). Η σελίδα για το Linux δεν έχει screenshot, οπότε η εικόνα είναι από τη σελίδα για το macOS και δείχνει alert tampering στο Defender portal. Στο αρχείο mc.merill.net δεν βρέθηκε ανακοίνωση του Message Center για τη δυνατότητα, στις αναρτήσεις από τις 27 Νοεμβρίου έως τις 4 Δεκεμβρίου 2026. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 49/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/).

Τελευταίος έλεγχος στοιχείων: 4 Δεκ 2026.
