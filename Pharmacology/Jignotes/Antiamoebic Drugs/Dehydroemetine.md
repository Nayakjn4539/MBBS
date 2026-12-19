---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1196
---

# Dehydroemetine

#### Overview
Dehydroemetine is an ipecac alkaloid utilized as an alternative chemotherapeutic agent for the treatment of [[amebiasis]]. Because of its narrow therapeutic index and high incidence of severe systemic toxicity, its clinical application is highly restricted today, having been largely replaced by safer alternatives like [[Metronidazole]].

> [!warning] Diagram Alert
> Flowchart illustrating the cellular uptake of Dehydroemetine by Entamoeba histolytica and its direct blockade of the chain elongation phase during ribosomal protein synthesis

#### Mechanism of Action
*   **Target site:** Amoebic ribosomes.
*   **Action:** Dehydroemetine exerts its antiamoebic effects by directly inhibiting protein synthesis within the parasite.
*   **Specific step:** It specifically blocks the chain elongation phase of peptide synthesis, rapidly halting the growth and replication of the amoeba. 

#### Pharmacokinetics and Route of Administration
*   **Preferred Route:** The drug must be administered via Intramuscular injection. 
*   **Avoid Oral Route:** Oral administration is strongly discouraged because Dehydroemetine acts as a severe gastric irritant (consistent with its origins as an ipecac alkaloid) and will induce profound nausea and vomiting before it can be effectively absorbed.

#### Clinical Utility
*   **Reserve Therapy:** It is classified solely as an alternative agent for severe forms of tissue amebiasis or amebic liver abscess when first-line therapies are contraindicated or fail.

#### Adverse Effects and Toxicity
The primary reason Dehydroemetine is rarely used is its profound toxicity. Patients receiving this medication require strict bed rest and continuous cardiovascular monitoring.

| System Affected | Specific Adverse Effects |
| :--- | :--- |
| **Cardiovascular (Dose-limiting)** | Severe Cardiotoxicity manifesting as [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]] and [[Heart failure\|congestive heart failure]]. |
| **Neuromuscular / CNS** | Profound neuromuscular weakness and dizziness. |
| **Gastrointestinal** | Nausea (even when administered parenterally). |
| **Dermatological** | Cutaneous rash. |
| **Local Reactions** | Intense pain and tissue irritation at the site of injection. |

***

#### Mnemonic to Remember Dehydroemetine Toxicity
**"PANDA-C"**
*   **P**ain at the site of injection
*   **A**rrhythmias
*   **N**euromuscular weakness & **N**ausea
*   **D**izziness
*   **A**lternative agent only (due to toxicity)
*   **C**ongestive heart failure (Cardiotoxicity)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
