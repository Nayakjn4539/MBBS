---
status: pending
tags: []
subject: Physiology
topic: Breast Development And Lactation
up: 1077
---

# Galactokinesis

### Galactokinesis (Milk Ejection)

Galactokinesis is the physiological process of milk expulsion or ejection from the mammary gland. It is the third key stage in the lactation process, following [[mammogenesis]] (breast development) and [[lactogenesis]] (milk synthesis).

#### The Milk Ejection Reflex (Let-Down Reflex)
Galactokinesis is driven by a classic neuroendocrine reflex (often called the [[milk ejection reflex]] or let-down reflex). It requires an intact neuronal afferent pathway and an endocrine efferent pathway.

*   **Stimulus:** 
    *   **Physical:** Suckling by the infant stimulates somatic [[mechanoreceptors]] located in the nipple and areola.
    *   **Psychological:** Higher brain centers can also trigger the reflex in response to the **sound of a child's cry**, thoughts of the baby, or visual cues.
*   **Afferent Pathway:** 
    *   Sensory impulses travel from the nipple via ascending sensory nerve fibers in the spinal cord to the brain.
*   **Integrating Center:** 
    *   The signals reach the Adrenal Gland, specifically targeting the paraventricular nucleus and supraoptic nucleus.
*   **Efferent Pathway:** 
    *   The hypothalamus triggers the release of the peptide hormone [[oxytocin]] from nerve terminals located in the posterior pituitary gland.
    *   Oxytocin is secreted into the systemic circulation and transported to the breast.
*   **Effector Organ & Response:** 
    *   Oxytocin binds to specific receptors on the myoepithelial cells.
    *   These stellate, smooth muscle-like myoepithelial cells surround the mammary alveoli and lactiferous ducts.
    *   Their contraction acts to squeeze the [[alveoli]], increasing pressure and actively forcing the milk into the larger lactiferous ducts and lactiferous sinuses, leading to milk ejection through the nipple pores.

> [!warning] Diagram Alert
> Flowchart of the Neuroendocrine Milk Ejection Reflex showing the physical stimulus of suckling, afferent sensory pathways to the hypothalamus, and the efferent release of oxytocin acting on myoepithelial cells

#### Key Hormones and Structures in Galactokinesis
| Component | Function / Characteristics |
| :--- | :--- |
| **Oxytocin** | The primary hormone responsible for galactokinesis. Causes high-frequency discharge and contraction of smooth muscle-like cells. |
| **Myoepithelial Cells** | Specialized contractile cells surrounding the alveoli and ducts of the mammary gland. Target for oxytocin. |
| **Hypothalamus** | Processes sensory input from suckling and orchestrates the release of oxytocin. Simultaneously inhibits [[prolactin-inhibiting hormone]] (PIH) to maintain milk synthesis ([[galactopoiesis]]). |
| **Posterior Pituitary** | Storage and release site for oxytocin produced by the hypothalamus. |
| **Higher Brain Centers** | Can stimulate or inhibit the let-down reflex. Stress and anxiety can inhibit the reflex, while the cry of a baby can stimulate it. |

#### Easy-to-Remember Mnemonic
To remember the sequence of the Milk Ejection Reflex, use **S.H.O.M.E.**
*   **S** – **Suckling** (stimulates mechanoreceptors)
*   **H** – **Hypothalamus** (receives the sensory signal)
*   **O** – **Oxytocin** (released from the posterior pituitary)
*   **M** – **Myoepithelial cells** (contract around the alveoli)
*   **E** – **Ejection** (milk is forced into the lactiferous ducts and out)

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
