---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1306
---

# Lapatinib

### Overview and Drug Classification
Lapatinib is a targeted antineoplastic agent classified under pathway-targeted therapies. It belongs to the class of small-molecule drugs that function as protein kinase inhibitors, specifically acting as a tyrosine kinase inhibitor [i]. These agents are designed to target specific molecular defects or overexpressed proteins that drive the progression and spread of [[Xeroderma Pigmentosum#Malignancies|malignancies]] [i].

### Mechanism of Action
To understand the action of Lapatinib, it is vital to understand the physiological and pathological role of transmembrane growth factor receptors in cancer:
*   **Normal Physiology:** In healthy states, extracellular binding of agonist ligands to transmembrane growth factor receptors causes receptor dimerization. This activates a C-terminal [[protein kinase]] domain, initiating intracellular signaling cascades that regulate cell proliferation, apoptosis, and metabolism [i].
*   **Pathology:** In certain cancers, altered signaling occurs due to the increased expression of receptors (like HER2), activating mutations in receptors (like EGFR), or the loss of inhibitory pathway components (like PTEN phosphatase) [i].
*   **Pharmacological Action:** Lapatinib specifically targets and inhibits the intracellular kinase domains of both the Epidermal Growth Factor Receptor (EGFR / HER1) and HER2 (Human Epidermal Growth Factor Receptor 2) [i]. By blocking these kinases, Lapatinib arrests the downstream signaling pathways responsible for cancer cell proliferation and survival [i].

> [!warning] Diagram Alert
> Flowchart illustrating the transmembrane EGFR and HER2 receptors with Lapatinib binding to their intracellular kinase domains, successfully blocking downstream signaling cascades related to cell proliferation and metastasis

### Clinical Indications and Place in Therapy
The primary clinical application of Lapatinib is in the management of specific subsets of [[breast cancer]] [i]. 

**Treatment Algorithm for Breast Cancer:**
1.  **First-Line Therapy:** For initial presentation of HER2-positive breast cancer, [[Trastuzumab]] (a monoclonal antibody targeting HER2) is considered the drug of choice (DOC) [i].
2.  **Post-Menopausal Therapy:** Depending on the receptor status, [[aromatase inhibitors]] may be used in post-menopausal women [i].
3.  **Relapse Therapy:** Lapatinib is specifically indicated for the treatment of **relapsed breast cancer** [i]. It serves as a crucial salvage therapy when disease progression occurs despite initial treatments like trastuzumab [i].

| Drug Feature | Details |
| :--- | :--- |
| **Drug Class** | Tyrosine kinase inhibitor / Small-molecule drug |
| **Primary Targets** | EGFR (HER1) and HER2 |
| **Target Location** | Intracellular kinase domain |
| **Primary Indication** | Relapsed breast cancer |

### Mnemonic for Recall
To remember the specific place in therapy for Lapatinib:
*   **"LAPatinib is for when Breast Cancer does another LAP"**
    *   **LAP**: Reminds you it is used when the cancer returns for another "lap" (i.e., **relapsed breast cancer**) after failing the first-line drug, trastuzumab.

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
