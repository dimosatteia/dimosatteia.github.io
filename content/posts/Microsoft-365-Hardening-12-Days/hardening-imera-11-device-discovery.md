---
title: "12 ημέρες hardening, Ημέρα 11: Βρες τις συσκευές που δεν ξέρεις ότι έχεις"
seoTitle: "Hardening Ημέρα 11: Device discovery στο Defender"
slug: "hardening-imera-11-device-discovery"
date: 2026-12-27T19:30:00+02:00
lastmod: 2026-12-27T19:30:00+02:00
draft: false
homeHighlight: true
weight: -38
keywords:
  - device discovery Defender for Endpoint
  - standard discovery basic discovery
  - unmanaged devices
  - Can be onboarded
  - device inventory onboarding status
  - κατάλογος αγαθών
tags:
  - Microsoft Defender for Endpoint
  - Device Discovery
  - Asset Inventory
  - Exposure Management
  - Hardening
author: "Dimosthenis Atteia"
description: "Ημέρα 11 από 12: με το device discovery, οι υπολογιστές που έχεις ήδη εντοπίζουν τις υπόλοιπες συσκευές του δικτύου σου."
seoDescription: "Device discovery στο Defender for Endpoint: standard ή basic, εξαιρέσεις, φίλτρο Can be onboarded και πλήρης κατάλογος αγαθών για την ΚΥΑ 1689/2025."
summary: "Δεν μπορείς να προστατέψεις ό,τι δεν ξέρεις ότι υπάρχει. Ένας ξεχασμένος server, ένας εκτυπωτής με παλιό firmware, ένα laptop που δεν πέρασε ποτέ από το IT. Σήμερα οι συσκευές που ήδη προστατεύεις σου δείχνουν όλες τις υπόλοιπες."
categories: ["Endpoint & Device"]
series: ["12 Days of Microsoft 365 Hardening"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/Hardening-12-Days/hardening-11-defender-device-discovery-exclusions.webp"
  alt: "Η καρτέλα Exclusions της σελίδας Device discovery στο Microsoft Defender portal"
  caption: "12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα · Ημέρα 11"
  relative: false
verification:
  - feature: "Device discovery (standard και basic discovery)"
    status: "Generally Available"
    license: "Microsoft Defender for Endpoint Plan 2"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/configure-device-discovery"
    verified: 2026-12-27
mitre: ["M1016", "M1047", "T1133"]
---

> 🎄 **Ημέρα 11 από 12** της σειράς [12 ημέρες Microsoft 365 hardening πριν τα Χριστούγεννα](/series/12-days-of-microsoft-365-hardening/).

Όλες οι ρυθμίσεις των προηγούμενων ημερών προστατεύουν τις συσκευές που ξέρεις. Ο επιτιθέμενος όμως δεν διαλέγει από τη δική σου λίστα. Ψάχνει τη συσκευή που ξέχασες: τον παλιό server που «κάποτε θα τον σβήσουμε», τον εκτυπωτή με το προεπιλεγμένο password, το laptop του συνεργάτη που συνδέθηκε στο Wi-Fi.

Το **device discovery** του Defender for Endpoint χρησιμοποιεί τους υπολογιστές που έχεις ήδη κάνει onboard ως αισθητήρες. Παρακολουθούν την κίνηση του δικτύου και, στο **standard discovery**, ρωτούν ενεργά το δίκτυο για να βρουν και να αναγνωρίσουν τις υπόλοιπες συσκευές: υπολογιστές χωρίς agent, routers, switches, εκτυπωτές και κάμερες.

## Τι χρειάζεσαι

- **Άδεια:** Microsoft Defender for Endpoint Plan 2.
- **Τουλάχιστον μία συσκευή onboarded** σε κάθε δίκτυο που θέλεις να δεις, με λειτουργικό που υποστηρίζεται για discovery: Windows 10 έκδοση 1809 ή νεότερη, Windows 11, Windows Server 2019 και νεότερα.
- **Ρόλος:** δικαίωμα διαχείρισης των ρυθμίσεων ασφαλείας του Defender for Endpoint.
- **Μια απόφαση για τα ευαίσθητα δίκτυα.** Το standard discovery κάνει ενεργή σάρωση. Σε δίκτυα παραγωγής ή OT, όπου μια σάρωση μπορεί να ενοχλήσει παλιό εξοπλισμό, βάζεις εξαίρεση ή χρησιμοποιείς basic discovery.

## Βήμα 1: Διάλεξε τρόπο discovery

1. Άνοιξε το [Microsoft Defender portal](https://security.microsoft.com) και πήγαινε στο **System → Settings → Device discovery**. Ή άνοιξε απευθείας το https://security.microsoft.com/settings/device-discovery.
2. Στο **Discovery mode**, διάλεξε:
   - **Standard discovery (recommended):** παθητική παρακολούθηση, πρωτόκολλα ανακάλυψης, multicast και ενεργή σάρωση. Δίνει τον πληρέστερο κατάλογο.
   - **Basic:** μόνο παθητική παρακολούθηση της κίνησης, χωρίς ενεργή σάρωση. Για ευαίσθητα ή παλιά δίκτυα.
3. Αν διάλεξες standard, όρισε ποιες συσκευές σαρώνουν: **All devices (recommended)** ή **Select tags**, αν θέλεις σαρωτές μόνο σε συγκεκριμένα τμήματα του δικτύου.
4. Πάτα **Save**.

[![Η σελίδα Device discovery με επιλεγμένο το Standard discovery](/images/Hardening-12-Days/hardening-11-defender-device-discovery-standard-mode.webp)](/images/Hardening-12-Days/hardening-11-defender-device-discovery-standard-mode.webp)
> 📷 **Εικόνα 1:** Το **Discovery mode** σε **Standard discovery (recommended)**.

## Βήμα 2: Εξαίρεσε ό,τι δεν πρέπει να σαρωθεί

1. Στην ίδια σελίδα, πήγαινε στο **Exclusions** και πάτα **Add exclusion**.
2. Βάλε τη διεύθυνση IP ή το subnet, π.χ. το δίκτυο των PLC, και μια περιγραφή.
3. Πάτα **Save**.

Η εξαίρεση σταματά μόνο την ενεργή σάρωση. Οι συσκευές εξακολουθούν να εντοπίζονται παθητικά, αν επικοινωνούν με συσκευή onboarded. Για συσκευές OT, η Microsoft παραπέμπει στο Microsoft Defender for IoT, που είναι ξεχωριστό προϊόν.

## Βήμα 3: Δες τι βρέθηκε και αποφάσισε

Περίμενε μία-δύο ημέρες για να γεμίσει ο κατάλογος. Μετά:

1. Πήγαινε στο **Assets → Devices**.
2. Πρόσθεσε φίλτρο **Onboarding status** και διάλεξε **Can be onboarded**. Αυτές είναι συσκευές με λειτουργικό που υποστηρίζει το Defender for Endpoint, αλλά χωρίς agent. Η Microsoft προτείνει να τις κάνεις onboard.
3. Κοίτα και τα **Unsupported**: είναι οι εκτυπωτές, τα switches και ό,τι άλλο δεν παίρνει agent. Στα **Insufficient info** το Defender δεν μπόρεσε να καταλάβει αν η συσκευή υποστηρίζεται. Για να πάρει περισσότερα στοιχεία, άνοιξε το standard discovery σε περισσότερες συσκευές του ίδιου δικτύου.
4. Για κάθε συσκευή αποφασίζεις: onboard, απόσυρση από το δίκτυο, ή καταγραφή στον κατάλογο αγαθών με τον υπεύθυνό της και τα αντισταθμιστικά μέτρα.

[![Το Device inventory με φίλτρο Onboarding status Can be onboarded](/images/Hardening-12-Days/hardening-11-defender-device-inventory-can-be-onboarded.webp)](/images/Hardening-12-Days/hardening-11-defender-device-inventory-can-be-onboarded.webp)
> 📷 **Εικόνα 2:** Το **Device inventory** με φίλτρο **Onboarding status: Can be onboarded**. Τα ονόματα, οι διευθύνσεις IP και οι αριθμοί συσκευών έχουν αποκρυφτεί ή μηδενιστεί.

## Πώς ελέγχεις ότι δουλεύει

Το καλύτερο τεστ είναι μια συσκευή που ξέρεις ότι υπάρχει αλλά δεν έχει agent, π.χ. ο εκτυπωτής του ορόφου. Ψάξε την IP του στο **Device inventory**. Αν εμφανίζεται, το discovery δουλεύει στο τμήμα αυτό του δικτύου. Αν όχι, δες αν υπάρχει συσκευή onboarded στο ίδιο subnet.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [11.α](/kya-1689-2025/#11-α):** ακριβής και ενημερωμένος κατάλογος αγαθών.
- **ΚΥΑ 1689/2025 [19.δ](/kya-1689-2025/#19-δ):** αποτροπή σύνδεσης μη εξουσιοδοτημένων συσκευών. Πρώτα πρέπει να τις δεις.
- **ΚΥΑ 1689/2025 [17.ε](/kya-1689-2025/#17-ε):** περιοδικές σαρώσεις με αυτοματοποιημένα εργαλεία.
- **Οδηγία NIS2 [21.2.θ](/nis2/#21-2-θ):** διαχείριση στοιχείων ενεργητικού.
- **ISO/IEC 27001 [A.5.9](/iso-27001/#A-5-9):** inventory of information and other associated assets.
- **GDPR [30.1](/gdpr/#30-1) και [32.1.β](/gdpr/#32-1-β):** δεν μπορείς να τεκμηριώσεις πού γίνεται επεξεργασία, ούτε να την προστατέψεις, σε συσκευές που δεν ξέρεις ότι υπάρχουν.

Τεκμήρια για τον ελεγκτή: screenshot της ρύθμισης discovery και των εξαιρέσεων, export του device inventory με το onboarding status, και η απόφαση για κάθε συσκευή χωρίς agent.

**Επόμενη, Ημέρα 12:** δοκιμάζεις τους break-glass λογαριασμούς.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [Microsoft Defender for Endpoint device discovery overview](https://learn.microsoft.com/en-us/defender-endpoint/device-discovery) · [Review and assess devices in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/assess-devices) · [Devices in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/devices-overview).

Τελευταίος έλεγχος στοιχείων: 27 Δεκ 2026.
