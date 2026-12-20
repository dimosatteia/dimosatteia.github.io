---
title: "Ημερολόγιο προθεσμιών Microsoft 365 Security: κάθε deadline μέσα στο Outlook σου"
date: 2026-12-12T15:00:00+02:00
lastmod: 2026-12-12T15:00:00+02:00
# Αρχική: «🆕 Νέο εργαλείο:» για 7 ημέρες μετά το date (layouts/_default/list.html). Μετά φεύγει μόνο του.
homeNewTool: true
draft: false
url: "/prothesmies/"
slug: "prothesmies"
# Ίδιο layout με «Εκδόσεις» και «Εργαλεία». <!--subscribe--> = πλαίσιο συνδρομής, <!--tracker--> = θέση των tiles.
# Δεδομένα: data/prothesmies.yaml. Το ημερολόγιο: /prothesmies.ics (layouts/home.prothesmies.ics).
layout: "prothesmies"
soonDays: 30
# Το link στο μενού ορίζεται εδώ, ώστε να εμφανίζεται μόνο όταν η σελίδα είναι δημοσιευμένη.
menu:
  main:
    identifier: tool-prothesmies
    parent: tools
    name: "📅 Ημερολόγιο προθεσμιών Microsoft 365"
    weight: 2
toolBlurb: "Retirements, αλλαγές προεπιλογών και τέλος υποστήριξης στο Microsoft 365 Security, σε ένα ημερολόγιο που κάνεις subscribe μία φορά στο Outlook."
author: "Dimosthenis Atteia"
description: "Όλες οι προθεσμίες του Microsoft 365 Security σε ένα ημερολόγιο .ics: retirements, αλλαγές προεπιλογών και τέλος υποστήριξης. Κάνεις subscribe μία φορά στο Outlook και κάθε νέα προθεσμία εμφανίζεται μόνη της, με link στο άρθρο που την εξηγεί."
seoTitle: "Ημερολόγιο προθεσμιών Microsoft 365 Security για Outlook"
seoDescription: "Retirements, αλλαγές προεπιλογών και τέλος υποστήριξης στο Microsoft 365 Security, σε ημερολόγιο .ics για Outlook και Google Calendar. Δωρεάν, χωρίς εγγραφή."
keywords:
  - Microsoft 365 retirement dates
  - Microsoft 365 deadlines calendar
  - Message Center προθεσμίες
  - Microsoft Defender retirement
  - Microsoft Sentinel Azure portal retirement
  - Defender for Cloud Apps file policies retirement
  - Search-UnifiedAuditLog retirement
  - Outlook subscribe to calendar ics
  - διαχείριση αλλαγών
  - ΚΥΑ 1689/2025
showToc: false
ShowReadingTime: false
ShowBreadCrumbs: false
hideMeta: true
verification:
  - feature: "Defender for Cloud Apps: απόσυρση των file policies (6 Ιανουαρίου 2027)"
    status: "Retirement"
    license: "Microsoft Defender for Cloud Apps · για το Purview DLP: Microsoft 365 E5, E5 Compliance ή αντίστοιχη άδεια"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview"
    verified: 2026-12-12
  - feature: "Microsoft Sentinel: τέλος υποστήριξης στο Azure portal (31 Μαρτίου 2027)"
    status: "Retirement"
    license: "Microsoft Sentinel"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal"
    verified: 2026-12-12
  - feature: "Purview Audit: απόσυρση του Search-UnifiedAuditLog (15 Οκτωβρίου 2027), MC1505599"
    status: "Retirement"
    license: "Δεν αναφέρεται στην πηγή"
    source: "https://mc.merill.net/message/MC1505599"
    verified: 2026-12-12
  - feature: "ΚΥΑ 1689/2025 (ΦΕΚ Β΄ 2186/06.05.2025), άρθρο 16: Διαχείριση αλλαγών"
    status: "Ισχύει"
    license: "Άρθρο 16"
    source: "https://cyber.gov.gr/wp-content/uploads/2025/05/20250202186.pdf"
    verified: 2026-12-12
categories: ["GRC & Compliance"]
tags:
  - Change Management
  - Microsoft Defender XDR
  - Microsoft Defender for Cloud Apps
  - Microsoft Sentinel
  - Microsoft Purview
  - Microsoft Entra
  - ISO 27001
  - NIS2
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["M1051"]
---

Η Microsoft ανακοινώνει κάθε εβδομάδα retirements, αλλαγές προεπιλογών και τέλος υποστήριξης. Τις διαβάζεις στο Message Center, τις σημειώνεις κάπου, και μία από αυτές σου ξεφεύγει. Εδώ τις βρίσκεις όλες σε ένα ημερολόγιο. Κάνεις subscribe μία φορά στο Outlook, και από εκεί και πέρα κάθε προθεσμία που γράφω στο [εβδομαδιαίο τεύχος](/series/microsoft-365-security-weekly/) εμφανίζεται μόνη της στο ημερολόγιό σου, με link στο άρθρο που λέει τι να κάνεις.

<!--subscribe-->

Το ημερολόγιο είναι ένα δημόσιο αρχείο. Δεν χρειάζεται εγγραφή, δεν δίνεις email και δεν υπάρχει λίστα συνδρομητών. Η εφαρμογή ημερολογίου σου κατεβάζει το αρχείο ανά μερικές ώρες, όπως ο browser κατεβάζει μια σελίδα. Τι σημαίνει αυτό για τα δεδομένα σου το γράφω στην [Πολιτική απορρήτου](/privacy/#prothesmies).

<!--tracker-->

## Πώς κάνεις subscribe

Χρειάζεσαι το URL `https://thecybersec.gr/prothesmies.ics`. Το αντιγράφεις με το κουμπί «Αντιγραφή URL» πιο πάνω.

**New Outlook για Windows και Outlook στο web (outlook.office.com)**

1. Άνοιξε το **Calendar** από την αριστερή μπάρα του Outlook.
2. Στη λίστα με τα ημερολόγια, αριστερά, πάτα **Add calendar**.
3. Στο παράθυρο που ανοίγει διάλεξε **Subscribe from web**.
4. Επικόλλησε το URL. Χρησιμοποίησε αυτό που ξεκινά με `https://`.
5. Γράψε όνομα, για παράδειγμα «Προθεσμίες M365 Security», διάλεξε χρώμα και πάτα **Import**. Παρά το όνομα του κουμπιού, αυτό είναι συνδρομή: το ημερολόγιο ενημερώνεται μόνο του.

Το ημερολόγιο εμφανίζεται στα **Other calendars**. Αν το Outlook στο web και το new Outlook χρησιμοποιούν τον ίδιο λογαριασμό, το κάνεις μία φορά και το βλέπεις και στα δύο.

**Classic Outlook για Windows**

1. Πήγαινε στο **Calendar** (κάτω αριστερά).
2. Στην καρτέλα **Home** πάτα **Add Calendar** και μετά **From Internet...**. Σε παλιότερες εκδόσεις το βρίσκεις ως **Open Calendar** → **From Internet...**.
3. Επικόλλησε το URL και πάτα **OK**.
4. Στην ερώτηση αν θέλεις να προσθέσεις το Internet Calendar και να λαμβάνεις ενημερώσεις, πάτα **Yes**.

**Google Calendar**

Πάτα το κουμπί «Google Calendar» πιο πάνω. Αλλιώς, στο calendar.google.com πάτα το **+** δίπλα στο **Other calendars**, διάλεξε **From URL**, επικόλλησε το URL και πάτα **Add calendar**.

**iPhone, iPad και Mac**

Από τη συσκευή πάτα το κουμπί «Προσθήκη στο ημερολόγιο». Ανοίγει η εφαρμογή Calendar και ρωτά αν θέλεις συνδρομή: πάτα **Subscribe**.

## Γνωστά προβλήματα

**Οι προθεσμίες μπήκαν, αλλά δεν ενημερώνονται.** Μάλλον έκανες import αντί για subscribe: κατέβασες το αρχείο .ics και το άνοιξες με διπλό κλικ, ή το ανέβασες από το «Upload from file». Έτσι τα γεγονότα μπαίνουν μία φορά και μένουν ως έχουν. Σβήσε αυτά τα γεγονότα και κάνε subscribe με το URL, όπως παραπάνω.

**Μια νέα προθεσμία δεν εμφανίζεται ακόμα.** Οι εφαρμογές ελέγχουν το ημερολόγιο ανά μερικές ώρες, όχι αμέσως. Το Google Calendar μπορεί να αργήσει έως και μία ημέρα. Η σελίδα αυτή δείχνει πάντα την τρέχουσα εικόνα.

**Δεν υπάρχει το «Subscribe from web» ή το «From Internet...».** Ο οργανισμός σου μπορεί να έχει απενεργοποιήσει τα internet calendars με πολιτική. Ρώτα τον διαχειριστή του Microsoft 365, ή κάνε subscribe από το κινητό σου ή από ένα προσωπικό ημερολόγιο.

**Δεν έρχεται υπενθύμιση.** Τα ημερολόγια συνδρομής είναι μόνο για ανάγνωση, και οι περισσότερες εφαρμογές δεν βγάζουν υπενθυμίσεις για αυτά. Τα γεγονότα είναι ολοήμερα και εμφανίζονται ως «Free», ώστε να μη σε δείχνουν απασχολημένο. Αν θέλεις υπενθύμιση για μια προθεσμία, φτιάξε τη στο δικό σου ημερολόγιο.

**Μια ημερομηνία άλλαξε.** Όταν η Microsoft μεταθέτει μια προθεσμία, τη διορθώνω εδώ και το γεγονός μετακινείται μόνο του στο ημερολόγιό σου, χωρίς διπλή εγγραφή.

## Πώς διαβάζεις τη σελίδα

**Μόνο ακριβείς ημερομηνίες.** Στο ημερολόγιο μπαίνουν οι προθεσμίες που η Microsoft δίνει με ακριβή ημέρα. Όσες έχουν μόνο μήνα, όπως «αρχές Δεκεμβρίου», μένουν στο εβδομαδιαίο τεύχος, γιατί ένα γεγονός σε τυχαία ημέρα θα ήταν παραπλανητικό.

**Τύπος.** 🗑️ Απόσυρση: κάτι σταματά να λειτουργεί. 🔀 Αλλαγή προεπιλογής: κάτι αλλάζει μόνο του, αν δεν το έχεις ρυθμίσει. ⛔ Τέλος υποστήριξης: δεν έρχονται πια ενημερώσεις ή υποστήριξη. ✍️ Προθεσμία ενέργειας: η Microsoft ζητά να κάνεις κάτι έως εκείνη την ημέρα. 💶 Αλλαγή χρέωσης.

**⏳ Σύντομα.** Η προθεσμία είναι στις επόμενες 30 ημέρες.

**Οι ημερομηνίες διαφέρουν ανά tenant.** Πολλές ανακοινώσεις του Message Center έχουν διάθεση που κρατά εβδομάδες. Η ημερομηνία που δίνω είναι αυτή της ανακοίνωσης ή του Microsoft Learn. Για το δικό σου tenant, δες το Message Center στο Microsoft 365 admin center.

## Πώς το χρησιμοποιείς στη συμμόρφωση

Μια προθεσμία που χάθηκε είναι αλλαγή που έγινε στο περιβάλλον σου χωρίς να περάσει από τη διαδικασία διαχείρισης αλλαγών. Το ημερολόγιο σε βοηθά να τη δεις έγκαιρα και να τεκμηριώσεις ότι την παρακολουθείς.

| Πλαίσιο | Απαίτηση | Πώς βοηθά το ημερολόγιο |
|---|---|---|
| [ΚΥΑ 1689/2025](/kya-1689-2025/#16-α) | 16.α: διαχείριση αλλαγών | Κάθε retirement και κάθε αλλαγή προεπιλογής μπαίνει στο πλάνο αλλαγών πριν συμβεί. |
| [Οδηγία NIS2](/nis2/#21-2-ε) | Άρθρο 21.2.ε: ασφάλεια στην απόκτηση, ανάπτυξη και συντήρηση συστημάτων | Τεκμηριώνει ότι παρακολουθείς τον κύκλο ζωής των υπηρεσιών ασφάλειας που χρησιμοποιείς. |
| [ISO/IEC 27001:2022](/iso-27001/#A-8-32) | A.8.32: διαχείριση αλλαγών | Πηγή για τις αλλαγές που επιβάλλει ο πάροχος cloud, με ημερομηνία και link στην ανακοίνωση. |
| [GDPR](/gdpr/#32-1-β) | Άρθρο 32.1.β: ακεραιότητα και διαθεσιμότητα των συστημάτων σε συνεχή βάση | Μια απόσυρση που δεν πρόλαβες, όπως ενός audit cmdlet ή μιας πολιτικής DLP, αφήνει κενό στην προστασία των δεδομένων. |

Για τον έλεγχο: κράτα στο μητρώο αλλαγών, για κάθε προθεσμία που σε αφορά, ποιος την ανέλαβε και πότε έκλεισε. Τα αντίστοιχα controls θα τα βρεις και στα checklists [ΚΥΑ 1689/2025](/downloads/nis2-kya-1689-2025-microsoft-365-checklist.xlsx), [NIS2](/downloads/nis2-directive-2022-2555-microsoft-365-checklist.xlsx), [ISO 27001](/downloads/iso-27001-2022-annex-a-microsoft-365-checklist.xlsx) και [GDPR](/downloads/gdpr-2016-679-microsoft-365-checklist.xlsx).

Στο MITRE ATT&CK® αυτό είναι το μέτρο {{< attack "M1051" >}}.

## Επίσημες πηγές {#last-verified}

{{< verification >}}

Κάθε προθεσμία έχει δίπλα της το link «Πηγή» προς την ανακοίνωση ή τη σελίδα του Microsoft Learn από όπου προέρχεται. Το ημερολόγιο δεν αποτελεί συμβουλή ασφάλειας. Το thecybersec.gr είναι προσωπικό blog και δεν εκπροσωπεί τη Microsoft ή την Εθνική Αρχή Κυβερνοασφάλειας.

{{< tool-link page="/ekdoseis" lead="Επόμενο βήμα:" label="δες ποιες εκδόσεις connectors και agents πρέπει να ενημερώσεις" tail="στις «Εκδόσεις»." >}}
