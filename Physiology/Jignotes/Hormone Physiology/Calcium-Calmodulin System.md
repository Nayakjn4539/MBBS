---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 826
---

# Calcium-Calmodulin System

The Calcium-Calmodulin System is a vital Second messenger system utilized by various hormones to mediate their intracellular effects. In this pathway, the hormone acts as the first messenger, while [[Calcium]] and [[Calmodulin]] work together to translate the extracellular signal into a specific physiological response. 

> [!warning] Diagram Alert
> Flowchart illustrating the membrane phospholipid-phospholipase signaling cascade, showing Gq protein activation, PIP2 cleavage into IP3 and DAG, Calcium release, and formation of the Calcium-Calmodulin complex

#### Mechanism of Action (Signal Transduction Pathway)
The cascade of events in the Phospholipid-phospholipase C pathway leads to the activation of the Calcium-Calmodulin System. The steps are as follows:

1. **Hormone Binding:** The hormone binds to a specific [[G Proteins|G-protein coupled receptor]] (GPCR) on the cell membrane, specifically associated with a Gq protein.
2. **Enzyme Activation:** The activated Gq protein stimulates the membrane-bound enzyme Phospholipase C (PLC).
3. **Phospholipid Cleavage:** PLC hydrolyzes a specific cell membrane phospholipid, Phosphatidylinositol 4,5-bisphosphate (PIP2), yielding two crucial intracellular second messengers:
   *   **Inositol triphosphate (IP3):** A water-soluble molecule that diffuses into the cytoplasm.
   *   **Diacylglycerol (DAG):** A lipid-soluble molecule that remains in the cell membrane (and typically activates Protein kinase C).
4. **Calcium Release:** IP3 travels to the [[Endoplasmic reticulum]] (or Sarcoplasmic reticulum in muscle cells) and binds to IP3 receptors, causing them to open. This triggers a massive release of stored Calcium ions (Ca2+) into the cytosol.
5. **Complex Formation:** The free cytosolic Ca2+ binds to Calmodulin, a ubiquitous intracellular Calcium-binding protein. 
6. **Enzyme Activation:** The activated Calcium-Calmodulin complex binds to and activates various Calmodulin-dependent kinases (CaM kinases).
7. **Cellular Response:** These kinases phosphorylate specific target proteins and enzymes, altering their activity to produce the final cellular response (e.g., smooth muscle contraction, hormone secretion, or altered metabolism).

#### Properties of Calmodulin
*   **Structure:** Calmodulin is a highly conserved, small regulatory [[Protein|protein]] found in all eukaryotic cells.
*   **Binding Sites:** It contains four distinct calcium-binding domains. 
*   **Conformational Change:** The binding of 3 to 4 Calcium ions is typically required to induce the functional conformational change that allows the complex to interact with downstream target enzymes.
*   **Major Target in Muscle:** In Smooth muscle, the Calcium-Calmodulin complex specifically activates Myosin light-chain kinase (MLCK), which phosphorylates the myosin head, initiating Muscle contraction.

#### Hormones Utilizing the Calcium/IP3 Pathway
Several vital hormones rely on the Phospholipase C / Calcium-Calmodulin pathway to exert their effects on target tissues. 

| Hormone | Receptor Type | Major Physiological Action |
| :--- | :--- | :--- |
| **[[Gonadotropin-releasing hormone]] (GnRH)** | GnRH receptor | Stimulates release of FSH and LH from the anterior pituitary |
| **[[Oxytocin]]** | Oxytocin receptor | Causes Uterine contraction and milk ejection from the breast |
| **[[Antidiuretic hormone]] (ADH)** | V1 receptor | Promotes vascular [[Smooth muscle contraction]] (vasoconstriction) |
| **[[Thyrotropin-releasing hormone]] (TRH)** | TRH receptor | Stimulates release of TSH and prolactin from the anterior pituitary |
| **[[Histamine]]** | H1 receptor | Mediates allergic responses, bronchoconstriction |
| **[[Angiotensin\|Angiotensin II]]** | AT1 receptor | Causes vasoconstriction and stimulates aldosterone release |
| **[[Gastrin]] / [[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK)** | CCK-B / CCK-A receptors | Stimulates gastric acid secretion and gallbladder contraction |

#### ðŸ§  **Mnemonic for Hormones Using the IP3/Calcium Pathway**
To easily remember the major hormones that act via this pathway, use the mnemonic **"GOAT HAG"**:
*   **G** - GnRH
*   **O** - Oxytocin
*   **A** - ADH (V1 receptor)
*   **T** - TRH
*   **H** - Histamine (H1 receptor)
*   **A** - Angiotensin II
*   **G** - Gastrin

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
