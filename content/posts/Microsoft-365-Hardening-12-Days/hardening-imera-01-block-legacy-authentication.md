---
title: "12 ημέρες hardening, Ημέρα 1: Κλείσε την πόρτα στο legacy authentication"
seoTitle: "Hardening Ημέρα 1: Block legacy authentication"
slug: "hardening-imera-01-block-legacy-authentication"
date: 2026-12-13T08:00:00+02:00
lastmod: 2026-12-13T08:00:00+02:00
draft: false
# Πρώτο στα «Πρόσφατα Άρθρα» την ημέρα του (το τεύχος 50 έχει -16· τα μονά νούμερα μένουν για άλλα άρθρα της ίδιας περιόδου)
weight: -18
keywords:
  - block legacy authentication
  - Conditional Access legacy authentication
  - Exchange ActiveSync clients Other clients
  - password spray
  - report-only Conditional Access
  - Microsoft 365 hardening
tags:
  - Conditional Access
  - Microsoft Entra ID
  - Legacy Authentication
  - Identity Security
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 1 από 12: μια πολιτική Conditional Access που μπλοκάρει το legacy authentication. Report-only, έλεγχος στα sign-in logs και ενεργοποίηση, βήμα βήμα."
seoDescription: "Μπλόκαρε το legacy authentication με Conditional Access: report-only, έλεγχος στα sign-in logs, ενεργοποίηση και τεκμήρια για την ΚΥΑ 1689/2025."
summary: "Τα παλιά πρωτόκολλα, όπως POP, IMAP και SMTP AUTH, δεν ξέρουν τι είναι MFA. Όσο είναι ανοιχτά, ένας κλεμμένος κωδικός αρκεί. Στην πρώτη ημέρα της σειράς τα κλείνεις με μία πολιτική Conditional Access, χωρίς να σπάσεις ό,τι δουλεύει."
categories: ["Identity & Access"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-01-conditional-access-block-legacy-authentication.webp"
  alt: "Η πολιτική Conditional Access που μπλοκάρει το legacy authentication στο Microsoft Entra admin center"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 1"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Conditional Access: Block legacy authentication"
    status: "Generally Available"
    license: "Microsoft Entra ID P1"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-legacy-authentication"
    verified: 2026-12-13
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1110.003", "T1078.004", "M1032", "M1054"]
---

> 🎄 **Ημέρα 1 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/). Μία ρύθμιση την ημέρα, από τις 13 ως τις 24 Δεκεμβρίου.

Ένα password spray δεν χρειάζεται τίποτα εξεζητημένο. Ο επιτιθέμενος δοκιμάζει λίγους συνηθισμένους κωδικούς σε πολλούς λογαριασμούς και περιμένει να «κάτσει» ένας. Αν ο λογαριασμός έχει MFA, ο κωδικός μόνος του δεν φτάνει. Αν όμως η σύνδεση γίνεται με ένα παλιό πρωτόκολλο, το MFA δεν ζητείται ποτέ.

Αυτά τα πρωτόκολλα λέγονται **legacy authentication**: POP, IMAP, SMTP AUTH, Exchange ActiveSync με basic authentication και άλλα παλιά clients. Στέλνουν username και password και τίποτα άλλο. Σήμερα τα κλείνεις με μία πολιτική Conditional Access.

## Τι χρειάζεσαι

- **Άδεια:** Microsoft Entra ID P1. Περιλαμβάνεται στα Microsoft 365 Business Premium και Microsoft 365 E3, και το P2 στο Microsoft 365 E5. Αν δεν έχεις P1, τα security defaults μπλοκάρουν ήδη το legacy authentication.
- **Ρόλος:** τουλάχιστον Conditional Access Administrator.
- **Δύο λογαριασμούς έκτακτης ανάγκης (break-glass)** που θα εξαιρέσεις από την πολιτική. Θα τους δοκιμάσεις αναλυτικά την Ημέρα 12.

## Βήμα 1: Δες αν υπάρχει ήδη πολιτική της Microsoft

Η Microsoft δημιουργεί σε πολλούς tenants μια **Microsoft-managed** πολιτική με το όνομα «Block legacy authentication». Άνοιξε το [Microsoft Entra admin center](https://entra.microsoft.com) και πήγαινε στο **Entra ID → Conditional Access → Policies**. Αν τη βλέπεις και είναι σε **Report-only**, μπορείς να τη χρησιμοποιήσεις αντί να φτιάξεις καινούργια. Σε αυτή αλλάζεις μόνο τις εξαιρέσεις και την κατάσταση. Δεν τη μετονομάζεις και δεν τη σβήνεις.

## Βήμα 2: Φτιάξε την πολιτική σε report-only

Αν δεν υπάρχει, τη φτιάχνεις εσύ:

1. Στο **Entra ID → Conditional Access → Policies**, πάτα **New policy**.
2. Δώσε όνομα με σταθερό πρότυπο, π.χ. `CA001-Block-LegacyAuth-AllUsers`.
3. Στο **Users or workload identities → Include**, διάλεξε **All users**.
4. Στο **Exclude → Users and groups**, βάλε τους break-glass λογαριασμούς και όσους λογαριασμούς πρέπει να συνεχίσουν προσωρινά με legacy authentication (π.χ. ένα παλιό πολυμηχάνημα που στέλνει scan με SMTP AUTH).
5. Στο **Target resources → Resources → Include**, διάλεξε **All resources**.
6. Στο **Conditions → Client apps**, βάλε **Configure** σε **Yes** και τσέκαρε **μόνο** τα **Exchange ActiveSync clients** και **Other clients**. Πάτα **Done**.
7. Στο **Grant**, διάλεξε **Block access** και πάτα **Select**.
8. Στο **Enable policy**, διάλεξε **Report-only** και πάτα **Create**.

[![Η πολιτική Block legacy authentication με επιλεγμένα τα Exchange ActiveSync clients και Other clients](/images/Hardening-12-Days/hardening-01-conditional-access-client-apps-exchange-activesync-other-clients.webp)](/images/Hardening-12-Days/hardening-01-conditional-access-client-apps-exchange-activesync-other-clients.webp)
> 📷 **Εικόνα 1:** Η συνθήκη **Client apps** με τσεκαρισμένα μόνο τα **Exchange ActiveSync clients** και **Other clients**.

## Βήμα 3: Βρες ποιος χρησιμοποιεί ακόμα legacy authentication

Άφησε την πολιτική σε report-only τουλάχιστον μερικές ημέρες. Μετά:

1. Πήγαινε στο **Entra ID → Monitoring & health → Sign-in logs**.
2. Πάτα **Columns** και πρόσθεσε τη στήλη **Client app**, αν δεν φαίνεται.
3. Πάτα **Add filters → Client app** και διάλεξε όλα τα legacy authentication πρωτόκολλα. Πάτα **Apply**.
4. Κάνε τον ίδιο έλεγχο και στην καρτέλα **User sign-ins (non-interactive)**. Εκεί κρύβονται συχνά οι συσκευές και οι εφαρμογές.
5. Άνοιξε ένα sign-in, πήγαινε στην καρτέλα **Report-only** και δες αν η πολιτική σου θα το μπλόκαρε (**Report-only: Failure**).

Για κάθε λογαριασμό που βρίσκεις, αποφασίζεις: αλλάζεις τη συσκευή ή την εφαρμογή σε modern authentication, ή την κρατάς ως τεκμηριωμένη εξαίρεση με ημερομηνία λήξης.

## Βήμα 4: Ενεργοποίησε την πολιτική

Όταν τα sign-in logs δεν δείχνουν πια νόμιμη χρήση, άνοιξε την πολιτική και άλλαξε το **Enable policy** από **Report-only** σε **On**. Πάτα **Save**.

## Πώς ελέγχεις ότι δουλεύει

Την επόμενη ημέρα ξαναφτιάξε το φίλτρο του Βήματος 3, και στις δύο καρτέλες. Αν υπάρχουν ακόμα προσπάθειες με legacy client, πρέπει να εμφανίζονται με **Status: Failure** και, στην καρτέλα **Conditional Access**, με την πολιτική σου ως **Failure**. Αν κάποια περνά, δες αν ο χρήστης είναι στις εξαιρέσεις.

Το καλύτερο αποτέλεσμα είναι η κενή λίστα: καμία σύνδεση με legacy client. Κράτα ένα screenshot με το φίλτρο και την κενή λίστα ως τεκμήριο, με την ημερομηνία του ελέγχου.

[![Τα Sign-in logs με φίλτρο στα legacy clients και καμία σύνδεση](/images/Hardening-12-Days/hardening-01-entra-sign-in-logs-legacy-authentication-none-interactive.webp)](/images/Hardening-12-Days/hardening-01-entra-sign-in-logs-legacy-authentication-none-interactive.webp)
> 📷 **Εικόνα 2:** Τα **Sign-in logs** (User sign-ins, interactive) με φίλτρο **Client app** στα legacy clients: καμία σύνδεση τις τελευταίες 7 ημέρες.

[![Τα non-interactive sign-ins με φίλτρο στα legacy clients και καμία σύνδεση](/images/Hardening-12-Days/hardening-01-entra-sign-in-logs-legacy-authentication-none-non-interactive.webp)](/images/Hardening-12-Days/hardening-01-entra-sign-in-logs-legacy-authentication-none-non-interactive.webp)
> 📷 **Εικόνα 3:** Το ίδιο φίλτρο στην καρτέλα **User sign-ins (non-interactive)**, όπου συνήθως κρύβονται συσκευές και εφαρμογές.

> 📖 **Θέλεις όλη την εικόνα;** Πώς δουλεύει το «φανάρι» που αποφασίζει σε κάθε sign-in: **[Microsoft Entra Conditional Access: ο πλήρης οδηγός](/series/microsoft-entra-conditional-access/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [13.στ](/kya-1689-2025/#13-στ) και [13.ζ](/kya-1689-2025/#13-ζ):** ισχυρές μέθοδοι αυθεντικοποίησης και MFA. Όσο το legacy authentication είναι ανοιχτό, το MFA παρακάμπτεται.
- **ΚΥΑ 1689/2025 [19.η](/kya-1689-2025/#19-η):** περιορισμός πρωτοκόλλων και υπηρεσιών στο απολύτως απαραίτητο.
- **Οδηγία NIS2 [21.2.ι](/nis2/#21-2-ι):** πολυπαραγοντική αυθεντικοποίηση.
- **ISO/IEC 27001 [A.8.5](/iso-27001/#A-8-5):** secure authentication.
- **GDPR [32.1.β](/gdpr/#32-1-β):** εμπιστευτικότητα και ακεραιότητα των συστημάτων επεξεργασίας.

Τεκμήρια για τον ελεγκτή: export της πολιτικής (JSON) με την ημερομηνία ενεργοποίησης, η λίστα εξαιρέσεων με αιτιολόγηση και ημερομηνία λήξης, και ένα screenshot των sign-in logs με φίλτρο στα legacy clients, που δείχνει είτε μπλοκαρισμένες συνδέσεις είτε καμία.

**Αύριο, Ημέρα 2:** phishing-resistant MFA για τους διαχειριστές σου.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Microsoft-managed Conditional Access policies](https://learn.microsoft.com/en-us/entra/identity/conditional-access/managed-policies) · [Conditional Access insights and reporting](https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-conditional-access-insights-reporting) · [Set up multifactor authentication for Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/security-and-compliance/set-up-multi-factor-authentication).

Τελευταίος έλεγχος στοιχείων: 13 Δεκ 2026.
