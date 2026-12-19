---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1239
---

# Thiotepa

### Classification and Overview

**Thiotepa** is a classical antineoplastic agent used in the treatment of various malignancies. It belongs to the broader class of **[[alkylating agents]]**, which are foundational drugs in cancer chemotherapy.

| Feature | Description |
| :--- | :--- |
| **Broad Category** | Anticancer drugs / Cytotoxic agents |
| **Major Class** | Alkylating agents |
| **Specific Subclass** | Ethyleneimines and Methylmelamines |
| **Primary Target** | Cellular [[DNA]] |

### Mechanism of Action

The biological effects of Thiotepa are primarily driven by its ability to interfere with cellular replication at the molecular level. 

*   **DNA Alkylation:** As an alkylating agent, it transfers alkyl groups to cellular macromolecules, primarily targeting the DNA of rapidly dividing [[Molecualr Basis of Cancer|cancer cells]].
*   **Intrastrand Cross-linking:** The specific, main mechanism of action involves the formation of covalent bonds with [[Nucleic Acids|nucleic acid]] bases, leading to **intrastrand cross-linking** of the DNA double helix. 
*   **Cytotoxicity:** This structural cross-linking physically prevents DNA separation, halting [[DNA Replication|DNA synthesis]] and [[Cell life cycle\|cell division]], which ultimately triggers [[apoptosis]] (programmed cell death) in the affected malignant cells. 

> [!warning] Diagram Alert
> Flowchart illustrating the alkylation of DNA bases by ethyleneimines, leading to intrastrand cross-linking, inhibition of DNA synthesis, and subsequent apoptosis of the cancer cell

### Adverse Effects and Toxicities

Because Thiotepa attacks the fundamental replication machinery of cells, it affects both malignant and healthy proliferating cells, leading to severe adverse effects typical of its class.

*   **Myelosuppression:** Like most alkylating agents, the disruption of rapidly dividing cells heavily impacts the bone marrow, leading to reduced blood cell counts. 
*   **Mutagenicity and Carcinogenicity:** All alkylating agents are inherently mutagenic and carcinogenic. 
*   **Secondary Malignancies:** A major long-term risk of utilizing DNA-damaging agents like Thiotepa is the potential development of secondary cancers, most notably acute leukemia, occurring years after the original therapy. 

### Mnemonic for Thiotepa

To easily remember the core pharmacological properties of this drug, use the acronym **T-H-I-O-T-E-P-A**:

*   **T** - **T**argets cellular DNA
*   **H** - **H**ematological toxicity (myelosuppression)
*   **I** - **I**ntrastrand cross-linking (primary mechanism)
*   **O** - **O**ncology medication 
*   **T** - **T**eratogenic and carcinogenic
*   **E** - **E**thyleneimine subclass
*   **P** - **P**romotes secondary malignancies (e.g., acute leukemia)
*   **A** - **A**lkylating agent

*(Note: Information regarding specific clinical indications and therapeutic regimens for Thiotepaâ€”such as its use in bladder cancer, ovarian cancer, or conditioning regimens for hematopoietic stem cell transplantationâ€”is not detailed in the provided sources and should be independently verified for clinical application.)*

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
