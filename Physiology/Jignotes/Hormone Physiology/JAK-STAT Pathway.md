---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 828
---

# JAK-STAT Pathway

### JAK-STAT Pathway in Hormone Physiology

The JAK-STAT pathway is a rapid and direct intracellular signaling cascade utilized by specific hormones and cytokines. Unlike classic [[receptor tyrosine kinases]] (like the insulin receptor), the receptors utilizing this pathway lack intrinsic enzymatic activity. Instead, they rely on non-covalently associated cytoplasmic tyrosine kinases to transmit the signal from the [[cell membrane]] to the [[nucleus]].

#### Key Components of the Pathway

| Component | Description | Function |
| :--- | :--- | :--- |
| **Hormone Receptor** | A member of the cytokine receptor family (e.g., growth hormone receptor, leptin receptor). | Binds the extracellular [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormone]], inducing a conformational change or dimerization. |
| **Janus Kinase (JAK)** | A family of intracellular, non-receptor tyrosine kinases (most notably JAK2). | Associates with the intracellular domain of the receptor; phosphorylates target proteins. |
| **STAT proteins** | **S**ignal **T**ransducer and **A**ctivator of **T**ranscription (e.g., STAT1, STAT3, STAT5). | Cytoplasmic proteins that, once phosphorylated, translocate to the nucleus to act as [[Cellular Activation#Transcription Factors\|transcription factors]]. |

#### Sequence of Events (Mechanism of Action)

1. **Hormone Binding and Receptor Dimerization:** The specific hormone binds to the extracellular domain of its target receptor. This binding induces **dimerization** (joining of two receptor subunits) or a major conformational change in the receptor.
2. **Activation of JAK:** Receptor dimerization brings the associated JAK2 molecules into close proximity, allowing them to undergo **autophosphorylation** (they phosphorylate and activate each other).
3. **Receptor Phosphorylation:** The highly active JAK2 then phosphorylates specific tyrosine residues on the intracellular tail of the hormone receptor. 
4. **Recruitment of STATs:** These newly formed phosphotyrosine residues act as docking sites for inactive STAT proteins floating in the [[cytoplasm]].
5. **Phosphorylation of STATs:** Once bound to the receptor, the STAT proteins are phosphorylated by the adjacent JAK2 kinase.
6. **STAT Dimerization:** Phosphorylated STAT proteins detach from the receptor and bind to one another, forming active **STAT dimers**.
7. **Nuclear Translocation and Gene Expression:** The STAT dimers translocate across the nuclear membrane into the nucleus. They bind to specific DNA response elements (such as the *Sis-induced element* [SIE] or *interferon Î³-activated response elements* [GLE-1, GLE-2]) to stimulate or repress gene transcription.
8. **Protein Synthesis:** The transcription of target genes leads to the synthesis of new proteins that carry out the physiological response of the cell.

> [!warning] Diagram Alert
> Flowchart illustrating hormone binding to a cytokine receptor, subsequent receptor dimerization, JAK2 activation and autophosphorylation, recruitment and phosphorylation of STAT proteins, STAT dimerization, and final nuclear translocation for DNA transcription

#### Associated Signaling Pathways
Activation of JAK2 by the dimerized receptor does not solely activate STATs. It can also trigger other crucial intracellular enzyme cascades:
*   **Mitogen-activated protein kinase (MAPK) pathway:** Involved in cell growth and proliferation.
*   **[[Insulin|Phosphatidylinositol 3-kinase]] (PI3K) pathway:** Involved in cellular metabolism and survival.
*   **Phospholipase C (PLC) pathway:** Activated in some receptors (like the growth hormone receptor), leading to increases in intracellular [[calcium]].

#### Hormones Utilizing the JAK-STAT Pathway

| Hormone | Primary Source | Major Physiological Role |
| :--- | :--- | :--- |
| **[[Growth Hormone]] (GH)** | [[Somatotropes]] of the Anterior Pituitary | Promotes linear bone growth, protein synthesis, and lipid mobilization. |
| **[[Prolactin]] (PRL)** | [[Lactotropes]] of the Anterior Pituitary | Stimulates milk production in the mammary glands. |
| **[[Erythropoietin]] (EPO)** | Kidneys (fibroblasts in the renal interstitium) | Stimulates [[erythropoiesis]] (red blood cell production) in the bone marrow. |
| **[[Leptin]]** | Adipocytes (fat cells) | Acts on the [[Adrenal Gland\|hypothalamus]] to regulate appetite, energy expenditure, and [[energy balance]]. |

*Mnemonic to remember major hormones using the JAK-STAT pathway:*
**"PEG Leg"**
*   **P** = Prolactin
*   **E** = Erythropoietin
*   **G** = Growth Hormone
*   **L** = Leptin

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
