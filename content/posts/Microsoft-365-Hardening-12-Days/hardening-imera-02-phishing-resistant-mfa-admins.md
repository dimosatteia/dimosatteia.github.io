---
title: "12 ημέρες hardening, Ημέρα 2: Phishing-resistant MFA για τους admins"
seoTitle: "Hardening Ημέρα 2: Phishing-resistant MFA για admins"
slug: "hardening-imera-02-phishing-resistant-mfa-admins"
date: 2026-12-14T08:00:00+02:00
lastmod: 2026-12-14T08:00:00+02:00
draft: false
weight: -20
keywords:
  - phishing-resistant MFA administrators
  - authentication strength Phishing-resistant MFA strength
  - Conditional Access directory roles
  - passkey FIDO2
  - Temporary Access Pass
  - AiTM phishing
tags:
  - Conditional Access
  - Microsoft Entra ID
  - Passkeys
  - Privileged Access
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 2 από 12: οι admins συνδέονται μόνο με passkey, Windows Hello for Business ή certificate. Πολιτική Conditional Access βήμα βήμα, χωρίς lockout."
seoDescription: "Phishing-resistant MFA για admins με authentication strength στο Conditional Access: καταχώριση μεθόδων, report-only, ενεργοποίηση και τεκμήρια."
summary: "Ένα AiTM phishing kit περνά το κλασικό MFA, γιατί κλέβει το session και όχι τον κωδικό. Για τους λογαριασμούς που μπορούν να αλλάξουν τα πάντα στον tenant, αυτό δεν αρκεί. Σήμερα ζητάς από τους admins μεθόδους που δεν «ψαρεύονται»."
categories: ["Identity & Access"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-02-conditional-access-phishing-resistant-mfa-strength.webp"
  alt: "Το grant control Require authentication strength με το Phishing-resistant MFA strength στο Conditional Access"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 2"
  relative: false
verification:
  - feature: "Conditional Access: Require phishing-resistant MFA for administrators (authentication strength)"
    status: "Generally Available"
    license: "Microsoft Entra ID P1"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-admin-phish-resistant-mfa"
    verified: 2026-12-14
mitre: ["T1557", "T1539", "T1566.002", "T1078.004", "M1032", "M1026"]
---

> 🎄 **Ημέρα 2 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Χθες έκλεισες το legacy authentication. Σήμερα κοιτάς τους λογαριασμούς που αξίζουν περισσότερο για έναν επιτιθέμενο: αυτούς με ρόλους διαχειριστή.

Ένα push notification ή ένας κωδικός SMS προστατεύουν από τον κλεμμένο κωδικό. Δεν προστατεύουν όμως από ένα **AiTM (adversary-in-the-middle)** phishing kit. Ο admin βλέπει μια σελίδα που μοιάζει με του Microsoft 365, βάζει κωδικό και MFA, και το kit κρατά το session cookie. Οι μέθοδοι **phishing-resistant**, δηλαδή passkey (FIDO2), Windows Hello for Business και certificate-based authentication, δένονται με το πραγματικό domain. Σε ψεύτικη σελίδα απλώς δεν δουλεύουν.

## Τι χρειάζεσαι

- **Άδεια:** Microsoft Entra ID P1 για το Conditional Access.
- **Ρόλος:** τουλάχιστον Conditional Access Administrator.
- **Καταχωρισμένες μεθόδους.** Αυτό είναι το πιο σημαντικό σημείο. Η Microsoft προειδοποιεί ότι, αν ενεργοποιήσεις την πολιτική πριν οι admins καταχωρίσουν phishing-resistant μέθοδο, κινδυνεύεις να κλειδωθείς έξω από τον tenant.

## Βήμα 1: Βεβαιώσου ότι οι admins έχουν phishing-resistant μέθοδο

1. Στο [Microsoft Entra admin center](https://entra.microsoft.com), πήγαινε στο **Entra ID → Authentication methods → Policies** και βεβαιώσου ότι το **Passkey (FIDO2)** είναι ενεργό για τους admins.
2. Κάθε admin καταχωρίζει passkey από το [My Security Info](https://mysignins.microsoft.com/security-info). Αν δεν έχει άλλη ισχυρή μέθοδο, του δίνεις ένα **Temporary Access Pass** για να το κάνει.
3. Έλεγξε στο **Entra ID → Authentication methods → User registration details** ότι κάθε admin έχει καταχωρισμένη μέθοδο τύπου passkey, Windows Hello for Business ή certificate.

[![Η λίστα User registration details με φίλτρο στους admins](/images/Hardening-12-Days/hardening-02-entra-user-registration-details-admins.webp)](/images/Hardening-12-Days/hardening-02-entra-user-registration-details-admins.webp)
> 📷 **Εικόνα 1:** Το **User registration details** με τις καταχωρισμένες μεθόδους των admins.

## Βήμα 2: Φτιάξε την πολιτική σε report-only

1. Πήγαινε στο **Entra ID → Conditional Access → Policies** και πάτα **New policy**.
2. Όνομα, π.χ. `CA002-Require-PhishingResistantMFA-Admins`.
3. Στο **Users or workload identities → Include**, διάλεξε **Directory roles** και τσέκαρε τουλάχιστον τους ρόλους που προτείνει η Microsoft: Global Administrator, Application Administrator, Authentication Administrator, Billing Administrator, Cloud Application Administrator, Conditional Access Administrator, Exchange Administrator, Helpdesk Administrator, Password Administrator, Privileged Authentication Administrator, Privileged Role Administrator, Security Administrator, SharePoint Administrator και User Administrator.
4. Στο **Exclude → Users and groups**, βάλε τους break-glass λογαριασμούς.
5. Στο **Target resources → Resources → Include**, διάλεξε **All resources**.
6. Στο **Grant**, διάλεξε **Grant access**, τσέκαρε **Require authentication strength** και από τη λίστα διάλεξε **Phishing-resistant MFA strength**. Πάτα **Select**.
7. Στο **Enable policy**, διάλεξε **Report-only** και πάτα **Create**.

Το Conditional Access εφαρμόζεται μόνο σε built-in ρόλους. Αν έχεις custom ρόλους ή ρόλους με scope σε administrative unit, βάλε τους χρήστες τους σε μια ομάδα και συμπεριέλαβε την ομάδα.

## Βήμα 3: Έλεγξε και ενεργοποίησε

Για μερικές ημέρες κοίτα στα **Sign-in logs** τα sign-ins των admins, στην καρτέλα **Report-only**. Αν βλέπεις **Report-only: Failure**, ο admin δεν συνδέθηκε με phishing-resistant μέθοδο. Λύσε το μαζί του. Όταν δεν βλέπεις πια failures, άλλαξε το **Enable policy** σε **On**.

## Πώς ελέγχεις ότι δουλεύει

Ζήτα από έναν admin να συνδεθεί σε ιδιωτικό παράθυρο. Η σύνδεση πρέπει να ζητήσει passkey ή Windows Hello. Αν προσπαθήσει με push notification, θα δει μήνυμα ότι χρειάζεται ισχυρότερη μέθοδος.

[![Το sign-in ενός admin με authentication strength satisfied](/images/Hardening-12-Days/hardening-02-entra-sign-in-admin-phishing-resistant-mfa.webp)](/images/Hardening-12-Days/hardening-02-entra-sign-in-admin-phishing-resistant-mfa.webp)
> 📷 **Εικόνα 2:** Ένα sign-in admin όπου η πολιτική καλύφθηκε με phishing-resistant μέθοδο.

> 📖 **Θέλεις όλη την εικόνα;** Authentication strengths, token protection και risk-based πολιτικές: **[Conditional Access Μέρος 4: Advanced Identity Security](/posts/conditional-access-series/conditional-access-meros-4-advanced-identity-security/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [13.δ](/kya-1689-2025/#13-δ):** περιορισμός και προστασία των προνομιούχων λογαριασμών.
- **ΚΥΑ 1689/2025 [13.στ](/kya-1689-2025/#13-στ) και [13.ζ](/kya-1689-2025/#13-ζ):** ισχυρές μέθοδοι αυθεντικοποίησης και MFA ανάλογα με την κρισιμότητα.
- **Οδηγία NIS2 [21.2.ι](/nis2/#21-2-ι):** πολυπαραγοντική αυθεντικοποίηση.
- **ISO/IEC 27001 [A.8.2](/iso-27001/#A-8-2) και [A.8.5](/iso-27001/#A-8-5):** privileged access rights, secure authentication.
- **GDPR [32.1.β](/gdpr/#32-1-β):** εμπιστευτικότητα των συστημάτων επεξεργασίας.

Τεκμήρια για τον ελεγκτή: export της πολιτικής, το **User registration details** με τις μεθόδους των admins, και sign-in logs που δείχνουν ότι η πολιτική εφαρμόζεται.

**Αύριο, Ημέρα 3:** οι χρήστες σταματούν να δίνουν μόνοι τους πρόσβαση σε εφαρμογές.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Require MFA for administrators](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-old-require-mfa-admin) · [Prerequisite work for Zero Trust identity and device access policies](https://learn.microsoft.com/en-us/security/zero-trust/zero-trust-identity-device-access-policies-prerequisite).

Τελευταίος έλεγχος στοιχείων: 14 Δεκ 2026.
