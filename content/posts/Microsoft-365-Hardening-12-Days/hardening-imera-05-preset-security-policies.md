---
title: "12 ημέρες hardening, Ημέρα 5: Preset security policies στο Defender for Office 365"
seoTitle: "Hardening Ημέρα 5: Standard και Strict preset policies"
slug: "hardening-imera-05-preset-security-policies"
date: 2026-12-17T08:00:00+02:00
lastmod: 2026-12-17T08:00:00+02:00
draft: true
weight: -26
keywords:
  - preset security policies
  - Standard protection Strict protection
  - Defender for Office 365 Safe Links Safe Attachments
  - impersonation protection
  - Exchange Online Protection
  - configuration analyzer
tags:
  - Microsoft Defender for Office 365
  - Exchange Online Protection
  - Email Security
  - Anti-phishing
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 5 από 12: εφαρμόζεις τα Standard και Strict preset security policies αντί για χειροκίνητες πολιτικές email, ενημερωμένα από τη Microsoft."
seoDescription: "Standard και Strict preset security policies στο Defender for Office 365: ποιους βάζεις πού, impersonation protection και έλεγχος με configuration analyzer."
summary: "Anti-spam, anti-malware, anti-phishing, Safe Links, Safe Attachments: δεκάδες ρυθμίσεις, που οι συστάσεις τους αλλάζουν με τον καιρό. Τα preset security policies τα εφαρμόζουν όλα μαζί και τα ενημερώνει η Microsoft. Σήμερα τα ανοίγεις για όλους."
categories: ["Email & Collaboration"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-05-defender-office-365-preset-security-policies.webp"
  alt: "Η σελίδα Preset security policies στο Microsoft Defender portal"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 5"
  relative: false
verification:
  - feature: "Preset security policies (Standard και Strict)"
    status: "Generally Available"
    license: "Exchange Online Protection σε όλα τα cloud mailboxes· Defender for Office 365 Plan 1 ή ανώτερο για Safe Links, Safe Attachments και impersonation protection"
    source: "https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies"
    verified: 2026-12-11
mitre: ["T1566.001", "T1566.002", "T1684.001", "M1049", "M1021", "M1054"]
---

> 🎄 **Ημέρα 5 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Τα email είναι ακόμα η πιο συνηθισμένη αρχή μιας επίθεσης. Το Microsoft 365 έχει πολλά φίλτρα γι' αυτό: anti-spam, anti-malware, anti-phishing και, με το Defender for Office 365, Safe Links και Safe Attachments. Το καθένα έχει τις δικές του ρυθμίσεις, και οι προτεινόμενες τιμές αλλάζουν με τον καιρό.

Τα **preset security policies** λύνουν αυτό το πρόβλημα. Είναι δύο έτοιμα προφίλ, το **Standard** και το **Strict**, με τις ρυθμίσεις που προτείνει η Microsoft. Όταν μια σύσταση αλλάζει, η Microsoft ενημερώνει μόνη της τους χρήστες που έχεις βάλει σε αυτά. Εσύ ορίζεις μόνο σε ποιους εφαρμόζονται και ποιους προστατεύεις από impersonation.

## Τι χρειάζεσαι

- **Άδεια:** τα φίλτρα του Exchange Online Protection τα έχουν όλα τα cloud mailboxes. Για Safe Links, Safe Attachments και impersonation protection χρειάζεσαι Defender for Office 365 Plan 1 ή ανώτερο (περιλαμβάνεται, για παράδειγμα, στο Microsoft 365 E5). Χωρίς αυτό, ο οδηγός παραλείπει τη σελίδα του Defender for Office 365 και εφαρμόζει μόνο τα φίλτρα του Exchange Online Protection.
- **Ρόλος:** Security Administrator.

## Βήμα 1: Αποφάσισε ποιος πάει στο Strict

Το Strict είναι πιο αυστηρό. Βάζει σε καραντίνα περισσότερα μηνύματα και συχνά χρειάζεται διαχειριστής για να τα απελευθερώσει. Η Microsoft προτείνει:

- **Strict:** διοίκηση, οι βοηθοί τους, και όσοι έχουν δεχτεί στοχευμένες επιθέσεις στο παρελθόν, π.χ. το λογιστήριο. Με την προϋπόθεση ότι κάποιος διαχειριστής θα ελέγχει την καραντίνα τους.
- **Standard:** όλοι οι υπόλοιποι.

Αν ένας χρήστης είναι και στις δύο, ισχύει το Strict.

## Βήμα 2: Ενεργοποίησε το Standard για όλους

1. Άνοιξε το [Microsoft Defender portal](https://security.microsoft.com) και πήγαινε στο **Email & collaboration → Policies & rules → Threat policies → Preset security policies**, στην ενότητα **Templated policies**. Ή άνοιξε απευθείας το https://security.microsoft.com/presetSecurityPolicies.
2. Στο **Standard protection**, γύρισε τον διακόπτη σε **On** και πάτα **Manage protection settings**.
3. Στη σελίδα **Apply Exchange Online Protection**, διάλεξε **All recipients**. Πάτα **Next**.
4. Στη σελίδα **Apply Defender for Office 365 protection**, διάλεξε επίσης **All recipients**. Πάτα **Next**.
5. Στο **Impersonation protection**, πρόσθεσε τα email της διοίκησης και τα domains της εταιρείας και των βασικών συνεργατών σου. Πάτα **Next**.
6. Στο **Add trusted email addresses and domains to not flag as impersonation**, πρόσθεσε μόνο όσους αποστολείς χρειάζεται. Πάτα **Next**.
7. Έλεγξε τις ρυθμίσεις και πάτα **Confirm**.

[![Η σελίδα Preset security policies με το Standard protection ενεργό](/images/Hardening-12-Days/hardening-05-defender-office-365-standard-protection-on.webp)](/images/Hardening-12-Days/hardening-05-defender-office-365-standard-protection-on.webp)
> 📷 **Εικόνα 1:** Η σελίδα **Preset security policies** με το **Standard protection** σε **On**.

## Βήμα 3: Ενεργοποίησε το Strict για τους στόχους υψηλού κινδύνου

Επανάλαβε τα ίδια βήματα στο **Strict protection**, αλλά στα Βήματα 3 και 4 διάλεξε **Specific recipients** και βάλε μια ομάδα, π.χ. `MDO-Strict-Users`, με τους χρήστες του Βήματος 1.

## Πώς ελέγχεις ότι δουλεύει

1. Πήγαινε στο **Email & collaboration → Policies & rules → Threat policies → Configuration analyzer**. Δείχνει πού οι δικές σου custom πολιτικές είναι πιο χαλαρές από το Standard και το Strict.
2. Άνοιξε το **Threat policies → Anti-phishing**. Πρέπει να βλέπεις πολιτικές με όνομα **Standard Preset Security Policy** και **Strict Preset Security Policy**, πάνω από τις custom.

Τα presets εφαρμόζονται πριν από τις custom πολιτικές. Αν έχεις παλιές custom πολιτικές για τους ίδιους χρήστες, δεν ισχύουν πια γι' αυτούς. Κράτα τις μόνο αν καλύπτουν κάτι που τα presets δεν καλύπτουν.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [20.γ](/kya-1689-2025/#20-γ):** φιλτράρισμα και έλεγχος των email για κακόβουλα μηνύματα.
- **ΚΥΑ 1689/2025 [20.ε](/kya-1689-2025/#20-ε):** φιλτράρισμα συνδέσεων προς κακόβουλα domains, μέσω Safe Links.
- **ΚΥΑ 1689/2025 [14.β](/kya-1689-2025/#14-β):** ασφαλής παραμετροποίηση με βάση τις συστάσεις του κατασκευαστή.
- **Οδηγία NIS2 [21.2.ε](/nis2/#21-2-ε):** ασφάλεια στη συντήρηση των συστημάτων.
- **ISO/IEC 27001 [A.8.7](/iso-27001/#A-8-7) και [A.8.23](/iso-27001/#A-8-23):** protection against malware, web filtering.
- **GDPR [32.1.β](/gdpr/#32-1-β):** ακεραιότητα και εμπιστευτικότητα.

Τεκμήρια για τον ελεγκτή: screenshot της σελίδας **Preset security policies**, η λίστα των χρηστών στο Strict με την αιτιολόγηση, και το αποτέλεσμα του **Configuration analyzer**.

**Αύριο, Ημέρα 6:** σταματάς το αυτόματο forwarding προς τα έξω.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Set up steps for the Standard or Strict preset security policies](https://learn.microsoft.com/en-us/defender-office-365/step-by-step-guides/ensuring-you-always-have-the-optimal-security-controls-with-preset-security-policies) · [Recommended email and collaboration threat policy settings](https://learn.microsoft.com/en-us/defender-office-365/recommended-settings-for-eop-and-office365) · [Configuration analyzer](https://learn.microsoft.com/en-us/defender-office-365/configuration-analyzer-for-security-policies).

Τελευταίος έλεγχος στοιχείων: 11 Δεκ 2026.
