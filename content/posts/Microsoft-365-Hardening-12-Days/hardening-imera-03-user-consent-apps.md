---
title: "12 ημέρες hardening, Ημέρα 3: Οι χρήστες δεν δίνουν πια μόνοι τους πρόσβαση σε apps"
seoTitle: "Hardening Ημέρα 3: User consent και admin consent workflow"
slug: "hardening-imera-03-user-consent-apps"
date: 2026-12-15T08:00:00+02:00
lastmod: 2026-12-15T08:00:00+02:00
draft: false
homeHighlight: true
weight: -22
keywords:
  - user consent settings Microsoft Entra
  - consent phishing
  - verified publishers selected permissions
  - admin consent workflow
  - permission classifications
  - OAuth app
tags:
  - Microsoft Entra ID
  - Enterprise Applications
  - OAuth
  - Consent Phishing
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 3 από 12: κλείνεις ή περιορίζεις το user consent στις εφαρμογές και ανοίγεις το admin consent workflow, ώστε να αποφασίζεις εσύ. Βήμα βήμα."
seoDescription: "Προστασία από consent phishing στο Microsoft Entra: Do not allow user consent ή verified publishers, και admin consent workflow βήμα βήμα."
summary: "Στο consent phishing ο επιτιθέμενος δεν κλέβει κωδικό. Ζητά από τον χρήστη να εγκρίνει μια εφαρμογή, και η εφαρμογή διαβάζει το mailbox. Το MFA δεν βοηθά, γιατί ο χρήστης συνδέεται κανονικά. Σήμερα αποφασίζεις εσύ ποιες εφαρμογές παίρνουν πρόσβαση."
categories: ["Identity & Access"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-03-entra-admin-consent-settings-reviewers.webp"
  alt: "Η σελίδα Admin consent settings με τους reviewers στο Microsoft Entra admin center"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 3"
  relative: false
verification:
  - feature: "User consent settings: Allow user consent for apps from verified publishers, for selected permissions"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent"
    verified: 2026-12-15
  - feature: "Admin consent workflow"
    status: "Generally Available"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-admin-consent-workflow"
    verified: 2026-12-15
mitre: ["T1528", "T1550.001", "T1566.002", "M1054"]
---

> 🎄 **Ημέρα 3 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Ο χρήστης λαμβάνει ένα email: «Ο συνάδελφος μοιράστηκε ένα έγγραφο μαζί σου». Πατά το link, συνδέεται κανονικά στο Microsoft 365, με MFA, και βλέπει ένα παράθυρο που λέει ότι μια εφαρμογή θέλει να διαβάζει τα email του. Πατά **Accept**. Από εκείνη τη στιγμή η εφαρμογή του επιτιθέμενου έχει δική της πρόσβαση στο mailbox, που μένει μέχρι να αφαιρέσεις το consent.

Αυτό είναι το **consent phishing**. Από προεπιλογή, κάθε χρήστης μπορεί να δώσει σε οποιαδήποτε εφαρμογή permissions που δεν απαιτούν έγκριση διαχειριστή, όπως η πρόσβαση στο δικό του mailbox. Η Microsoft προτείνει να επιτρέπεις user consent μόνο για εφαρμογές από **verified publishers** και μόνο για permissions που εσύ ορίζεις ως χαμηλού κινδύνου.

## Τι χρειάζεσαι

- **Ρόλος:** Privileged Role Administrator. Για την αλλαγή από το Microsoft Entra admin center, η Microsoft αναφέρει ότι χρειάζεται Global Administrator.
- **Μια λίστα με τις εφαρμογές που χρησιμοποιεί σήμερα η εταιρεία**, για να μην κόψεις κάτι που χρειάζεται.

## Βήμα 1: Δες τι έχει ήδη εγκριθεί

Η αλλαγή επηρεάζει μόνο μελλοντικά consents. Όσα έχουν ήδη δοθεί παραμένουν. Πριν ξεκινήσεις:

1. Στο [Microsoft Entra admin center](https://entra.microsoft.com), πήγαινε στο **Entra ID → Enterprise apps → All applications**.
2. Άνοιξε τις εφαρμογές που δεν αναγνωρίζεις και δες στο **Security → Permissions** τι πρόσβαση έχουν και ποιος τη έδωσε.
3. Ό,τι δεν δικαιολογείται, το αφαιρείς ή απενεργοποιείς την εφαρμογή.

## Βήμα 2: Διάλεξε πόσο αυστηρός θα είσαι

Στο **User consent settings** έχεις δύο ασφαλείς επιλογές:

- **Do not allow user consent:** κανένας χρήστης δεν δίνει πρόσβαση σε καμία εφαρμογή. Κάθε εφαρμογή περνά από διαχειριστή. Είναι η αυστηρότερη επιλογή και ταιριάζει σε εταιρεία που θέλει να ελέγχει κάθε εφαρμογή, με το κόστος ότι θα δέχεσαι περισσότερα αιτήματα.
- **Allow user consent for apps from verified publishers, for selected permissions (Recommended):** οι χρήστες εγκρίνουν μόνο εφαρμογές από verified publishers ή εφαρμογές καταχωρισμένες στον tenant σου, και μόνο για permissions που εσύ ορίζεις ως χαμηλού κινδύνου. Είναι η επιλογή που προτείνει η Microsoft για τους περισσότερους οργανισμούς.

Αυτό που δεν πρέπει να μείνει είναι το **Allow user consent for apps**, όπου κάθε χρήστης δίνει πρόσβαση σε οποιαδήποτε εφαρμογή.

## Βήμα 3: Όρισε ποια permissions είναι «χαμηλού κινδύνου»

Αυτό το βήμα χρειάζεται μόνο αν διάλεξες τη δεύτερη επιλογή. Με το **Do not allow user consent** το παραλείπεις.

1. Πήγαινε στο **Entra ID → Enterprise apps → Consent and permissions → Permission classifications**.
2. Πρόσθεσε ως **Low** μόνο βασικά permissions του Microsoft Graph, όπως `openid`, `profile`, `email`, `offline_access` και `User.Read`.
3. Πάτα **Save**.

## Βήμα 4: Άλλαξε τη ρύθμιση

1. Πήγαινε στο **Entra ID → Enterprise apps → Consent and permissions → User consent settings**.
2. Στο **User consent for applications**, διάλεξε την επιλογή του Βήματος 2: **Do not allow user consent** ή **Allow user consent for apps from verified publishers, for selected permissions (Recommended)**.
3. Πάτα **Save**.

[![Η σελίδα User consent settings με επιλεγμένο το Do not allow user consent](/images/Hardening-12-Days/hardening-03-entra-user-consent-settings-do-not-allow.webp)](/images/Hardening-12-Days/hardening-03-entra-user-consent-settings-do-not-allow.webp)
> 📷 **Εικόνα 1:** Το **User consent settings** με την αυστηρότερη επιλογή, **Do not allow user consent**: κάθε εφαρμογή χρειάζεται έγκριση διαχειριστή.

## Βήμα 5: Άνοιξε το admin consent workflow

Με το **Do not allow user consent** αυτό το βήμα είναι απαραίτητο. Χωρίς αυτό, ο χρήστης που χρειάζεται μια εφαρμογή απλώς κολλάει. Με αυτό, στέλνει αίτημα σε εσένα από το ίδιο το παράθυρο του consent.

1. Πήγαινε στο **Entra ID → Enterprise apps → Consent and permissions → Admin consent settings**.
2. Βάλε **Users can request admin consent to apps they are unable to consent to** σε **Yes**.
3. Στο **Who can review admin consent requests**, όρισε τους reviewers, π.χ. τον IT manager και τον CISO.
4. Ενεργοποίησε τις ειδοποιήσεις με email και όρισε σε πόσες ημέρες λήγει ένα αίτημα. Πάτα **Save**.

## Πώς ελέγχεις ότι δουλεύει

Με έναν λογαριασμό δοκιμής, προσπάθησε να συνδεθείς σε μια εφαρμογή τρίτου που ζητά πρόσβαση στο mailbox. Αντί για **Accept**, πρέπει να δεις μήνυμα ότι χρειάζεται έγκριση διαχειριστή και κουμπί για να στείλεις αίτημα. Το αίτημα εμφανίζεται στο **Entra ID → Enterprise apps → Activity → Admin consent requests**, στην καρτέλα **My Pending**, όπου το εγκρίνεις ή το απορρίπτεις. Η καρτέλα **All (Preview)** δείχνει μόνο το ιστορικό.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [13.γ](/kya-1689-2025/#13-γ):** χορήγηση δικαιωμάτων με least privilege, και στις εφαρμογές.
- **ΚΥΑ 1689/2025 [14.β](/kya-1689-2025/#14-β):** ασφαλής παραμετροποίηση με βάση τις συστάσεις του κατασκευαστή.
- **Οδηγία NIS2 [21.2.δ](/nis2/#21-2-δ) και [21.2.θ](/nis2/#21-2-θ):** ασφάλεια εφοδιαστικής αλυσίδας και έλεγχος πρόσβασης.
- **ISO/IEC 27001 [A.5.15](/iso-27001/#A-5-15) και [A.5.18](/iso-27001/#A-5-18):** access control, access rights.
- **GDPR [32.1.β](/gdpr/#32-1-β):** εμπιστευτικότητα των προσωπικών δεδομένων στα mailboxes.

Τεκμήρια για τον ελεγκτή: screenshot των **User consent settings** και **Admin consent settings**, η λίστα των permission classifications, και το ιστορικό των αιτημάτων admin consent με την απόφαση για το καθένα.

**Αύριο, Ημέρα 4:** βεβαιώνεσαι ότι το audit log καταγράφει πραγματικά.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Overview of user and admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/user-admin-consent-overview) · [Protect against consent phishing](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/protect-against-consent-phishing) · [Configure permission classifications](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-permission-classifications) · [Review admin consent requests](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/review-admin-consent-requests).

Τελευταίος έλεγχος στοιχείων: 15 Δεκ 2026.
