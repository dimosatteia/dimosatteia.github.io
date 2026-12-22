---
title: "12 ημέρες hardening, Ημέρα 10: Windows LAPS, τέλος στο κοινό τοπικό password"
seoTitle: "Hardening Ημέρα 10: Windows LAPS με Microsoft Entra ID"
slug: "hardening-imera-10-windows-laps"
date: 2026-12-22T08:00:00+02:00
lastmod: 2026-12-22T08:00:00+02:00
draft: false
homeHighlight: true
weight: -36
keywords:
  - Windows LAPS
  - Local Administrator Password Solution
  - Windows LAPS Microsoft Entra ID
  - Intune account protection LAPS
  - pass-the-hash
  - local administrator password
tags:
  - Windows LAPS
  - Microsoft Intune
  - Microsoft Entra ID
  - Endpoint Security
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 10 από 12: με το Windows LAPS κάθε υπολογιστής έχει δικό του password τοπικού διαχειριστή, φυλαγμένο στο Microsoft Entra ID."
seoDescription: "Ενεργοποίησε το Windows LAPS με Microsoft Entra ID και Intune: ρύθμιση στο Entra, πολιτική Account protection, ανάκτηση password και τεκμήρια."
summary: "Αν όλοι οι υπολογιστές έχουν τοπικό Administrator με το ίδιο password, ένας παραβιασμένος σταθμός ανοίγει την πόρτα σε όλους. Το Windows LAPS είναι ενσωματωμένο στα Windows και δίνει σε κάθε συσκευή δικό της password. Σήμερα το ενεργοποιείς."
categories: ["Endpoint & Device"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-10-entra-device-settings-enable-laps.webp"
  alt: "Η ρύθμιση Enable Microsoft Entra Local Administrator Password Solution (LAPS) στο Device settings του Microsoft Entra admin center"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 10"
  relative: false
verification:
  - feature: "Windows LAPS με backup στο Microsoft Entra ID, μέσω Intune"
    status: "Generally Available"
    license: "Microsoft Intune Plan 1· Microsoft Entra ID Free αρκεί για όλες τις λειτουργίες του LAPS"
    source: "https://learn.microsoft.com/en-us/intune/device-security/laps/overview"
    verified: 2026-12-22
mitre: ["T1078.003", "T1550.002", "T1021", "M1026"]
---

> 🎄 **Ημέρα 10 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Κάθε υπολογιστής με Windows έχει έναν ενσωματωμένο τοπικό λογαριασμό διαχειριστή, με πλήρη δικαιώματα στη συσκευή. Σε πολλές εταιρείες, όλοι οι υπολογιστές βγήκαν από το ίδιο image, με το ίδιο password σε αυτόν τον λογαριασμό. Ένας επιτιθέμενος που παίρνει το hash του από έναν σταθμό μπορεί να το χρησιμοποιήσει σε όλους, με pass-the-hash, χωρίς καν να ξέρει τον κωδικό.

Το **Windows LAPS (Local Administrator Password Solution)** είναι ενσωματωμένο στα Windows. Δίνει μοναδικό password σε κάθε συσκευή, το αλλάζει τακτικά και το αποθηκεύει κρυπτογραφημένο στο Microsoft Entra ID ή στο Active Directory. Όταν το χρειαστείς για υποστήριξη, το βλέπεις από το portal.

## Τι χρειάζεσαι

- **Άδεια:** για τη διαχείριση με Intune, Microsoft Intune Plan 1. Η Microsoft γράφει ότι το Microsoft Entra ID Free αρκεί για όλες τις λειτουργίες του LAPS.
- **Ρόλοι:** Cloud Device Administrator στο Entra για την ενεργοποίηση, και Endpoint Security Manager στο Intune για την πολιτική.
- **Συσκευές Microsoft Entra joined ή hybrid joined, με την ενημέρωση ασφαλείας του Απριλίου 2023 ή νεότερη.** Το Intune δεν υποστηρίζει LAPS σε συσκευές workplace-joined.
- **Ενεργό τοπικό λογαριασμό διαχειριστή.** Το LAPS διαχειρίζεται τον λογαριασμό που υπάρχει, δεν τον δημιουργεί, εκτός αν ρυθμίσεις την αυτόματη διαχείριση λογαριασμού.

## Βήμα 1: Ενεργοποίησε το LAPS στο Microsoft Entra ID

Από προεπιλογή, το Entra ID δεν δέχεται passwords LAPS από τις συσκευές.

1. Άνοιξε το [Microsoft Entra admin center](https://entra.microsoft.com) και πήγαινε στο **Entra ID → Devices → Overview → Device settings**.
2. Στο **Enable Microsoft Entra Local Administrator Password Solution (LAPS)**, διάλεξε **Yes**.
3. Πάτα **Save**.

## Βήμα 2: Φτιάξε την πολιτική στο Intune

1. Άνοιξε το [Microsoft Intune admin center](https://intune.microsoft.com) και πήγαινε στο **Endpoint security → Account protection**. Πάτα **Create Policy**.
2. Στο **Platform** διάλεξε **Windows**, στο **Profile** διάλεξε **Local admin password solution (Windows LAPS)** και πάτα **Create**.
3. Δώσε όνομα, π.χ. `LAPS-Windows-EntraID`.
4. Στο **Configuration settings**:
   - **Backup Directory:** **Backup the password to Microsoft Entra ID only**, για συσκευές Microsoft Entra joined.
   - **Password Age Days:** π.χ. 30.
   - **Password Complexity** και **Password Length:** τουλάχιστον τις προεπιλογές, ή αυστηρότερα σύμφωνα με την πολιτική σου.
   - **Post Authentication Actions:** να αλλάζει το password και να αποσυνδέεται ο λογαριασμός μετά τη χρήση του.
5. Στο **Assignments**, ξεκίνα από μια ομάδα συσκευών για δοκιμή (device group, όχι ομάδα χρηστών) και μετά άπλωσέ το σε όλες τις συσκευές. Στο **Review + create**, πάτα **Create**.

[![Η επιλογή Backup Directory στην πολιτική Windows LAPS του Intune](/images/Hardening-12-Days/hardening-10-intune-windows-laps-backup-directory.webp)](/images/Hardening-12-Days/hardening-10-intune-windows-laps-backup-directory.webp)
> 📷 **Εικόνα 1:** Το **Configuration settings** της πολιτικής Windows LAPS με το **Backup Directory**.

## Βήμα 3: Έλεγξε ποιος βλέπει τα passwords

Από προεπιλογή, τα passwords του LAPS τα διαβάζουν οι ρόλοι Cloud Device Administrator και Intune Administrator. Δες ποιοι τους έχουν. Αν κάποιος στο helpdesk χρειάζεται μόνο να διαβάζει τα passwords, φτιάξε του έναν custom role με το δικαίωμα `microsoft.directory/deviceLocalCredentials/password/read`. Οι custom roles θέλουν Microsoft Entra ID P1 ή P2.

## Πώς ελέγχεις ότι δουλεύει

1. Σε μια συσκευή της ομάδας δοκιμής, άνοιξε το **Event Viewer → Applications and Services Logs → Microsoft → Windows → LAPS → Operational**. Μετά τον συγχρονισμό, πρέπει να δεις γεγονός ότι το password αποθηκεύτηκε στο Entra ID.
2. Στο Intune, άνοιξε τη συσκευή από το **Devices → All devices** και πήγαινε στο **Local admin password**. Πρέπει να βλέπεις τον λογαριασμό, την ημερομηνία της τελευταίας αλλαγής και την επόμενη. Πάτα **Show local administrator password** μόνο όταν το χρειάζεσαι. Η ενέργεια καταγράφεται.

[![Η σελίδα Local admin password μιας συσκευής στο Intune](/images/Hardening-12-Days/hardening-10-intune-local-admin-password-device.webp)](/images/Hardening-12-Days/hardening-10-intune-local-admin-password-device.webp)
> 📷 **Εικόνα 2:** Η σελίδα **Local admin password** μιας συσκευής, με κρυμμένο το password.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [13.δ](/kya-1689-2025/#13-δ):** περιορισμός και προστασία των προνομιούχων λογαριασμών.
- **ΚΥΑ 1689/2025 [14.γ](/kya-1689-2025/#14-γ):** αλλαγή των προεπιλεγμένων συνθηματικών κατά την εγκατάσταση.
- **Οδηγία NIS2 [21.2.θ](/nis2/#21-2-θ):** έλεγχος πρόσβασης.
- **ISO/IEC 27001 [A.5.17](/iso-27001/#A-5-17) και [A.8.2](/iso-27001/#A-8-2):** authentication information, privileged access rights.
- **GDPR [32.1.β](/gdpr/#32-1-β):** εμπιστευτικότητα των συστημάτων επεξεργασίας.

Τεκμήρια για τον ελεγκτή: screenshot της ρύθμισης στο Entra ID, export της πολιτικής του Intune, και η λίστα με όσους έχουν δικαίωμα να βλέπουν τα passwords.

**Αύριο, Ημέρα 11:** βρίσκεις τις συσκευές του δικτύου που δεν ξέρεις ότι έχεις.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Deploy Windows LAPS policy with Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/laps/deploy-policy) · [Windows Local Administrator Password Solution in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/devices/howto-manage-local-admin-passwords) · [Get started with Windows LAPS and Microsoft Entra ID](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-scenarios-azure-active-directory).

Τελευταίος έλεγχος στοιχείων: 22 Δεκ 2026.
