---
title: "12 ημέρες hardening, Ημέρα 6: Σταμάτα το αυτόματο forwarding προς τα έξω"
seoTitle: "Hardening Ημέρα 6: Automatic forwarding Off"
slug: "hardening-imera-06-automatic-forwarding"
date: 2026-12-18T08:00:00+02:00
lastmod: 2026-12-18T08:00:00+02:00
draft: true
weight: -28
keywords:
  - automatic external email forwarding
  - outbound spam policy Automatic forwarding rules
  - Off - Forwarding is disabled
  - inbox rule forwarding BEC
  - Auto forwarded messages report
  - 5.7.520 Access denied
tags:
  - Exchange Online
  - Exchange Online Protection
  - Email Security
  - Business Email Compromise
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 6 από 12: βάζεις ρητά Off στο automatic forwarding της outbound spam policy, γιατί η προεπιλογή δεν σημαίνει το ίδιο σε κάθε tenant."
seoDescription: "Κλείσε το αυτόματο external forwarding στο Exchange Online: outbound spam policy, εξαιρέσεις, Auto forwarded messages report και τεκμήρια για ΚΥΑ και GDPR."
summary: "Μία από τις πρώτες κινήσεις μετά από παραβίαση λογαριασμού είναι ένα inbox rule που προωθεί αθόρυβα τα email σε εξωτερική διεύθυνση. Το Microsoft 365 μπορεί να το μπλοκάρει για όλους, αλλά μόνο αν η ρύθμιση είναι ρητά κλειστή. Σήμερα την ελέγχεις."
categories: ["Email & Collaboration"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-06-defender-anti-spam-outbound-policy.webp"
  alt: "Η λίστα Anti-spam policies με την outbound policy στο Microsoft Defender portal"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 6"
  relative: false
verification:
  - feature: "Outbound spam policy: Automatic forwarding rules (Off - Forwarding is disabled)"
    status: "Generally Available"
    license: "Ενσωματωμένα χαρακτηριστικά ασφάλειας (Exchange Online Protection) σε όλα τα cloud mailboxes"
    source: "https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding"
    verified: 2026-12-11
mitre: ["T1114.003", "T1564.008", "T1586.002", "M1054"]
---

> 🎄 **Ημέρα 6 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Όταν ένας επιτιθέμενος μπαίνει σε ένα mailbox, συχνά δεν κάνει τίποτα θορυβώδες. Φτιάχνει ένα inbox rule που προωθεί σε μια εξωτερική διεύθυνση κάθε email με λέξεις όπως «τιμολόγιο» ή «πληρωμή», και περιμένει. Εβδομάδες μετά, στέλνει στον σωστό πελάτη ένα email με «νέο IBAN». Αυτό είναι το business email compromise.

Το Microsoft 365 μπορεί να μπλοκάρει το αυτόματο forwarding σε εξωτερικούς παραλήπτες για όλους τους χρήστες, μέσα από την **outbound spam policy**. Το πρόβλημα είναι η προεπιλογή. Η τιμή **Automatic - System-controlled** άλλαξε το 2021 ώστε να σημαίνει «κλειστό» για νέους tenants, αλλά σε tenants που τη χρησιμοποιούσαν ήδη μπορεί να σημαίνει ακόμα «ανοιχτό». Η Microsoft προτείνει να βάλεις ρητά **Off**.

## Τι χρειάζεσαι

- **Άδεια:** τίποτα επιπλέον. Οι outbound spam policies είναι μέρος των ενσωματωμένων χαρακτηριστικών ασφάλειας όλων των cloud mailboxes.
- **Ρόλος:** Security Administrator.
- **Τη λίστα με όσους χρειάζονται πραγματικά forwarding**, π.χ. ένα shared mailbox που προωθεί σε εξωτερικό λογιστή.

## Βήμα 1: Δες ποιος κάνει ήδη forwarding

Πριν κλείσεις κάτι, μάθε τι θα σπάσει:

1. Άνοιξε το [Exchange admin center](https://admin.exchange.microsoft.com) και πήγαινε στο **Reports → Mail flow**.
2. Άνοιξε το **Auto forwarded messages report**. Δείχνει ποιοι χρήστες προωθούν αυτόματα email σε εξωτερικούς παραλήπτες και με ποιον τρόπο.
3. Για κάθε χρήστη αποφασίζεις: χρειάζεται εξαίρεση ή όχι; Ένα forwarding που κανείς δεν ξέρει γιατί υπάρχει το ελέγχεις ως πιθανή παραβίαση, και με το εργαλείο [Ποιος διαβάζει το mailbox σου;](/poios-diavazei-to-mailbox-sou/).

## Βήμα 2: Βάλε Off στην προεπιλεγμένη πολιτική

1. Άνοιξε το [Microsoft Defender portal](https://security.microsoft.com) και πήγαινε στο **Email & collaboration → Policies & rules → Threat policies → Anti-spam**.
2. Επίλεξε το **Anti-spam outbound policy (Default)**.
3. Στο flyout πάτα **Edit protection settings**.
4. Στην ενότητα **Forwarding rules**, στο **Automatic forwarding rules**, διάλεξε **Off - Forwarding is disabled**.
5. Πάτα **Save**.

[![Η ρύθμιση Automatic forwarding rules σε Off - Forwarding is disabled](/images/Hardening-12-Days/hardening-06-outbound-spam-policy-automatic-forwarding-off.webp)](/images/Hardening-12-Days/hardening-06-outbound-spam-policy-automatic-forwarding-off.webp)
> 📷 **Εικόνα 1:** Η ενότητα **Forwarding rules** της προεπιλεγμένης outbound policy με **Off - Forwarding is disabled**.

Η ρύθμιση κλείνει και τα inbox rules των χρηστών και το mailbox forwarding (SMTP forwarding) που ορίζουν οι διαχειριστές. Το forwarding μεταξύ εσωτερικών χρηστών δεν επηρεάζεται.

## Βήμα 3: Φτιάξε εξαίρεση μόνο όπου χρειάζεται

1. Στη σελίδα **Anti-spam policies**, πάτα **Create policy → Outbound**.
2. Δώσε όνομα, π.χ. `Outbound-Forwarding-Allowed`, και στους χρήστες βάλε μόνο τα mailboxes που ενέκρινες στο Βήμα 1.
3. Στο **Automatic forwarding rules**, διάλεξε **On - Forwarding is enabled**.
4. Ολοκλήρωσε και κατέγραψε την εξαίρεση με αιτιολόγηση.

Αν θέλεις να επιτρέψεις forwarding μόνο προς συγκεκριμένα domains, το κάνεις με **Remote domains** στο Exchange admin center. Όταν μια ρύθμιση επιτρέπει και μια άλλη μπλοκάρει, συνήθως κερδίζει το μπλοκάρισμα.

## Πώς ελέγχεις ότι δουλεύει

Με λογαριασμό δοκιμής, φτιάξε στο Outlook ένα inbox rule που προωθεί σε προσωπικό σου email. Στείλε ένα μήνυμα στον λογαριασμό δοκιμής. Το forwarding πρέπει να αποτύχει, με μήνυμα επιστροφής (NDR) που γράφει `5.7.520 Access denied, Your organization does not allow external forwarding`.

[![Το NDR 5.7.520 για αυτόματο forwarding που μπλοκαρίστηκε](/images/Hardening-12-Days/hardening-06-ndr-5-7-520-external-forwarding-blocked.webp)](/images/Hardening-12-Days/hardening-06-ndr-5-7-520-external-forwarding-blocked.webp)
> 📷 **Εικόνα 2:** Το μήνυμα επιστροφής (NDR) `5.7.520` όταν ένα αυτόματο forwarding μπλοκάρεται.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [20.γ](/kya-1689-2025/#20-γ):** έλεγχος των μηνυμάτων ηλεκτρονικού ταχυδρομείου.
- **ΚΥΑ 1689/2025 [11.γ](/kya-1689-2025/#11-γ):** πολιτική ορθής χρήσης δεδομένων. Το forwarding σε προσωπικά email είναι διαρροή.
- **Οδηγία NIS2 [21.2.θ](/nis2/#21-2-θ):** ασφάλεια ανθρώπινου δυναμικού και έλεγχος πρόσβασης.
- **ISO/IEC 27001 [A.5.14](/iso-27001/#A-5-14) και [A.8.12](/iso-27001/#A-8-12):** information transfer, data leakage prevention.
- **GDPR [5.1.στ](/gdpr/#5-1-στ) και [32.1.β](/gdpr/#32-1-β):** ακεραιότητα και εμπιστευτικότητα των προσωπικών δεδομένων.

Τεκμήρια για τον ελεγκτή: screenshot της προεπιλεγμένης outbound policy με **Off**, η λίστα εξαιρέσεων με αιτιολόγηση, και το **Auto forwarded messages report** πριν και μετά την αλλαγή.

**Αύριο, Ημέρα 7:** μια προσομοίωση phishing με θέμα courier, την εποχή που έρχονται τα περισσότερα δέματα.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Configure outbound spam policies](https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-configure) · [Recommended email and collaboration threat policy settings](https://learn.microsoft.com/en-us/defender-office-365/recommended-settings-for-eop-and-office365) · [Auto forwarded messages report](https://learn.microsoft.com/en-us/exchange/monitoring/mail-flow-reports/mfr-auto-forwarded-messages-report).

Τελευταίος έλεγχος στοιχείων: 11 Δεκ 2026.
