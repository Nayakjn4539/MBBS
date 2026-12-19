---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1260
---

# 6-Thioguanine

### Classification
6-Thioguanine (also known as thioguanine or tioguanine) belongs to the class of anticancer drugs known as [[antimetabolites]], specifically functioning as [[purine antagonists]].

### Mechanism of Action
6-Thioguanine acts primarily during the S-phase of the cell cycle, targeting the replication machinery of rapidly dividing cancer cells. 
*   **Inhibition of Synthesis:** It inhibits the *de novo* purine ring biosynthesis.
*   **Metabolic Blockade:** It halts essential nucleotide interconversions within the cell.
*   **DNA Disruption:** The drug and its active metabolites are incorporated into DNA and RNA, ultimately leading to the inhibition of [[DNA Replication|DNA synthesis]] and subsequent [[apoptosis]] of the neoplastic cells.

> [!warning] Diagram Alert
> Flowchart illustrating the de novo purine synthesis pathway and the exact sites where 6-Thioguanine and 6-Mercaptopurine block nucleotide interconversions and DNA synthesis

### Pharmacogenomics and Metabolism
The metabolism of thioguanine is heavily dependent on specific host enzymes. Pharmacogenetic testing is highly recommended before initiating therapy due to severe, potentially fatal drug toxicities associated with genetic polymorphisms.

*   **Thiopurine methyltransferase (TPMT):** TPMT is a key enzyme responsible for the inactivation of thiopurine drugs like thioguanine, mercaptopurine, and [[azathioprine]]. 
    *   Patients who are poor metabolizers due to *TPMT* gene mutations accumulate toxic levels of the drug, leading to severe and rapid bone marrow suppression.
*   **NUDT15 Polymorphism:** Variants in the *NUDT15* gene also severely compromise the tolerability of thioguanine. 
    *   NUDT15-related thiopurine toxicity is notably more common in patients of Asian ancestry, who often possess these specific genetic variants despite having normal TPMT activity.
*   **Clinical Implications:** Variations in *TPMT* and *NUDT15* directly govern drug efficacy, acute toxicity profiles, and the long-term risk of developing second cancers.

### Adverse Effects
The adverse effect profile of 6-Thioguanine is largely related to its cytotoxic effects on rapidly dividing normal host cells and its unique metabolic pathways.

| System | Adverse Effect | Description / Comments |
| :--- | :--- | :--- |
| **Hematologic** | Bone marrow suppression | The most critical dose-limiting toxicity; presents as [[neutropenia]], [[Drug Induced Thrombocytopenia\|thrombocytopenia]], and [[Definition and Classification of Anemia\|anemia]]. Heavily dependent on TPMT and NUDT15 status. |
| **Gastrointestinal** | Gastrointestinal toxicity | Can cause mucosal damage, leading to nausea, vomiting, and stomatitis. |
| **Oncologic** | Secondary malignancies | Prolonged use is associated with a risk of developing second cancers. |

### Mnemonic
**6-TG** stands for **T**hiopurine **G**enetics!
*   **T**argets **G**uanine (Inhibits purine ring biosynthesis and DNA synthesis).
*   **T**est **G**enes (Always check *TPMT* and *NUDT15* variants to avoid severe toxicity).
*   **T**oxic to **G**ranulocytes (Causes profound bone marrow suppression).

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
