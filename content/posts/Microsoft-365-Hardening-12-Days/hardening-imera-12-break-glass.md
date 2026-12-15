---
title: "12 ημέρες hardening, Ημέρα 12: Δοκίμασε τους break-glass πριν κλείσεις για γιορτές"
seoTitle: "Hardening Ημέρα 12: Λογαριασμοί break-glass"
slug: "hardening-imera-12-break-glass"
date: 2026-12-24T08:00:00+02:00
lastmod: 2026-12-24T08:00:00+02:00
draft: true
homeHighlight: true
weight: -40
keywords:
  - emergency access accounts
  - break-glass λογαριασμοί
  - Microsoft Entra ID Global Administrator
  - passkey FIDO2 emergency access
  - Conditional Access exclusion
  - sign-in alert break glass
tags:
  - Microsoft Entra ID
  - Emergency Access
  - Privileged Access
  - Business Continuity
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 12 από 12: ελέγχεις ότι οι break-glass λογαριασμοί συνδέονται με passkey, εξαιρούνται από το Conditional Access και βγάζουν alert."
seoDescription: "Emergency access λογαριασμοί στο Microsoft Entra ID: δημιουργία, passkey, εξαίρεση από Conditional Access, alert σε κάθε sign-in και έλεγχος ανά 90 ημέρες."
summary: "Τις τελευταίες έντεκα ημέρες έκλεισες πόρτες. Σήμερα βεβαιώνεσαι ότι η δική σου πόρτα ανοίγει, αν όλα τα άλλα αποτύχουν. Οι λογαριασμοί έκτακτης ανάγκης είναι η τελευταία διέξοδος για να μπεις στον tenant, και τα Χριστούγεννα δεν είναι η στιγμή να ανακαλύψεις ότι δεν δουλεύουν."
categories: ["Identity & Access"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-12-entra-emergency-access-account-global-administrator.webp"
  alt: "Ένας λογαριασμός έκτακτης ανάγκης με ρόλο Global Administrator στο Microsoft Entra admin center"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 12"
  relative: false
verification:
  - feature: "Emergency access (break-glass) λογαριασμοί στο Microsoft Entra ID"
    status: "Generally Available"
    license: "Δεν αναφέρεται· η παρακολούθηση με Azure Monitor θέλει τα sign-in logs σε Log Analytics workspace"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access"
    verified: 2026-12-11
mitre: ["T1078.004", "T1098.003", "M1026", "M1032", "M1047"]
---

> 🎄 **Ημέρα 12 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/). Η τελευταία.

Σε έντεκα ημέρες έκλεισες το legacy authentication, ζήτησες phishing-resistant MFA από τους admins, κλείδωσες το Defender. Κάθε μία από αυτές τις αλλαγές έχει μια μικρή πιθανότητα να γυρίσει εναντίον σου: μια πολιτική Conditional Access με λάθος, μια διακοπή στην υπηρεσία MFA, ένας admin που έφυγε από την εταιρεία. Τότε χρειάζεσαι έναν λογαριασμό που μπαίνει, όταν κανένας άλλος δεν μπορεί.

Αυτοί είναι οι **emergency access** ή **break-glass** λογαριασμοί. Τους φτιάχνουν οι περισσότερες εταιρείες. Λίγες τους δοκιμάζουν. Σήμερα, πριν κλείσεις για τις γιορτές, τους δοκιμάζεις.

## Τι πρέπει να ισχύει

Η Microsoft συνοψίζει τις απαιτήσεις έτσι:

1. **Τουλάχιστον δύο** λογαριασμοί, για εφεδρεία.
2. **Cloud-only**, με το domain `.onmicrosoft.com`, χωρίς εξάρτηση από federation ή συγχρονισμό από on-premises.
3. Ρόλος **Global Administrator**, και στο Privileged Identity Management ως **permanent active**, όχι eligible.
4. **Phishing-resistant μέθοδος**, passkey (FIDO2) ή certificate-based authentication, διαφορετική από αυτές των κανονικών admins. Δεν δένεται με το κινητό ή το email ενός ατόμου.
5. **Εξαίρεση από κάθε πολιτική Conditional Access που μπλοκάρει ή περιορίζει το sign-in.** Οι πολιτικές σε report-only δεν χρειάζονται εξαίρεση.
6. **Alert σε κάθε sign-in και κάθε αλλαγή** στους λογαριασμούς.
7. **Δοκιμή τουλάχιστον κάθε 90 ημέρες**, και μετά από αλλαγές στο προσωπικό του IT.

## Βήμα 1: Βρες τους και έλεγξε τον ρόλο

1. Άνοιξε το [Microsoft Entra admin center](https://entra.microsoft.com) και πήγαινε στο **Entra ID → Users**. Βρες τους λογαριασμούς έκτακτης ανάγκης.
2. Σε κάθε λογαριασμό, άνοιξε το **Assigned roles** και επιβεβαίωσε ότι έχει **Global Administrator** ως ενεργή, μόνιμη ανάθεση.
3. Στο **Authentication methods**, επιβεβαίωσε ότι έχει καταχωρισμένο passkey ή certificate, και όχι αριθμό κινητού ή email ενός ατόμου.

Αν δεν υπάρχουν, τους φτιάχνεις τώρα, με τις απαιτήσεις της παραπάνω λίστας. Το όνομα να μην είναι «breakglass»· κάτι ουδέτερο αρκεί.

## Βήμα 2: Έλεγξε τις εξαιρέσεις στο Conditional Access

1. Φτιάξε, αν δεν υπάρχει, μια ομάδα ασφαλείας, π.χ. `EmergencyAccess`, και βάλε μέσα τους δύο λογαριασμούς.
2. Πήγαινε στο **Entra ID → Conditional Access → Policies** και άνοιξε μία μία τις πολιτικές που είναι **On** και μπλοκάρουν ή περιορίζουν το sign-in. Στο **Exclude** κάθε πολιτικής πρέπει να υπάρχει η ομάδα.
3. Μην ξεχάσεις τις πολιτικές των Ημερών 1 και 2.

## Βήμα 3: Βεβαιώσου ότι κάθε χρήση βγάζει alert

Η Microsoft περιγράφει alert με Azure Monitor. Χρειάζεται να στέλνεις τα sign-in logs του Entra σε Log Analytics workspace. Αν έχεις Microsoft Sentinel, φτιάχνεις analytics rule με το ίδιο query:

```kusto
SigninLogs
| where UserId in ("<ObjectId λογαριασμού 1>", "<ObjectId λογαριασμού 2>")
```

Τα Object IDs τα βρίσκεις στη σελίδα κάθε χρήστη στο **Entra ID → Users**. Το alert να πηγαίνει με email και SMS σε περισσότερους από έναν ανθρώπους.

## Βήμα 4: Κάνε τη δοκιμή

1. Ενημέρωσε πρώτα όσους παρακολουθούν τα alerts ότι ακολουθεί δοκιμή.
2. Πάρε το security key από το σημείο όπου φυλάσσεται και συνδέσου, σε ιδιωτικό παράθυρο, στο Microsoft Entra admin center με τον πρώτο λογαριασμό.
3. Κάνε μια ακίνδυνη διοικητική ενέργεια, π.χ. άνοιξε τη λίστα των ρόλων.
4. Επιβεβαίωσε ότι ήρθε το alert.
5. Επανάλαβε με τον δεύτερο λογαριασμό.
6. Κατέγραψε ημερομηνία, ποιος έκανε τη δοκιμή, και το αποτέλεσμα. Επέστρεψε τα keys στη θέση τους.

[![Το sign-in ενός λογαριασμού έκτακτης ανάγκης στα sign-in logs, με passkey](/images/Hardening-12-Days/hardening-12-entra-sign-in-logs-emergency-access-passkey.webp)](/images/Hardening-12-Days/hardening-12-entra-sign-in-logs-emergency-access-passkey.webp)
> 📷 **Εικόνα 1:** Το sign-in της δοκιμής στα **Sign-in logs**, με μέθοδο passkey.

[![Το alert που ήρθε για το sign-in του λογαριασμού έκτακτης ανάγκης](/images/Hardening-12-Days/hardening-12-emergency-access-sign-in-alert.webp)](/images/Hardening-12-Days/hardening-12-emergency-access-sign-in-alert.webp)
> 📷 **Εικόνα 2:** Το alert που ήρθε μετά το sign-in. Κρύψε ονόματα λογαριασμών και διευθύνσεις email.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [13.δ](/kya-1689-2025/#13-δ):** περιορισμός και προστασία των προνομιούχων λογαριασμών.
- **ΚΥΑ 1689/2025 [24.ε](/kya-1689-2025/#24-ε):** έλεγχος των καταγραφών για ύποπτη δραστηριότητα και ειδοποίηση.
- **Οδηγία NIS2 [21.2.γ](/nis2/#21-2-γ):** επιχειρησιακή συνέχεια και διαχείριση κρίσεων.
- **ISO/IEC 27001 [A.5.29](/iso-27001/#A-5-29) και [A.8.2](/iso-27001/#A-8-2):** information security during disruption, privileged access rights.
- **GDPR [32.1.γ](/gdpr/#32-1-γ):** ικανότητα αποκατάστασης της διαθεσιμότητας και της πρόσβασης.

Τεκμήρια για τον ελεγκτή: η τεκμηριωμένη διαδικασία break-glass, το αρχείο των δοκιμών ανά 90 ημέρες, η λίστα όσων έχουν πρόσβαση στα keys, και το alert της τελευταίας δοκιμής.

## Τέλος της σειράς

Δώδεκα ημέρες, δώδεκα ρυθμίσεις. Αν τις έκανες όλες, ο tenant σου είναι πιο δύσκολος στόχος από ό,τι ήταν στις 13 Δεκεμβρίου, και έχεις τα τεκμήρια για να το αποδείξεις. Όλα τα άρθρα της σειράς είναι στη σελίδα [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/). Καλές γιορτές.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Phase 1: Secure the identity control plane](https://learn.microsoft.com/en-us/security/zero-trust/adopt/implement-privileged-access-identity) · [Plan a Conditional Access deployment](https://learn.microsoft.com/en-us/entra/identity/conditional-access/plan-conditional-access).

Τελευταίος έλεγχος στοιχείων: 11 Δεκ 2026.
