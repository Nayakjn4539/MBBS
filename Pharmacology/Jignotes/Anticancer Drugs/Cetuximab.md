---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1304
---

# Cetuximab

### Drug Classification and Overview
Cetuximab is a prominent anticancer drug classified as a targeted therapy agent. Specifically, it is a chimeric human/mouse IgG1 monoclonal antibody. 
*   **Nomenclature rule:** The suffix "*-ximab*" designates it as a chimeric monoclonal antibody, integrating both human and murine genetic components.
*   **Target:** It is an Epidermal Growth Factor Receptor (EGFR) inhibitor designed for intravenous administration.

### Mechanism of Action
The efficacy of Cetuximab is rooted in its ability to block specific signaling pathways essential for cancer cell proliferation and survival:
1.  **Target Binding:** Cetuximab selectively binds to the extracellular domain of the Epidermal Growth Factor Receptor (EGFR, also known as HER1).
2.  **Receptor Blockade:** By binding to this receptor, it competitively inhibits the binding of endogenous ligands like Epidermal Growth Factor (EGF).
3.  **Downstream Inhibition:** This blockade prevents receptor dimerization and subsequent autophosphorylation, effectively turning off the downstream intracellular kinase signaling cascades (e.g., the RAS/MAPK pathway).
4.  **Cellular Effects:** The ultimate result is the inhibition of tumor cell growth, the induction of [[apoptosis]] (programmed cell death), and a decrease in [[angiogenesis]] and [[metastasis]].

> [!warning] Diagram Alert
> Flowchart demonstrating Cetuximab binding to the extracellular domain of EGFR on a cancer cell membrane, preventing EGF ligand binding, and the subsequent halt of intracellular downstream signaling cascades leading to growth arrest and apoptosis

### Therapeutic Indications
Cetuximab is utilized in specific oncological settings where EGFR overexpression plays a key role in tumor progression.

| Indication | Clinical Context |
| :--- | :--- |
| **Metastatic Colorectal Cancer** | Administered in combination with [[Chemotherapy of Multi-bacillary Leprosy\|chemotherapy]]. **Crucial requirement:** The tumor must express wild-type KRAS. Tumors with a mutant KRAS gene do not respond to Cetuximab because the downstream signaling pathway remains continuously activated regardless of receptor blockade. |
| **Head and Neck Squamous Cell Carcinoma (HNSCC)** | Used in combination with [[radiation therapy]] or the chemotherapeutic agent [[cisplatin]] to enhance tumor cell destruction. |

### Adverse Effects
As a targeted biologic therapy, Cetuximab avoids many of the traditional side effects of conventional cytotoxic chemotherapy, but it carries a unique toxicity profile.

*   **Dermatological Toxicity:** Severe acneiform skin rash is the hallmark adverse effect of EGFR inhibitors. Interestingly, the development and severity of this rash often correlate with a better clinical response to the drug.
*   **Infusion Reactions:** Because it contains murine protein components (a chimeric antibody), infusion-related hypersensitivity reactions (including [[anaphylaxis]], [[fever]], and chills) can occur, usually during the first administration.
*   **Electrolyte Imbalances:** [[Hypomagnesemia]] is a significant side effect due to the role of EGFR in renal magnesium reabsorption.
*   **Gastrointestinal and Systemic:** Stomatitis, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and generalized fatigue can also be observed. 

### Mnemonic for Cetuximab

To easily remember the key facts about Cetuximab, use the acronym **CETUX**:

*   **C**olorectal cancer (must have wild-type KRAS!) & **C**arcinoma of Head/Neck
*   **E**GFR inhibitor
*   **T**hick rash (Acneiform skin rash)
*   **U**ncomfortable infusion reactions (Chimeric antibody)
*   **X**-tremely low Magnesium (Hypomagnesemia)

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
