---
title: "Preview: Εντοπισμός τοπικών AI agents σε Linux και WSL"
seoTitle: "Preview: Τοπικοί AI agents σε Linux και WSL στο MDE"
slug: "defender-endpoint-local-ai-agent-discovery-linux-wsl"
date: 2026-12-18T08:10:00+02:00
lastmod: 2026-12-18T08:10:00+02:00
draft: false
keywords:
  - local AI agent discovery
  - Microsoft Defender for Endpoint Linux
  - WSL AI agents
  - MCP servers inventory
  - AgentsInfo advanced hunting
  - coding agents ασφάλεια
  - autoApprove AI agent
tags:
  - Microsoft Defender for Endpoint
  - AI Security
  - Linux
  - Advanced Hunting
  - NIS2
  - ISO 27001
author: "Dimosthenis Atteia"
description: "Το Defender for Endpoint εντοπίζει πλέον τοπικούς AI agents και τους MCP servers τους και σε Linux και WSL. Τι θέλει, ποια άδεια, και πώς βρίσκεις τους agents που ενεργούν χωρίς έγκριση."
seoDescription: "Τοπικοί AI agents και MCP servers σε Linux και WSL στο Defender for Endpoint, σε Preview: προϋποθέσεις, άδειες και queries στο AgentsInfo."
summary: "Οι developers και οι διαχειριστές σου τρέχουν coding agents πάνω σε Linux και WSL, συχνά με δικαίωμα να εκτελούν εντολές χωρίς να ρωτάνε. Το Defender for Endpoint τους εντοπίζει πλέον και εκεί. Δες τι θέλει για να δουλέψει και με ποιο query βρίσκεις τους πιο επικίνδυνους."
categories: ["AI Security"]
releases:
  - "preview"
ShowToc: true
TocOpen: false
cover:
  image: "https://learn.microsoft.com/en-us/defender-endpoint/media/local-agent-discovery-overview/discovery-overview.png"
  alt: "Η καρτέλα Local agents στη σελίδα AI agents του Microsoft Defender portal, με τη λίστα των τοπικών AI agents που εντοπίστηκαν"
  caption: "Πηγή εικόνας: Microsoft Learn"
  relative: false
# Πλαίσιο «Last verified»: κάθε χαρακτηριστικό με τη φάση, την άδεια, την πηγή και την ημερομηνία ελέγχου
verification:
  - feature: "Εντοπισμός τοπικών AI agents σε Linux και WSL"
    status: "Public Preview"
    license: "Defender for Endpoint Plan 2"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents"
    verified: 2026-12-17
  - feature: "Risk level, risk indicators και security recommendations για τοπικούς AI agents"
    status: "Not stated"
    license: "Microsoft 365 E7, ή Microsoft Agent 365 με Defender for Endpoint Plan 2"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents#licensing"
    verified: 2026-12-17
# MITRE ATT&CK®: ονόματα στο data/mitre.yaml
mitre: ["M1047", "M1054"]
---

Ένας coding agent που τρέχει στο laptop ενός developer ή σε έναν Linux server δεν είναι απλά άλλη μια εφαρμογή. Διαβάζει αρχεία, τρέχει εντολές και συνδέεται σε MCP servers, με τα δικαιώματα του λογαριασμού που τον ξεκίνησε. Αν έχει ρυθμιστεί να εγκρίνει μόνος του τις ενέργειές του, κανείς δεν βλέπει τι κάνει πριν το κάνει. Και συνήθως κανείς στην ομάδα ασφάλειας δεν ξέρει καν ότι υπάρχει.

Το Microsoft Defender for Endpoint ήδη εντόπιζε τοπικούς AI agents σε Windows και macOS. Από τον **Δεκέμβριο 2026**, σε **Preview**, ο εντοπισμός φτάνει και σε **Linux** και **Windows Subsystem for Linux (WSL)**.

## Τι αλλάζει

| Στοιχείο | Τι λέει το Microsoft Learn |
|---|---|
| Φάση | Preview για Linux και WSL |
| Έκδοση Linux | Defender for Endpoint `101.26102.0001` ή νεότερη |
| MCP servers στο Linux | Ο εντοπισμός των ρυθμίσεων MCP server θέλει τη συσκευή στο Insiders-Slow channel |
| MCP servers στο WSL | Δεν υποστηρίζεται ακόμα |
| Antivirus | Microsoft Defender Antivirus σε active mode με real-time protection |
| Cloud | Μόνο commercial cloud, όχι sovereign ή national clouds |
| Ρύθμιση | Καμία πέρα από το onboarding. Ο εντοπισμός ξεκινά αυτόματα |

**Άδειες.** Η σελίδα του Microsoft Learn τις χωρίζει σε δύο επίπεδα:

| Δυνατότητα | Άδεια |
|---|---|
| Εντοπισμός, inventory με λεπτομέρειες, συσκευή, λογαριασμός και MCP servers | Microsoft Defender for Endpoint Plan 2 |
| Queries στο advanced hunting, και στον πίνακα `AgentsInfo` | Microsoft Defender for Endpoint Plan 2 |
| Risk level, risk indicators και security recommendations | Microsoft 365 E7, ή Microsoft Agent 365 μαζί με Defender for Endpoint Plan 2 |

Το Microsoft 365 E5 και το E7 περιλαμβάνουν Defender for Endpoint Plan 2. Το Microsoft 365 E3 περιλαμβάνει μόνο Plan 1, οπότε με E3 δεν έχεις τον εντοπισμό.

## Πώς δουλεύει και τι να προσέξεις

**Τι σημαίνει «εντοπίστηκε».** Για τον εντοπισμό με βάση το process, αρκεί να δει ο Defender το process του agent να τρέχει. Ο χρήστης δεν χρειάζεται να έχει στείλει prompt. Η σελίδα το λέει καθαρά: ο εντοπισμός δεν αποδεικνύει ενεργή χρήση ή επιτυχημένη πρόσβαση σε υπηρεσία AI. Είναι inventory, όχι τεκμήριο κατάχρησης.

**Μία εγγραφή ανά εγκατάσταση.** Ο ίδιος agent σε δέκα συσκευές, ή με δύο λογαριασμούς στην ίδια συσκευή, εμφανίζεται πολλές φορές. Μέτρα συσκευές, όχι γραμμές.

**Πού τους βλέπεις.** Στο Defender portal, **Assets → AI agents**, καρτέλα **Local agents**. Από τον agent, το **Go hunt** ανοίγει το advanced hunting και το **View on map** το attack surface map. Για τα δικαιώματα με unified RBAC θέλεις **Security operations → Security data → Security data basics (Read)** με data source **Security for AI**.

**Τι κοιτάς πρώτα.** Στο `AgentsInfo`, οι ρυθμίσεις του τοπικού agent είναι μέσα στη στήλη `RawAgentInfo`, στο `localAgentMetadata`. Δύο πεδία μετράνε περισσότερο:

- `autoApprove`: αν ο agent ενεργεί χωρίς να ζητά έγκριση από τον χρήστη.
- `trustedProcess`: αν το process που τον φιλοξενεί είναι trusted.

Και τα δύο είναι **strings** `"true"` ή `"false"`, όχι boolean. Σύγκρινέ τα ως κείμενο, όχι με `tobool()`.

Το query του Microsoft Learn για agents με επικίνδυνη ρύθμιση:

```kusto
AgentsInfo
| where Platform == "LocalAgents"
| summarize arg_max(Timestamp, Name, Version, LifecycleStatus, RawAgentInfo)
    by AgentId
| where LifecycleStatus !in~ ("Deleted", "Uninstalled")
| extend AgentMetadata = RawAgentInfo.localAgentMetadata
| extend AutoApprove = tostring(AgentMetadata.autoApprove),
         TrustedProcess = tostring(AgentMetadata.trustedProcess),
         Vendor = tostring(AgentMetadata.vendor),
         Process = tostring(AgentMetadata.relatedProcess),
         Device = tostring(AgentMetadata.deviceName),
         Account = tostring(AgentMetadata.accountName)
| where AutoApprove =~ "true" or TrustedProcess =~ "false"
| extend RiskReason = case(
    AutoApprove =~ "true" and TrustedProcess =~ "false",
        "Acts without approval, and the host process isn't trusted",
    AutoApprove =~ "true",
        "Acts without approval",
    "The host process isn't trusted")
| project Agent = Name, Vendor, Version, Process, Device, Account,
          AutoApprove, TrustedProcess, RiskReason, LastSeen = Timestamp
| sort by Device asc, Agent asc
```

Η ίδια σελίδα έχει queries που ενώνουν το `AgentsInfo` με τα `ExposureGraphNodes` και `ExposureGraphEdges`, για να δεις ποιοι επικίνδυνοι agents τρέχουν σε critical συσκευές και ποιοι χρήστες φτάνουν μέσω αυτών σε ευαίσθητα δεδομένα.

## Τι κάνεις τώρα

1. Έλεγξε ότι οι Linux συσκευές σου έχουν Defender `101.26102.0001` ή νεότερο και antivirus σε active mode με real-time protection. Στο Linux, η έκδοση φαίνεται με `mdatp health --field app_version`.
2. Άνοιξε **Assets → AI agents → Local agents** και δες στη στήλη **OS platform** τι εντοπίστηκε σε Linux.
3. Τρέξε το query παραπάνω στο **Hunting → Advanced hunting** και φτιάξε λίστα με τους agents που έχουν `autoApprove` `"true"`.
4. Για κάθε agent της λίστας, μίλα με τον ιδιοκτήτη της συσκευής: χρειάζεται τη ρύθμιση αυτόματης έγκρισης; Σε servers παραγωγής η απάντηση συνήθως είναι όχι.
5. Αν θέλεις και τους MCP servers στο Linux, βάλε μια μικρή ομάδα δοκιμής στο Insiders-Slow channel, μέσα από τη διαδικασία διαχείρισης αλλαγών.
6. Γράψε στην πολιτική ορθής χρήσης ποιοι AI agents επιτρέπονται και με ποιες ρυθμίσεις, και επανέλαβε το query κάθε μήνα.

> 📖 **Θέλεις όλη την εικόνα;** Το επόμενο βήμα μετά τον εντοπισμό είναι η προστασία κατά την εκτέλεση: **[Preview: AI agent runtime protection, το Defender for Endpoint σταματά το prompt injection στους τοπικούς AI agents](/posts/previews/defender-endpoint-ai-agent-runtime-protection-intune/)**.

## Σύνδεση με ΚΥΑ 1689/2025, NIS2, ISO 27001 και GDPR

- **ΚΥΑ 1689/2025 [11.α](/kya-1689-2025/#11-α):** ακριβής και ενημερωμένος κατάλογος αγαθών, και λογισμικού. Οι τοπικοί AI agents και οι MCP servers τους μπαίνουν στο inventory.
- **ΚΥΑ 1689/2025 [20.β](/kya-1689-2025/#20-β):** ανίχνευση μη εξουσιοδοτημένου λογισμικού. Βλέπεις ποιοι agents τρέχουν χωρίς έγκριση.
- **ΚΥΑ 1689/2025 [14.β](/kya-1689-2025/#14-β):** ασφαλής παραμετροποίηση με αρχές least privilege. Η αυτόματη έγκριση ενεργειών είναι ρύθμιση που αξιολογείς.
- **Οδηγία NIS2 [21.2.θ](/nis2/#21-2-θ):** διαχείριση πάγιων στοιχείων.
- **ISO/IEC 27001 [A.5.9](/iso-27001/#A-5-9) και [A.8.19](/iso-27001/#A-8-19):** inventory of information and other associated assets, installation of software on operational systems.
- **GDPR [32.1.β](/gdpr/#32-1-β):** εμπιστευτικότητα των συστημάτων επεξεργασίας. Ένας agent με αυτόματη έγκριση σε server με προσωπικά δεδομένα έχει την πρόσβαση του λογαριασμού του.

Τεκμήρια για τον ελεγκτή: εξαγωγή της λίστας **Local agents** με ημερομηνία, το αποτέλεσμα του query για agents με `autoApprove`, η απόφαση για κάθε agent (εγκρίθηκε, άλλαξε ρύθμιση, αφαιρέθηκε) με τον υπεύθυνο, και η ενότητα της πολιτικής ορθής χρήσης για τους AI agents.

---

## Πηγές και επαλήθευση {#last-verified}

{{< verification >}}

Επιπλέον πηγές: [New features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint) · [Local AI agent discovery overview](https://learn.microsoft.com/en-us/defender-endpoint/local-agent-discovery-overview) · [AI agent support matrix](https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix). Η εικόνα του άρθρου είναι από τη σελίδα [Discover local AI agents with Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents) και δείχνει το inventory γενικά, όχι συσκευή Linux. Στο αρχείο mc.merill.net δεν βρέθηκε ανακοίνωση του Message Center για αυτή την αλλαγή, από τις 11 έως τις 16 Δεκεμβρίου 2026. Το θέμα πρωτοεμφανίστηκε στο [Microsoft 365 Security: τι άλλαξε (εβδομάδα 51/2026)](/posts/weekly-security-update/microsoft-365-security-ti-allaxe-2026-w51/).

Τελευταίος έλεγχος στοιχείων: 17 Δεκ 2026.
