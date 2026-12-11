---
title: "12 ημέρες hardening, Ημέρα 7: Μια προσομοίωση phishing με θέμα courier"
seoTitle: "Hardening Ημέρα 7: Προσομοίωση phishing με θέμα courier"
slug: "hardening-imera-07-attack-simulation-courier"
date: 2026-12-19T08:00:00+02:00
lastmod: 2026-12-19T08:00:00+02:00
draft: true
weight: -30
keywords:
  - Attack simulation training
  - προσομοίωση phishing
  - Credential Harvest
  - Defender for Office 365 Plan 2
  - εκπαίδευση προσωπικού phishing
  - courier phishing Χριστούγεννα
tags:
  - Microsoft Defender for Office 365
  - Attack Simulation Training
  - Security Awareness
  - Phishing
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 7 από 12: με το Attack simulation training στήνεις μια προσομοίωση phishing με θέμα παράδοσης δέματος, και όποιος πατήσει το link παίρνει σύντομη εκπαίδευση."
seoDescription: "Προσομοίωση phishing με το Attack simulation training του Defender for Office 365: τεχνική, payload, εκπαίδευση, reports και τεκμήρια για την ΚΥΑ 1689/2025."
summary: "Τις εβδομάδες πριν τα Χριστούγεννα όλοι περιμένουν δέματα, και οι επιτιθέμενοι το ξέρουν. Ένα «η παράδοσή σας καθυστέρησε, επιβεβαιώστε τη διεύθυνση» πιάνει πιο εύκολα από κάθε άλλη εποχή. Σήμερα το δοκιμάζεις εσύ πρώτος, με ασφάλεια."
categories: ["Security Awareness"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-07-attack-simulation-training-credential-harvest.webp"
  alt: "Ο οδηγός δημιουργίας προσομοίωσης στο Attack simulation training του Microsoft Defender portal"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 7"
  relative: false
verification:
  - feature: "Attack simulation training"
    status: "Generally Available"
    license: "Microsoft 365 E5 ή Microsoft Defender for Office 365 Plan 2"
    source: "https://learn.microsoft.com/en-us/defender-office-365/attack-simulation-training-get-started"
    verified: 2026-12-11
mitre: ["T1566.002", "T1598.003", "T1204.001", "M1017"]
---

> 🎄 **Ημέρα 7 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Τις πρώτες έξι ημέρες ρύθμισες συστήματα. Σήμερα δουλεύεις με τους ανθρώπους. Όσο καλά φίλτρα κι αν έχεις, κάποιο phishing θα φτάσει σε ένα inbox. Το ερώτημα είναι τι θα κάνει ο χρήστης: θα πατήσει, θα το αγνοήσει ή θα το αναφέρει;

Το **Attack simulation training** του Defender for Office 365 στέλνει ρεαλιστικά αλλά ακίνδυνα phishing email στους χρήστες σου. Μετρά ποιος πάτησε, ποιος έδωσε κωδικό και ποιος το ανέφερε, και δίνει αυτόματα εκπαίδευση σε όσους χρειάζονται. Αυτή την εποχή το θέμα επιλέγεται μόνο του: ένα δέμα που «καθυστέρησε».

## Τι χρειάζεσαι

- **Άδεια:** Microsoft 365 E5 ή Microsoft Defender for Office 365 Plan 2.
- **Ρόλος:** Attack Simulation Administrator, ή Security Administrator.
- **Ενημέρωση της διοίκησης και του helpdesk.** Θα τους τηλεφωνήσουν χρήστες που θα ρωτούν αν το email είναι αληθινό. Αυτό είναι καλό σημάδι, αρκεί να ξέρουν τι να απαντήσουν.

## Βήμα 1: Ξεκίνα την προσομοίωση

1. Άνοιξε το [Microsoft Defender portal](https://security.microsoft.com) και πήγαινε στο **Email & collaboration → Attack simulation training**. Ή άνοιξε απευθείας το https://security.microsoft.com/attacksimulator.
2. Στην καρτέλα **Simulations**, πάτα **Launch a simulation**.
3. Στο **Select technique**, διάλεξε **Credential Harvest**. Το email έχει ένα link που οδηγεί σε μια σελίδα που ζητά κωδικό, όπως ακριβώς στο πραγματικό phishing. Πάτα **Next**.
4. Στο **Name simulation**, δώσε όνομα, π.χ. `2026-12 Courier Credential Harvest`. Πάτα **Next**.

## Βήμα 2: Διάλεξε payload

1. Στο **Select payload and login page**, στην καρτέλα **Global payloads**, ψάξε payload με θέμα παράδοσης δέματος. Χρησιμοποίησε το **Filter** για να δεις και τη γλώσσα. Ο κατάλογος της Microsoft έχει payloads σε πάνω από 29 γλώσσες.
2. Κοίτα τη στήλη **Predicted compromise rate**. Για πρώτη προσομοίωση, προτίμησε ένα payload μέσης δυσκολίας και όχι το πιο δύσκολο.
3. Αν θέλεις μήνυμα στα Ελληνικά με τα στοιχεία μιας εταιρείας courier που χρησιμοποιείτε, φτιάξε δικό σου στην καρτέλα **Tenant payloads**. Μη χρησιμοποιήσεις λογότυπο ή όνομα πραγματικής εταιρείας χωρίς να το εγκρίνει το νομικό τμήμα.

[![Η επιλογή payload με το Predicted compromise rate στο Attack simulation training](/images/Hardening-12-Days/hardening-07-attack-simulation-training-predicted-compromise-rate.webp)](/images/Hardening-12-Days/hardening-07-attack-simulation-training-predicted-compromise-rate.webp)
> 📷 **Εικόνα 1:** Η σελίδα **Select payload and login page** με τη στήλη **Predicted compromise rate**.

## Βήμα 3: Στόχοι, εκπαίδευση και χρόνος

1. Στο **Target users**, για αρχή διάλεξε μια ομάδα, π.χ. ένα τμήμα ή όσους είναι στο Strict από την Ημέρα 5. Δεν χρειάζεται να στείλεις σε όλους την πρώτη φορά.
2. Στο **Assign training**, άφησε τη Microsoft να προτείνει εκπαίδευση και όρισε προθεσμία ολοκλήρωσης, π.χ. 14 ημέρες.
3. Στο **End user notifications**, κράτα τις προεπιλεγμένες ειδοποιήσεις ή φτιάξε δικές σου στα Ελληνικά.
4. Στο **Launch details**, διάλεξε ημέρα και ώρα εργασίας, όχι παραμονή αργίας. Πάτα **Submit**.

## Πώς ελέγχεις ότι δουλεύει

Μετά από δύο-τρεις ημέρες, άνοιξε την προσομοίωση στην καρτέλα **Simulations** και δες το report. Τα νούμερα που μετράνε είναι τρία: πόσοι πάτησαν το link, πόσοι έδωσαν κωδικό, και πόσοι το ανέφεραν με το κουμπί **Report**. Ο στόχος για την επόμενη φορά είναι λιγότεροι στα δύο πρώτα και περισσότεροι στο τρίτο.

[![Το report μιας προσομοίωσης με clicked, compromised και reported](/images/Hardening-12-Days/hardening-07-attack-simulation-training-simulation-report.webp)](/images/Hardening-12-Days/hardening-07-attack-simulation-training-simulation-report.webp)
> 📷 **Εικόνα 2:** Το report της προσομοίωσης. Κρύψε ονόματα χρηστών πριν το δημοσιεύσεις ή το στείλεις.

> 📖 **Θέλεις όλη την εικόνα;** Δοκίμασε τον εαυτό σου στο **[Κουίζ phishing](/kouiz-phishing/)** και τεκμηρίωσε την εκπαίδευση με το εργαλείο **[Τεκμηρίωση εκπαίδευσης](/tekmiriosi-ekpaideysis/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [21.α](/kya-1689-2025/#21-α):** περιοδικά προγράμματα εκπαίδευσης και ευαισθητοποίησης για όλο το προσωπικό και τη διοίκηση.
- **ΚΥΑ 1689/2025 [21.γ](/kya-1689-2025/#21-γ):** αξιολόγηση και επικαιροποίηση των προγραμμάτων εκπαίδευσης. Τα αποτελέσματα της προσομοίωσης είναι η αξιολόγηση.
- **Οδηγία NIS2 [21.2.ζ](/nis2/#21-2-ζ):** βασικές πρακτικές κυβερνοϋγιεινής και εκπαίδευση.
- **ISO/IEC 27001 [A.6.3](/iso-27001/#A-6-3):** information security awareness, education and training.
- **GDPR [32.4](/gdpr/#32-4):** όσοι επεξεργάζονται προσωπικά δεδομένα ενεργούν μόνο σύμφωνα με τις οδηγίες του υπευθύνου.

Τεκμήρια για τον ελεγκτή: το report της προσομοίωσης με ημερομηνία, το ποσοστό ολοκλήρωσης της εκπαίδευσης, και το πλάνο για την επόμενη προσομοίωση.

**Αύριο, Ημέρα 8:** τα ASR rules του Defender for Endpoint σε block.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Simulate a phishing attack with Attack simulation training](https://learn.microsoft.com/en-us/defender-office-365/attack-simulation-training-simulations) · [Payloads in Attack simulation training](https://learn.microsoft.com/en-us/defender-office-365/attack-simulation-training-payloads).

Τελευταίος έλεγχος στοιχείων: 11 Δεκ 2026.
