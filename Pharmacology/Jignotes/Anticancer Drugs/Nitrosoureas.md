---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1242
---

# Nitrosoureas

Nitrosoureas are a specialized subclass of [[alkylating agents]] utilized extensively in cancer chemotherapy. Due to their unique biochemical and physical properties, they hold a highly specific and important place in the targeted treatment of central nervous system malignancies and select endocrine tumors.

#### Mechanism of Action
*   **DNA Alkylation and Cross-linking:** They act as bifunctional alkylating agents that cause **intrastrand cross-linking** of [[DNA]]. This mechanism disrupts DNA function, arrests cell replication, and ultimately leads to [[apoptosis]].
*   **Dual Action:** During breakdown, they generate both alkylating moieties and carbamylating moieties. Both contribute significantly to their cytotoxic effects and clinical side effect profile.
*   **Cell-Cycle Phase:** Like most conventional alkylating agents, they are cell cycle-nonspecific, meaning they can eradicate both resting and actively dividing tumor cells.

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of Nitrosoureas into active alkylating and carbamylating moieties inside the cell, ultimately leading to DNA cross-linking and cell death

#### Pharmacokinetics and Core Properties
*   **High Lipid Solubility:** The most defining physical trait of nitrosoureas is that they are profoundly lipophilic.
*   **CNS Penetration:** Because of their high lipid solubility, they rapidly and readily cross the Blood-Brain Barrier (BBB) and penetrate the [[cerebrospinal fluid]] (CSF).
*   **Metabolism:** They undergo extensive hepatic metabolism to form active metabolites that carry out the antitumor activity. 

#### Clinically Important Nitrosoureas

| Drug Name | Route of Administration | Key Features & Specific Indications |
| :--- | :--- | :--- |
| **[[Carmustine]] (BCNU)** | Intravenous (IV) | Administered every 6 weeks. It has strong vesicant properties and can cause severe vascular damage during injection. Primarily used for malignant gliomas and [[Lymphoma\|lymphomas]]. |
| **[[Lomustine]] (CCNU)** | Oral | Administered every 6 weeks. Used mainly for brain tumors and [[Hodgkin lymphoma]]. |
| **Semustine (Methyl-CCNU)** | Oral | Used similarly to other agents but is highly associated with long-term, irreversible [[Acute renal failure\|renal failure]]. |
| **Streptozocin** | Intravenous (IV) | **Unique exception:** Does *not* cause severe myelosuppression. It has a high affinity for pancreatic beta cells. Exclusively used for malignant pancreatic insulinoma and [[Neuroendocrine Neoplasms#Carcinoid Tumors\|carcinoid tumors]]. |

#### Therapeutic Indications
*   **Brain Tumors:** The primary indication for Carmustine and Lomustine due to their BBB penetrability (e.g., malignant gliomas, astrocytomas, glioblastoma multiforme).
*   **Meningeal Leukaemias:** Highly effective for leukemic infiltrates in the CNS.
*   **Lymphomas:** Utilized as components of salvage or combination regimens for Hodgkin lymphoma and [[non-Hodgkin lymphoma]].
*   **Endocrine Tumors:** Streptozocin is utilized specifically for islet cell carcinomas (e.g., malignant pancreatic insulinoma).

#### Adverse Effects & Toxicities
1.  **Delayed Myelosuppression:** Unlike most conventional [[nitrogen mustards]], nitrosoureas cause profound and *characteristically delayed* bone marrow depression. The cell nadir and recovery take approximately **4 to 6 weeks** after a single dose. *(Exception: Streptozocin spares the bone marrow).*
2.  **Nephrotoxicity:** Long-term treatment frequently results in cumulative renal damage and renal failure, particularly noted with Semustine and Streptozocin.
3.  **Gastrointestinal Toxicity:** Severe, acute nausea and vomiting are very common.
4.  **Pulmonary Toxicity:** Delayed visceral fibrosis, primarily presenting as pulmonary fibrosis, can occur and is dose-dependent.
5.  **Carcinogenesis and [[Mutagenesis]]:** They are highly mutagenic and carcinogenic, significantly increasing the lifetime risk of secondary malignancies such as acute leukemia.
6.  **Neurotoxicity:** Central nervous system adverse effects such as [[Urea Cycle|encephalopathy]], dizziness, or ataxia can occur, especially at high doses.

> **Mnemonic for Nitrosoureas Pharmacology: "LIPID"**
> **L** - **Lomustine** & **Carmustine** are the key drugs
> **I** - **[[Insulinoma]]** is uniquely treated by **Streptozocin**
> **P** - **Profound & Prolonged** **myelosuppression** (Delayed 4-6 weeks)
> **I** - **Intrastrand cross-linking** of **DNA**
> **D** - **Diffuse CNS penetration** (Highly lipophilic, easily crosses the **blood-brain barrier**)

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
