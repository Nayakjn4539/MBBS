---
status: pending
tags: []
subject: Pharmacology
topic: Leukotrienes
up: 149
---

# Biosynthesis of Leukotrienes

Leukotrienes are potent lipid mediators synthesized from [[arachidonic acid]] primarily via the [[lipoxygenase pathway]]. The synthesis of these autacoids occurs predominantly in the [[Anantomical development of lungs\|lungs]], [[Functions of Blood\|white blood cells]] (such as [[Neutrophil Structure and Function|eosinophils]], mast cells, [[basophils]], and [[macrophages]]), and [[platelets]]. 

#### Key Enzymes and Proteins
*   **5-lipoxygenase (5-LOX)**: The primary cytosolic enzyme responsible for initiating the pathway.
*   **Five-Lipoxygenase Activating Protein (FLAP)**: A membrane-associated transfer protein essential for the synthesis of leukotrienes.

#### Steps of Biosynthesis
1.  **Cellular Activation and Translocation**: Upon cellular activation, the cytosolic 5-lipoxygenase enzyme translocates to the nuclear membrane. 
2.  **Association with FLAP**: At the nuclear membrane, 5-lipoxygenase physically associates with FLAP. 
3.  **Oxygenation of Arachidonic Acid**: FLAP presents arachidonic acid to 5-lipoxygenase, which then incorporates a hydroperoxy group at the C5 position. This reaction forms the intermediate 5-hydroperoxytetraenoic acid (5-HPETE).
4.  **Formation of the Unstable Precursor**: 5-HPETE is rapidly converted by the same enzyme into the highly unstable epoxide intermediate, [[Leukotrienes|Leukotriene A4]] (LTA4).
5.  **Divergent Product Formation**: LTA4 serves as the branch point for two distinct metabolic pathways:
    *   *Path A (Enzymatic Hydration)*: LTA4 is converted by LTA4 hydrolase into Leukotriene B4 (LTB4).
    *   *Path B (Glutathione Conjugation)*: Utilizing a separate enzymatic pathway, LTA4 is conjugated with [[glutathione]] to form Leukotriene C4 (LTC4). Subsequent cleavage of amino acids forms the other cysteinyl leukotrienes, namely Leukotriene D4 (LTD4), Leukotriene E4 (LTE4), and ultimately LTF4.

> [!warning] Diagram Alert
> flowchart showing the biosynthesis of leukotrienes via the lipoxygenase pathway detailing the conversion of arachidonic acid to 5-hpete then to lta4 branching into ltb4 and cysteinyl leukotrienes

#### Major Leukotrienes and Their Clinical Significance

| Leukotriene | Class / Pathophysiological Role |
| :--- | :--- |
| **LTB4** | Acts as a potent chemotactic factor and activator for neutrophils and macrophages. |
| **LTC4**, **LTD4**, **LTE4** | Known collectively as the cysteinyl leukotrienes. These constitute the slow-reacting substance of anaphylaxis (SRS-A) originally described in severe allergic reactions. They act as powerful bronchoconstrictors and agents that increase vascular permeability. |

#### Mnemonic for Leukotriene Functions
To remember the products of the LOX pathway and their respective functions, remember the **B** and **CDE** rule:
*   **B** for **B**ugs & **B**lood cells: LTB4 recruits neutrophils (chemotaxis).
*   **C, D, E** for **C**onstriction, **D**yspnea, and **E**dema: LTC4, LTD4, and LTE4 cause intense bronchoconstriction and increased vascular permeability.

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
