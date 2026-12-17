---
title: "Microsoft 365 Security: τι άλλαξε (εβδομάδα 51/2026)"
slug: "microsoft-365-security-ti-allaxe-2026-w51"
date: 2026-12-18T08:00:00+02:00
lastmod: 2026-12-18T08:00:00+02:00
draft: false
keywords:
  - Microsoft Defender νέα
  - network protection Linux
  - Defender for Endpoint Linux eBPF
  - legacy network protection Linux
  - local AI agent discovery
  - AgentsInfo advanced hunting
  - DisruptionAndResponseEvents
  - automatic attack disruption
tags:
  - Microsoft Defender XDR
  - Microsoft Defender for Endpoint
  - Linux
  - Advanced Hunting
  - Εβδομαδιαία σύνοψη
author: "Dimosthenis Atteia"
description: "Εβδομάδα 51/2026: νέο network protection στο MDE για Linux, εντοπισμός τοπικών AI agents σε Linux και WSL, και το αποτέλεσμα του attack disruption στο hunting."
summary: "Το Defender for Endpoint για Linux παίρνει νέο network protection με eBPF και το παλιό σβήνει ως τις 31 Ιανουαρίου 2027. Ο εντοπισμός τοπικών AI agents φτάνει σε Linux και WSL, και το advanced hunting δείχνει πλέον αν πέτυχε κάθε ενέργεια του automatic attack disruption."
categories: ["Security Operations & XDR"]
mitre: ["T1021", "T1071.001", "T1078", "M1047", "M1054"]
series: ["Microsoft 365 Security Weekly"]
ShowToc: true
TocOpen: false
weight: -29
cover:
  image: "/images/WSUM365.webp"
  alt: "Weekly Security Update: εβδομαδιαία ενημέρωση για το Microsoft 365 Security"
  caption: "Microsoft 365 Security: εβδομαδιαία ενημέρωση"
  relative: false
  hidden: false
# Πλαίσιο «Last verified»: η ημερομηνία είναι ο έλεγχος του τεύχους (στιγμιότυπο της εβδομάδας)
verification:
  - feature: "Defender for Endpoint: νέο network protection για Linux και απόσυρση του παλιού"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux"
    verified: 2026-12-17
  - feature: "Defender for Endpoint: εντοπισμός τοπικών AI agents σε Linux και WSL"
    status: "Public Preview"
    license: "Defender for Endpoint Plan 2"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents"
    verified: 2026-12-17
  - feature: "Defender XDR: αποτέλεσμα των ενεργειών attack disruption στο DisruptionAndResponseEvents"
    status: "Public Preview"
    license: "Δεν αναφέρεται"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-disruptionandresponseevents-table"
    verified: 2026-12-17
---

## Με μια ματιά

Η αλλαγή της εβδομάδας που θέλει ενέργεια είναι στο Defender for Endpoint για Linux: έρχεται **νέο network protection** με eBPF, ανοιχτό από προεπιλογή, και το **παλιό network protection αποσύρεται**. Αν το είχες ανοίξει με το `mdatp_managed.json`, πρέπει να βγάλεις τη ρύθμιση πριν από την έκδοση `101.27012.*`, ενώ όπου το είχε ανοίξει η Microsoft, θα το κλείσει η ίδια ως τις **31 Ιανουαρίου 2027**. Στο ίδιο προϊόν, ο **εντοπισμός τοπικών AI agents** φτάνει σε Linux και WSL, και στο Defender XDR το advanced hunting δείχνει πλέον **αν πέτυχε, απέτυχε ή παραλείφθηκε** κάθε ενέργεια του automatic attack disruption.

## Οι αλλαγές της εβδομάδας

### 1. Defender for Endpoint: νέο network protection για Linux, το παλιό αποσύρεται

**Φάση:** Preview, σύμφωνα με τη σελίδα «What's new» του Δεκεμβρίου 2026. Στη σελίδα της δυνατότητας, η ανίχνευση ύποπτων εξερχόμενων συνδέσεων και η αναζήτηση ιστορικού σε IPs και domains δίνονται ως Generally Available από την έκδοση `101.26072.0004`, και η ανίχνευση ύποπτης DNS δραστηριότητας ως Public Preview στα Insiders-Slow και Insiders-Fast channels · **Άδεια:** δεν αναφέρεται στη σελίδα της δυνατότητας. Για onboarding σε Linux, οι servers θέλουν Defender for Servers Plan 1 ή Plan 2, Defender for Endpoint for servers ή Defender for Business servers, και τα desktops Defender for Endpoint P2.

**Τι αλλάζει.** Το νέο network protection καταγράφει με eBPF τις εξερχόμενες συνδέσεις και τα DNS queries, μαζί με το process που τα ξεκίνησε, με ελάχιστη επιβάρυνση. Είναι ανοιχτό από προεπιλογή και δεν θέλει ρύθμιση. Οι ανιχνεύσεις της Microsoft βγάζουν alerts και incidents για C2, DNS tunnelling και διαρροή δεδομένων. Οι συνδέσεις γράφονται στον `DeviceNetworkEvents` με `RemoteUrl`, και οι DNS απαντήσεις στον `DeviceEvents` με `ActionType` `DnsQueryResponse`. Δεν μπλοκάρει ακόμα συνδέσεις. Το παλιό network protection για Linux (preview), που βασιζόταν σε deep packet inspection, δεν υποστηρίζεται από την έκδοση `101.27012.*`.

**Τι να κάνεις.** Δες πώς είχες ανοίξει το παλιό network protection. Αν το έκανε η Microsoft από το backend, το κλείνει η ίδια ως τις 31 Ιανουαρίου 2027. Αν το άνοιξες με managed configuration (JSON), βγάλε τη ρύθμιση πριν αναβαθμίσεις στην `101.27012.*`. Αν το έχεις σε πολιτική του Defender portal, βάλ' το **Not configured**, γιατί στο Linux δεν εφαρμόζεται. Ανέβασε τους agents στην `101.26072.0004` ή νεότερη και έλεγξε με `mdatp health --field app_version` ότι φτάνουν τα γεγονότα στο advanced hunting.

**Αναλυτικά:** [Preview: Νέο network protection στο MDE για Linux](/posts/previews/defender-endpoint-linux-new-network-protection/)

**Πηγή:** [Network protection for Linux (preview)](https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Prerequisites for Microsoft Defender for Endpoint on Linux](https://learn.microsoft.com/en-us/defender-endpoint/mde-linux-prerequisites)

### 2. Defender for Endpoint: εντοπισμός τοπικών AI agents σε Linux και WSL

**Φάση:** Preview · **Άδεια:** Microsoft Defender for Endpoint Plan 2 για τον εντοπισμό, το inventory και το advanced hunting. Το risk level, τα risk indicators και τα security recommendations θέλουν Microsoft 365 E7, ή Microsoft Agent 365 μαζί με Defender for Endpoint Plan 2.

**Τι αλλάζει.** Ο εντοπισμός τοπικών AI agents και των MCP servers τους, που υπήρχε για Windows και macOS, φτάνει σε onboarded συσκευές Linux και σε WSL. Στο Linux θέλει Defender `101.26102.0001` ή νεότερο, και ο εντοπισμός των ρυθμίσεων MCP server θέλει τη συσκευή στο Insiders-Slow channel. Στο WSL ο εντοπισμός MCP server δεν υποστηρίζεται ακόμα. Οι agents εμφανίζονται στο **Assets → AI agents → Local agents** και στον πίνακα `AgentsInfo` με `Platform == "LocalAgents"`. Χρειάζεται Defender Antivirus σε active mode με real-time protection, και μόνο commercial cloud.

**Τι να κάνεις.** Τρέξε το inventory query του Microsoft Learn στο `AgentsInfo` και δες ποιοι coding agents τρέχουν στους Linux servers και developers σου. Ξεκίνα από όσους έχουν `autoApprove` `"true"` ή host process που δεν είναι trusted. Αποφάσισε ποιοι agents επιτρέπονται και γράψ' το στην πολιτική ορθής χρήσης.

**Αναλυτικά:** [Preview: Εντοπισμός τοπικών AI agents σε Linux και WSL](/posts/previews/defender-endpoint-local-ai-agent-discovery-linux-wsl/)

**Πηγή:** [Discover local AI agents with Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents) · [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint)

### 3. Defender XDR: τι έγινε με κάθε ενέργεια του attack disruption

**Φάση:** Preview · **Άδεια:** δεν αναφέρεται στην πηγή.

**Τι αλλάζει.** Ο πίνακας `DisruptionAndResponseEvents` του advanced hunting καταγράφει πλέον το αποτέλεσμα κάθε αιτήματος ενέργειας του automatic attack disruption, π.χ. contain device, contain user ή disable user. Το `ReportType` παίρνει τις τιμές `ActionRequestSucceeded`, `ActionRequestFailed` και `ActionRequestSkipped`. Οι νέες στήλες `AlertId` και `FailureReason` δείχνουν ποιο alert ξεκίνησε την ενέργεια και γιατί δεν έγινε, με τιμές όπως `MDIIsNotEnabledOrConfigured`, `TenantIsNotLicensed` ή `DeviceIsExcludedFromAutomatedActions`. Προσοχή: «Succeeded» σημαίνει ότι η ενέργεια ξεκίνησε, όχι ότι η πολιτική εφαρμόστηκε σε κάθε συσκευή.

**Τι να κάνεις.** Τρέξε το query του Microsoft Learn για τα `ActionRequestFailed` και `ActionRequestSkipped` των τελευταίων 30 ημερών, ομαδοποιημένα ανά `FailureReason`. Κάθε `MDIIsNotEnabledOrConfigured` ή εξαίρεση από automated actions είναι κενό στην αυτόματη απόκριση που καλό είναι να ξέρεις πριν από το επόμενο περιστατικό.

**Αναλυτικά:** [Preview: Το αποτέλεσμα του attack disruption στο advanced hunting](/posts/previews/defender-xdr-attack-disruption-action-outcomes/)

**Πηγή:** [DisruptionAndResponseEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-disruptionandresponseevents-table) · [Details and results of an automatic attack disruption action](https://learn.microsoft.com/en-us/defender-xdr/autoad-results) · [What's new in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/whats-new)

## Νέοι πόροι

- **[Ask Microsoft Security: Defending against ARTEX and AI-powered attacks](https://techcommunity.microsoft.com/event/microsoft-security-events/ask-microsoft-security-defending-against-artex-and-ai-powered-attacks/4581536)**, live συζήτηση με ερωτήσεις και απαντήσεις, με ομιλητές από Microsoft Threat Intelligence, Microsoft Incident Response (DART), Exposure Management και Microsoft Defender. Ανακοινώθηκε στις 15 Δεκεμβρίου 2026 στο Message Center MC1594821 (αρχείο mc.merill.net). Η ανακοίνωση δεν δίνει ημερομηνία και ώρα, οπότε τις βλέπεις στη σελίδα της εκδήλωσης. Σύμφωνα με την ανακοίνωση, επιτιθέμενοι χρησιμοποιούν agentic AI frameworks όπως το ARTEX για να επιταχύνουν πραγματικές επιθέσεις, μεταξύ άλλων για την ενεργή εκμετάλλευση ευπαθειών σε ASP.NET και IIS. Αξίζει για την ομάδα του SOC αν έχεις IIS εκτεθειμένο στο internet. Η ενημέρωση δεν αρκεί από μόνη της: η συζήτηση καλύπτει και την αξιολόγηση της έκθεσης, την έρευνα για πιθανή παραβίαση και τον καθαρισμό της μόνιμης πρόσβασης του επιτιθέμενου.

## Προσοχή αυτή την εβδομάδα

**Διόρθωση, Defender for Office 365.** Στο [τεύχος 50](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w50/) γράψαμε ότι οι ημερομηνίες για τους πίνακες `SubmissionEvents` και `SubmissionResults` ισχύουν όπως στο [τεύχος 49](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/). Δεν ισχύουν. Σύμφωνα με την ανακοίνωση MC1484009, όπως ενημερώθηκε στις 9 Δεκεμβρίου 2026, το Public Preview ξεκινά τον Δεκέμβριο 2026 και ολοκληρώνεται έως τον Φεβρουάριο 2027, και το GA ξεκινά τον Ιανουάριο 2027 και ολοκληρώνεται έως τον Μάρτιο 2027. Στο Message Center του δικού μας tenant, το πεδίο **Timing of change** δείχνει από αρχές Ιανουαρίου έως τέλη Μαρτίου 2027, οπότε δες τι δείχνει στο δικό σου. Η ανακοίνωση δεν ζητά ενέργεια. Αν έχεις σχεδιάσει detections πάνω σε αυτούς τους πίνακες, μετάθεσε το πλάνο κατά έναν μήνα. Πηγή: Message Center [MC1484009](https://mc.merill.net/message/MC1484009) (αρχείο mc.merill.net).

**6 Ιανουαρίου 2027, Defender for Cloud Apps.** Αποσύρονται τα DLP file policies για SharePoint και OneDrive, σε λιγότερο από τρεις εβδομάδες και με τις γιορτές στη μέση. Για εφαρμογές εκτός Microsoft η ημερομηνία είναι η 30ή Απριλίου 2027. Τα βήματα της μετάβασης στο Microsoft Purview είναι στο [τεύχος 50](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w50/). Πηγή: [Migrate file policies to Microsoft Purview](https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview).

**31 Ιανουαρίου 2027, Defender for Endpoint για Linux.** Ως αυτή την ημερομηνία η Microsoft κλείνει το παλιό network protection στις συσκευές όπου το είχε ανοίξει η ίδια από το backend (αλλαγή 1). Εκεί δεν χρειάζεται ενέργεια. Αν το άνοιξες εσύ με JSON, η προθεσμία σου είναι η αναβάθμιση στην έκδοση `101.27012.*`, για την οποία η πηγή δεν δίνει ημερομηνία. Πηγή: [Network protection for Linux (preview)](https://learn.microsoft.com/en-us/defender-endpoint/network-protection-linux#deprecation-of-the-legacy-network-protection-feature).

Όλες οι προθεσμίες, και στο Outlook σου: [Ημερολόγιο προθεσμιών](/prothesmies/).

## Σύνδεση με την ΚΥΑ 1689/2025

- **[24.γ](/kya-1689-2025/#24-γ), καταγραφή δραστηριοτήτων:** οι εξερχόμενες συνδέσεις και τα DNS queries των Linux συσκευών καταγράφονται με το process που τα ξεκίνησε (αλλαγή 1).
- **[19.θ](/kya-1689-2025/#19-θ), ασφάλεια του DNS:** ανίχνευση DNS tunnelling και C2 μέσω DNS στο Linux (αλλαγή 1).
- **[14.δ](/kya-1689-2025/#14-δ), αξιολόγηση της ασφαλούς παραμετροποίησης με νέες εκδόσεις:** η παλιά ρύθμιση network protection βγαίνει από το baseline πριν από την `101.27012.*` (αλλαγή 1).
- **[11.α](/kya-1689-2025/#11-α), κατάλογος αγαθών:** οι τοπικοί AI agents και οι MCP servers τους μπαίνουν στο inventory (αλλαγή 2).
- **[20.β](/kya-1689-2025/#20-β), ανίχνευση μη εξουσιοδοτημένου λογισμικού:** βλέπεις ποιοι agents τρέχουν χωρίς έγκριση (αλλαγή 2).
- **[24.στ](/kya-1689-2025/#24-στ), αξιολόγηση των διαδικασιών απόκρισης:** μετράς αν οι αυτόματες ενέργειες του attack disruption εκτελούνται και γιατί αποτυγχάνουν (αλλαγή 3).

Όλες οι απαιτήσεις της ΚΥΑ 1689/2025 με την αντιστοίχισή τους βρίσκονται στον [οδηγό της ΚΥΑ 1689/2025](/kya-1689-2025/).

Στον οδηγό για την **[Οδηγία NIS2](/nis2/)** οι αλλαγές της εβδομάδας αντιστοιχούν στα [21.2.β](/nis2/#21-2-β), [21.2.στ](/nis2/#21-2-στ) και [21.2.θ](/nis2/#21-2-θ). Στο **[ISO/IEC 27001](/iso-27001/)** αντιστοιχούν στα [A.5.9](/iso-27001/#A-5-9), [A.5.26](/iso-27001/#A-5-26), [A.8.9](/iso-27001/#A-8-9), [A.8.15](/iso-27001/#A-8-15), [A.8.16](/iso-27001/#A-8-16), [A.8.19](/iso-27001/#A-8-19) και [A.8.20](/iso-27001/#A-8-20), και στον **[GDPR](/gdpr/)** στα [32.1.β](/gdpr/#32-1-β) και [32.1.δ](/gdpr/#32-1-δ). Ο καθένας έχει checklist σε Excel.

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Για αυτό το τεύχος ελέγχθηκαν μέσω του Microsoft Learn οι σελίδες «What's new» των Defender XDR, Defender for Endpoint, Defender for Office 365, Defender for Identity, Defender for Cloud Apps, Defender for Cloud και Microsoft Sentinel, και οι σελίδες λεπτομερειών για κάθε αλλαγή.

Στο αρχείο mc.merill.net, οι αναρτήσεις από τις 11 έως τις 16 Δεκεμβρίου δεν έχουν καμία αλλαγή για Defender ή Sentinel. Βρέθηκε μόνο η πρόσκληση MC1594821 για το webinar στους «Νέους πόρους». Για τις αλλαγές 1 έως 3 δεν βρέθηκε ανακοίνωση στο Message Center. Στο αρχείο βρήκαμε και την ενημέρωση της MC1484009 στις 9 Δεκεμβρίου, που το τεύχος 50 δεν είχε δει, γιατί τότε το αρχείο δεν ήταν προσβάσιμο. Η ροή RSS που διαβάσαμε σταματά στις 16 Δεκεμβρίου. Για τις 17 και 18 Δεκεμβρίου ελέγξαμε απευθείας το Message Center του δικού μας tenant, και δεν είχε ανακοινώσεις. Οι ανακοινώσεις του Message Center διαφέρουν από tenant σε tenant, γι' αυτό σύγκρινέ τες με το δικό σου Message Center. Η αναζήτηση στα blogs του Microsoft Defender XDR, του Microsoft Sentinel και του Microsoft Defender for Cloud στο Tech Community δεν έδωσε άλλες αναρτήσεις αυτής της εβδομάδας.

Οι ανακοινώσεις MC1594821 και MC1484009 διαβάστηκαν από το mc.merill.net, ένα δημόσιο αρχείο του Microsoft 365 Message Center που το συντηρεί ο Merill Fernando και όχι η Microsoft.

Τι βρέθηκε στις σελίδες «What's new»: του Defender for Endpoint έχει για τον Δεκέμβριο τις αλλαγές 1 και 2, νέες από το προηγούμενο τεύχος. Τα υπόλοιπα του Δεκεμβρίου τα καλύψαμε στα [τεύχη 49](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w49/) και [50](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w50/). Του Defender XDR έχει για τον Δεκέμβριο μόνο την αλλαγή 3. Του Defender for Cloud Apps και του Defender for Office 365 δεν έχουν κάτι νέο μετά το τεύχος 50. Του Defender for Identity και του Microsoft Sentinel η νεότερη ενότητα είναι του Νοεμβρίου, και του Defender for Cloud η νεότερη καταχώριση είναι της 4ης Νοεμβρίου.

Τελευταίος έλεγχος αδειών και στοιχείων: 17 Δεκ 2026.
