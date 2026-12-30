---
title: "Το Εγχειρίδιο της ΕΑΚ για ΜμΕ στην πράξη με Microsoft 365 Business Premium"
date: 2026-12-30T23:26:00+02:00
lastmod: 2026-12-30T23:26:00+02:00
draft: false
layout: "egxeiridio-mme"
url: "/egxeiridio-eak-mme/"
slug: "egxeiridio-eak-mme"
# Αρχική: πρώτο στα «Πρόσφατα Άρθρα» (homeFeed + weight) και στη γραμμή «🆕 Νέο άρθρο:» για 7 ημέρες (homeHighlight)
homeFeed: true
homeHighlight: true
weight: -39
# Το link στο μενού ορίζεται εδώ, ώστε να εμφανίζεται μόνο όταν η σελίδα είναι δημοσιευμένη.
menu:
  main:
    identifier: egxeiridio-mme
    parent: compliance
    name: "📘 Εγχειρίδιο ΕΑΚ για ΜμΕ με Business Premium"
    weight: 5
# Τα 17 κεφάλαια βρίσκονται στο data/egxeiridio_mme.yaml. Εδώ γράφεται μόνο η εισαγωγή και το κλείσιμο.
description: "Τα 17 κεφάλαια της ΕΑΚ: τι σου ζητά, πού το ρυθμίζεις και πού δεν φτάνει το Business Premium."
seoTitle: "Εγχειρίδιο ΕΑΚ για ΜμΕ με Microsoft 365 Business Premium"
seoDescription: "Οι οδηγίες της ΕΑΚ για μικρομεσαίες επιχειρήσεις με βήματα στο Microsoft 365 Business Premium: τι καλύπτεται, τι όχι και ποιο τεκμήριο κρατάς."
keywords:
  - Εγχειρίδιο κυβερνοασφάλειας για ΜμΕ
  - ΕΑΚ μικρομεσαίες επιχειρήσεις
  - Microsoft 365 Business Premium κυβερνοασφάλεια
  - Defender for Business οδηγός
  - κυβερνοασφάλεια μικρή επιχείρηση
author: "Dimosthenis Atteia"
categories: ["GRC & Compliance"]
tags:
  - Microsoft 365 Security
  - GRC
  - Compliance Evidence
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["M1032", "M1026", "M1018", "M1049", "M1040", "M1051", "M1041", "M1034", "M1054", "M1057", "M1053", "M1047", "M1017", "M1021"]
---

Το [Εγχειρίδιο κυβερνοασφάλειας για ΜμΕ](https://cyber.gov.gr/wp-content/uploads/2026/11/%CE%95%CE%B3%CF%87%CE%B5%CE%B9%CF%81%CE%AF%CE%B4%CE%B9%CE%BF-%CE%BA%CF%85%CE%B2%CE%B5%CF%81%CE%BD%CE%BF%CE%B1%CF%83%CF%86%CE%AC%CE%BB%CE%B5%CE%B9%CE%B1%CF%82-%CE%B3%CE%B9%CE%B1-%CE%9C%CE%BC%CE%95-13-11-2026.pdf) απευθύνεται σε κάθε Ελληνική μικρομεσαία επιχείρηση, είτε υπάγεται στον ν. 5160/2024 είτε όχι. Σου λέει τι χρειάζεσαι, χωρίς να δεσμεύεται σε προϊόν. Εδώ βλέπεις το επόμενο βήμα: ποιο μενού ανοίγεις, τι πατάς και τι κρατάς για να το αποδείξεις.

Το Microsoft 365 Business Premium καλύπτει πολλά, όχι όλα. Backup, δίκτυο, φυσική ασφάλεια και συμβάσεις μένουν δική σου δουλειά, και σημειώνονται καθαρά. Όπου κάτι λείπει, γράφει και ποια άδεια το καλύπτει. Συχνότερα θα δεις το **Microsoft Defender Suite for Business Premium**, ένα πρόσθετο που φέρνει μαζί Entra ID P2, Defender for Endpoint Plan 2, Defender for Office 365 Plan 2, Defender for Identity και Defender for Cloud Apps.

**Δεν ξέρεις από πού να αρχίσεις;** Κάνε πρώτα τρία πράγματα: [MFA για όλους](#5-3), [αυτόματες ενημερώσεις](#4-1) και [αντίγραφα ασφαλείας που έχεις δοκιμάσει](#12-1).

<!--hub-tools-->

{{< tool-link page="/elegxos-ypagogis" lead="Σε αφορά και ο ν. 5160/2024;" label="Κάνε τον έλεγχο υπαγωγής" tail="σε πέντε ερωτήσεις." >}}

{{< tool-link page="/poia-adeia-microsoft-365" lead="Σου λείπει κάτι από το Business Premium;" label="Δες ποια άδεια το καλύπτει" >}}
