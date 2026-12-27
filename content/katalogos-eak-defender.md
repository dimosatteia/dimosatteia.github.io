---
title: "Ο Εθνικός Κατάλογος Αποκλεισμού Κακόβουλων Ιστοτόπων της ΕΑΚ στο Microsoft Defender"
slug: "katalogos-eak-defender"
url: "/katalogos-eak-defender/"
date: 2026-12-20T22:46:00+02:00
lastmod: 2026-12-27T19:41:00+02:00
draft: false
# Αρχική: «🆕 Νέο εργαλείο:» για 7 ημέρες μετά το date (layouts/_default/list.html). Μετά φεύγει μόνο του.
homeNewTool: true
# Αρχική: «Ενημέρωση:» για 7 ημέρες μετά από κάθε αλλαγή του lastmod.
homeUpdate: true
# Δεδομένα: data/eak_katalogos.json και static/downloads/eak/*.csv, από το .github/workflows/eak-katalogos.yml
# (δύο φορές την ημέρα από το cyber.gov.gr). Ο πίνακας: layouts/shortcodes/eak-katalogos.html.
# Το link στο μενού ορίζεται εδώ, ώστε να εμφανίζεται μόνο όταν η σελίδα είναι δημοσιευμένη.
menu:
  main:
    identifier: tool-katalogos-eak-defender
    parent: tools
    name: "🚫 Κατάλογος ΕΑΚ στο Microsoft Defender"
    weight: 9
toolBlurb: "Ο Εθνικός Κατάλογος Αποκλεισμού Κακόβουλων Ιστοτόπων της ΕΑΚ σε CSV έτοιμο για import στο Microsoft Defender, ενημερωμένο δύο φορές την ημέρα."
author: "Dimosthenis Atteia"
description: "Ο Εθνικός Κατάλογος Αποκλεισμού Κακόβουλων Ιστοτόπων της Εθνικής Αρχής Κυβερνοασφάλειας, σε CSV έτοιμο για import στα Indicators του Microsoft Defender. Ενημερώνεται δύο φορές την ημέρα από το cyber.gov.gr."
seoTitle: "Κατάλογος κακόβουλων ιστοτόπων ΕΑΚ σε CSV για Microsoft Defender"
seoDescription: "Ο Εθνικός Κατάλογος Αποκλεισμού Κακόβουλων Ιστοτόπων της ΕΑΚ σε CSV για import στο Microsoft Defender for Endpoint: domains και IP, με λήξη ανά απόφαση."
keywords:
  - Εθνικός Κατάλογος Αποκλεισμού Κακόβουλων Ιστοτόπων
  - ΕΑΚ κακόβουλοι ιστότοποι
  - Microsoft Defender indicators import CSV
  - Defender for Endpoint custom network indicators
  - phishing domains Ελλάδα
  - ΚΥΑ 1689/2025 φιλτράρισμα κακόβουλων domains
showToc: false
ShowReadingTime: false
ShowBreadCrumbs: false
hideMeta: true
verification:
  - feature: "Εθνικός Κατάλογος Αποκλεισμού Κακόβουλων Ιστοτόπων (άρθρο 4Α ν. 5086/2024)"
    status: "Ενημερώνεται με απόφαση του Διοικητή της ΕΑΚ"
    license: "Όροι χρήσης ΕΑΚ: CC BY-ND 4.0"
    source: "https://cyber.gov.gr/ethnikos-katalogos-apokleismoy-kakovoylon-istotopon/"
    verified: 2026-12-27
  - feature: "Όροι χρήσης του cyber.gov.gr: αναδημοσίευση αναλλοίωτη, με αναφορά στην πηγή"
    status: "Ισχύει"
    license: "CC BY-ND 4.0"
    source: "https://cyber.gov.gr/oroi-chrisis/"
    verified: 2026-12-20
  - feature: "Import indicators από CSV: έως 500 ανά import, Action Block, ExpirationTime"
    status: "GA"
    license: "Microsoft Defender for Endpoint ή Microsoft Defender for Business"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/indicator-manage"
    verified: 2026-12-20
  - feature: "Indicators για IP και URLs/domains: Custom network indicators και Network protection"
    status: "GA"
    license: "Microsoft Defender for Endpoint ή Microsoft Defender for Business"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/indicator-ip-domain"
    verified: 2026-12-20
  - feature: "Όριο 15.000 indicators ανά tenant, alerts για Block και Warn"
    status: "GA"
    license: "Microsoft Defender for Endpoint ή Microsoft Defender for Business"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/indicators-overview"
    verified: 2026-12-20
  - feature: "ΚΥΑ 1689/2025 (ΦΕΚ Β΄ 2186/06.05.2025), άρθρο 20.ε: φιλτράρισμα που εμποδίζει τη σύνδεση με γνωστά κακόβουλα domains και ιστοτόπους"
    status: "Ισχύει"
    license: "Άρθρο 20"
    source: "https://cyber.gov.gr/wp-content/uploads/2025/05/20250202186.pdf"
    verified: 2026-12-20
categories: ["Security Operations & XDR"]
tags:
  - Microsoft Defender for Endpoint
  - Threat Intelligence
  - Phishing
  - ΚΥΑ 1689/2025
  - ΕΑΚ
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["T1566.002", "T1204.001", "T1583.001", "M1021"]
---

Η **Εθνική Αρχή Κυβερνοασφάλειας (ΕΑΚ)** τηρεί τον [Εθνικό Κατάλογο Αποκλεισμού Κακόβουλων Ιστοτόπων](https://cyber.gov.gr/ethnikos-katalogos-apokleismoy-kakovoylon-istotopon/). Περιέχει domains και IP που συνδέονται με phishing, κοινωνική μηχανική και απάτες στο internet. Πολλά από αυτά μιμούνται το gov.gr, τον ΕΦΚΑ και τράπεζες. Κάθε εγγραφή μπαίνει με απόφαση του Διοικητή της Αρχής, με βάση το άρθρο 4Α του ν. 5086/2024. Σύμφωνα με τη σελίδα της ΕΑΚ, ο κατάλογος γνωστοποιείται στους παρόχους υπηρεσιών διαδικτύου και ενδιάμεσων υπηρεσιών, στα πιστωτικά ιδρύματα και στα ιδρύματα πληρωμών.

Μια επιχείρηση δεν είναι ανάμεσα σε αυτούς τους αποδέκτες. Μπορεί όμως να προστατέψει τους υπολογιστές της, ακόμα κι όταν οι χρήστες δουλεύουν από το σπίτι ή από άλλο δίκτυο. Εδώ βρίσκεις τον κατάλογο μετατρεπόμενο στη μορφή που δέχεται το **Microsoft Defender**, έτοιμο για import στα **Indicators**. Ενημερώνεται αυτόματα δύο φορές την ημέρα από τη σελίδα της ΕΑΚ.

{{< eak-katalogos >}}

## Με σεβασμό στην πηγή

Ο κατάλογος ανήκει στην ΕΑΚ. Οι [όροι χρήσης](https://cyber.gov.gr/oroi-chrisis/) του cyber.gov.gr επιτρέπουν την αναδημοσίευση, αρκεί το περιεχόμενο να μένει αναλλοίωτο και να αναφέρεται η πηγή (άδεια CC BY-ND 4.0). Γι' αυτό:

- **Δεν προσθέτουμε και δεν διορθώνουμε εγγραφές.** Αλλάζει μόνο η μορφή: από τον πίνακα της ΕΑΚ σε CSV του Defender. Αφαιρούνται κενά και κεφαλαία γράμματα. Εκτός CSV μένουν μόνο όσες η ίδια η ΕΑΚ είχε δείξει ως ανακληθείσες, και τις γράφουμε πιο πάνω.
- **Κάθε γραμμή του CSV γράφει την πηγή:** τον αριθμό της απόφασης του Διοικητή, τις ημερομηνίες ισχύος και το link στη σελίδα της ΕΑΚ.
- **Η σελίδα δεν δείχνει ολόκληρη τη λίστα.** Δείχνει μόνο τι άλλαξε σε κάθε έκδοση, με τα domains σε ουδετεροποιημένη μορφή. Όλη τη λίστα τη βλέπεις στη σελίδα της ΕΑΚ.
- **Η επίσημη και νομικά δεσμευτική έκδοση είναι μόνο αυτή στο cyber.gov.gr.** Αν δεις διαφορά, ισχύει η σελίδα της ΕΑΚ. Ενστάσεις για μια εγγραφή γίνονται μόνο προς την ΕΑΚ, όπως περιγράφει η σελίδα της.

Το thecybersec.gr δεν έχει σχέση με την ΕΑΚ. Η σελίδα αυτή είναι μια δωρεάν βοήθεια για όσους χρησιμοποιούν Microsoft Defender.

## Πώς διαβάζεις τα CSV

**Ποιες εγγραφές μπαίνουν.** Όσες δείχνει η ΕΑΚ στον πίνακά της. Από τις 24 Δεκεμβρίου 2026 ο πίνακας δεν έχει στήλη «Κατάσταση» και δεν δείχνει εγγραφές που έχουν λήξει. Όσες η ΕΑΚ είχε δείξει ως «Ανακληθείσα» πριν από την αλλαγή δεν μπαίνουν στα CSV. Τις βλέπεις πιο πάνω, για να τις σβήσεις αν τις είχες περάσει παλιότερα.

**Δύο αρχεία.** Τα domains και subdomains μπαίνουν από την καρτέλα **URLs/Domains** του Defender, οι διευθύνσεις IP από την καρτέλα **IP addresses**. Κάθε αρχείο έχει έως 500 γραμμές, όσες δέχεται ο Defender σε ένα import. Αν ο κατάλογος μεγαλώσει, εμφανίζονται περισσότερα αρχεία (part1, part2).

**Ενέργεια `Block`.** Ο Defender μπλοκάρει τη σύνδεση. Στο portal η ίδια ενέργεια λέγεται «Block execution».

**Λήξη.** Κάθε απόφαση της ΕΑΚ ισχύει από μια ημερομηνία «Από» έως μια ημερομηνία «Έως», συνήθως τρεις μήνες. Το `ExpirationTime` κάθε indicator είναι η ημερομηνία «Έως» στις 23:59 ώρα Ελλάδας, οπότε ο Defender το σβήνει μόνος του όταν λήξει η απόφαση. **Αν έκανες import πριν από τις 27 Δεκεμβρίου 2026,** κάποια indicators μπήκαν χωρίς ημερομηνία λήξης, γιατί το «Έως» τους είχε ήδη περάσει. Αυτά δεν λήγουν μόνα τους και η ΕΑΚ δεν τα δείχνει πια: στην καρτέλα **URLs/Domains** και στην **IP addresses** βρες όσα έχουν τίτλο **EAK National Malicious Websites Blocking List** και **Never** στο **Expires on**, και σβήσε τα.

**Alerts.** Κάθε γραμμή έχει `GenerateAlert` σε `True`. Με `Block`, ο Defender βγάζει γενικό alert με severity Informational, όποιο Title και Severity κι αν έχει το CSV.

## Τι χρειάζεσαι

- **Συσκευές onboarded στο Microsoft Defender for Endpoint ή στο Microsoft Defender for Business** (το Defender for Business περιλαμβάνεται στο Microsoft 365 Business Premium).
- **Custom network indicators σε On.** Στο Microsoft Defender portal: **Settings → Endpoints → General → Advanced features** (στο portal η σελίδα μπορεί να λέγεται **Optional features**).
- **Microsoft Edge:** τον αποκλεισμό τον κάνει το SmartScreen του browser, που πρέπει να είναι ενεργό.
- **Άλλοι browsers και εφαρμογές:** χρειάζονται **Network protection σε block mode**, Microsoft Defender Antivirus σε active mode, behavior monitoring και cloud-delivered protection. Στο Chrome και στο Firefox κλείνεις το **QUIC** και το **Encrypted Client Hello**, αλλιώς ο Defender δεν βλέπει το domain μιας σύνδεσης HTTPS.
- **Χώρο στα Indicators.** Ο Defender δέχεται έως 15.000 indicators ανά tenant. Η τρέχουσα χρήση φαίνεται στην κορυφή της σελίδας Indicators, ως «Available capacity».

## Βήμα βήμα

### Βήμα 1: Ενεργοποίησε τα Custom network indicators

1. Άνοιξε το [Microsoft Defender portal](https://security.microsoft.com) και πήγαινε στο **Settings → Endpoints → General → Optional features**. Στο Microsoft Learn η σελίδα λέγεται ακόμα **Advanced features**.
2. Βρες το **Custom network indicators** και γύρισε τον διακόπτη σε **On**.
3. Πάτα **Save preferences** στο κάτω μέρος της σελίδας.

[![Ο διακόπτης Custom network indicators σε On στη σελίδα Optional features του Microsoft Defender portal](/images/eak-katalogos/eak-katalogos-01-defender-custom-network-indicators-on.webp)](/images/eak-katalogos/eak-katalogos-01-defender-custom-network-indicators-on.webp)
> 📷 **Εικόνα 1:** Το **Custom network indicators** σε **On**. Χωρίς αυτό, τα indicators για domains και IP δεν μπλοκάρουν τίποτα.

### Βήμα 2: Βάλε το Network protection σε block mode

Ο Microsoft Edge μπλοκάρει μέσω του SmartScreen. Για τον Chrome, τον Firefox και τις άλλες εφαρμογές χρειάζεται το Network protection σε block mode. Από το Intune:

1. Άνοιξε το [Microsoft Intune admin center](https://intune.microsoft.com) και πήγαινε στο **Endpoint security → Antivirus**.
2. Άνοιξε την πολιτική **Microsoft Defender Antivirus** που ήδη έχεις για τα Windows, ή φτιάξε νέα με **Create policy → Windows → Microsoft Defender Antivirus**.
3. Στο **Configuration settings**, στην ενότητα **Defender**, βάλε το **Enable network protection** σε **Enabled (block mode)**.
4. Αποθήκευσε την πολιτική. Αν το ενεργοποιείς πρώτη φορά, δοκίμασέ το πρώτα σε **Enabled (audit mode)** σε μια ομάδα δοκιμής, για να δεις αν μπλοκάρει κάποια εφαρμογή που χρειάζεσαι.

[![Η ρύθμιση Enable network protection σε Enabled (block mode) σε πολιτική Microsoft Defender Antivirus του Intune](/images/eak-katalogos/eak-katalogos-02-intune-network-protection-block-mode.webp)](/images/eak-katalogos/eak-katalogos-02-intune-network-protection-block-mode.webp)
> 📷 **Εικόνα 2:** Το **Enable network protection** σε **Enabled (block mode)** στην πολιτική Antivirus του Intune.

### Βήμα 3: Κάνε import τα domains

1. Κατέβασε το `eak-katalogos-defender-domains.csv` από αυτή τη σελίδα.
2. Στο Microsoft Defender portal πήγαινε στο **Settings → Endpoints → Indicators** (κάτω από τα **Rules**) και διάλεξε την καρτέλα **URLs/Domains**. Δες στην κορυφή το **Available capacity**: πρέπει να χωρούν όλες οι γραμμές του αρχείου.
3. Πάτα **Import**.

[![Η καρτέλα URLs/Domains στα Indicators του Microsoft Defender portal με το Available capacity και το κουμπί Import](/images/eak-katalogos/eak-katalogos-03-defender-indicators-urls-domains-import.webp)](/images/eak-katalogos/eak-katalogos-03-defender-indicators-urls-domains-import.webp)
> 📷 **Εικόνα 3:** Η καρτέλα **URLs/Domains**, με το **Available capacity** στην κορυφή και το κουμπί **Import**.

4. Πάτα **Choose file**, διάλεξε το αρχείο και πάτα **Import**. Όταν τελειώσει, ο Defender δείχνει πόσα indicators πέρασαν. Πάτα **Done**.

[![Το παράθυρο Import indicators με το αρχείο του καταλόγου της ΕΑΚ και το αποτέλεσμα του import](/images/eak-katalogos/eak-katalogos-04-defender-import-indicators-csv-result.webp)](/images/eak-katalogos/eak-katalogos-04-defender-import-indicators-csv-result.webp)
> 📷 **Εικόνα 4:** Το παράθυρο **Import indicators** μετά το import: στο **Report**, το **Total** και το **Imported** πρέπει να είναι ίδια.

### Βήμα 4: Κάνε import τις IP

Διάλεξε την καρτέλα **IP addresses** και κάνε το ίδιο με το `eak-katalogos-defender-ip.csv`.

### Βήμα 5: Έλεγξε τι πέρασε

1. Στην καρτέλα **URLs/Domains**, τα indicators του καταλόγου έχουν τίτλο **EAK National Malicious Websites Blocking List**, ενέργεια **Block execution** και ημερομηνία λήξης. Για να βρεις ένα συγκεκριμένο, γράψε το domain του στην αναζήτηση.
2. Πάτα σε ένα indicator. Στο **Description** βλέπεις τον αριθμό της απόφασης της ΕΑΚ, τις ημερομηνίες ισχύος και την πηγή.

[![Τα indicators του καταλόγου της ΕΑΚ στην καρτέλα URLs/Domains, με ενέργεια Block execution και ημερομηνία λήξης](/images/eak-katalogos/eak-katalogos-05-defender-indicators-block-execution-expiration.webp)](/images/eak-katalogos/eak-katalogos-05-defender-indicators-block-execution-expiration.webp)
> 📷 **Εικόνα 5:** Τα indicators του καταλόγου στη λίστα, με ενέργεια **Block execution** και τίτλο **EAK National Malicious Websites Blocking List**. Όσα έχουν περασμένη ημερομηνία «Έως» δείχνουν **Never** στο **Expires on**.

[![Οι λεπτομέρειες ενός indicator του καταλόγου της ΕΑΚ με την απόφαση του Διοικητή και την πηγή στο Description](/images/eak-katalogos/eak-katalogos-06-defender-indicator-details-eak-decision.webp)](/images/eak-katalogos/eak-katalogos-06-defender-indicator-details-eak-decision.webp)
> 📷 **Εικόνα 6:** Οι λεπτομέρειες ενός indicator: στο **Description** η απόφαση της ΕΑΚ, οι ημερομηνίες ισχύος και η πηγή.

Ο αποκλεισμός ισχύει στις συσκευές συνήθως μέσα σε δύο ώρες, και το πολύ σε 48 ώρες.

**Κάθε φορά που αλλάζει ο κατάλογος** (το βλέπεις στο «Τι άλλαξε»), κατέβασε τα νέα CSV και κάνε ξανά import. Αν μια εγγραφή ανακλήθηκε, σβήσε τη από τα Indicators: το import προσθέτει indicators, δεν σβήνει όσα δεν υπάρχουν πια στο αρχείο.

## Πώς το χρησιμοποιείς στη συμμόρφωση

| Πλαίσιο | Απαίτηση | Πώς βοηθά ο κατάλογος |
|---|---|---|
| [ΚΥΑ 1689/2025](/kya-1689-2025/#20-ε) | 20.ε: φιλτράρισμα που εμποδίζει τη σύνδεση με γνωστά κακόβουλα domains και ιστοτόπους | Ο κατάλογος της ΕΑΚ είναι επίσημη πηγή γνωστών κακόβουλων domains. Με τα indicators του Defender ο αποκλεισμός ισχύει και εκτός εταιρικού δικτύου. |
| [Οδηγία NIS2](/nis2/#21-2-ζ) | Άρθρο 21.2.ζ: βασικές πρακτικές κυβερνοϋγιεινής | Δείχνει ότι αξιοποιείς τις πληροφορίες της εθνικής αρχής για να προστατέψεις τους χρήστες από phishing. |
| [ISO/IEC 27001:2022](/iso-27001/#A-8-23) | A.8.23: web filtering | Ο αποκλεισμός γνωστών κακόβουλων ιστοτόπων είναι το βασικό μέτρο του control. Ο κατάλογος είναι και είσοδος για το A.5.7 (threat intelligence). |
| [GDPR](/gdpr/#32-1-β) | Άρθρο 32.1.β: εμπιστευτικότητα, ακεραιότητα και διαθεσιμότητα των συστημάτων | Οι σελίδες phishing κλέβουν κωδικούς που δίνουν πρόσβαση σε δεδομένα προσωπικού χαρακτήρα. Ο αποκλεισμός τους μειώνει αυτόν τον κίνδυνο. |

Για τον έλεγχο: κράτα την ημερομηνία κάθε import και το CSV που πέρασες. Δείχνουν ότι ακολουθείς τον κατάλογο της ΕΑΚ σε τακτική βάση.

## Οι τεχνικές στο MITRE ATT&CK®

Πάτησε μια τεχνική, π.χ. {{< attack "T1566.002" >}}, και θα δεις στο [MITRE ATT&CK® με Microsoft](/mitre/) ποια Microsoft controls την ανιχνεύουν ή την μπλοκάρουν.
