---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 861
---

# Neurophysins

### **Neurophysins: Overview**
Neurophysins are carrier polypeptides tightly associated with the [[posterior pituitary hormones]] ([[oxytocin]] and [[Antidiuretic Hormone|vasopressin]]/antidiuretic hormone). Originally thought to be separate binding proteins, they are now known to be integral structural parts of the large precursor molecules from which these hormones are synthesized. 

> [!warning] Diagram Alert
> flowchart showing the synthesis of preprohormones in the hypothalamus, their transport down the infundibular stalk, cleavage, and storage in Herring bodies within the posterior pituitary

### **Types of Neurophysins**
There are two distinct forms of these carrier proteins, each specifically paired with a specific hormone:

| Feature | Neurophysin I | Neurophysin II |
| :--- | :--- | :--- |
| **Associated Hormone** | Oxytocin | Vasopressin (Antidiuretic hormone or [[Antidiuretic Hormone\|ADH]]) |
| **Precursor Molecule** | Prepro-oxyphysin | Prepropressophysin |
| **Precursor Structure** | Signal peptide + Oxytocin + Neurophysin I | Signal peptide + Vasopressin + Neurophysin II + Glycopeptide |

> **Mnemonic:**
> **O**ne is for **O**xytocin (Neurophysin I matches with Oxytocin). 

### **Synthesis, Transport, and Storage**
The formation and processing of neurophysins strictly follow the secretory pathway of their associated hormones, as they share the same precursor:

1. **Synthesis:** Translation occurs in the [[ribosomes]] of magnocellular neurons whose cell bodies are located in the supraoptic nucleus and paraventricular nucleus of the Adrenal Gland. They are initially synthesized as large preprohormones.
2. **Processing:** The leader sequence (signal peptide) is removed within the [[endoplasmic reticulum]], forming the prohormone.
3. **Packaging:** The prohormone is packaged into secretory granules within the [[Golgi apparatus]].
4. **Axonal Transport:** The granules travel down the axons via fast axoplasmic transport (an ATP-dependent process) through the hypothalamohypophysial tract along the infundibular stalk.
5. **Cleavage:** During axonal transit, proteolytic enzymes cleave the precursor molecule. The mature secretory granules arrive at the nerve terminals containing the free active hormone and the free neurophysin (plus a glycopeptide in the case of vasopressin).
6. **Storage:** These granules accumulate and are stored in the bulbous nerve endings of the posterior pituitary ([[neurohypophysis]]). These swollen, granule-filled terminal expansions are readily visible under light microscopy and are termed [[Herring bodies]].

### **Secretion and Physiological Significance**
* **Co-secretion:** Upon receiving a neural stimulus, action potentials reach the nerve endings, triggering Ca2+-dependent [[exocytosis]]. The active hormone and its corresponding neurophysin are secreted into the general circulation in **equimolar amounts**.
* **Functional Role:** While the active hormones (oxytocin and vasopressin) exert profound peripheral effects, the exact physiological function of the circulating neurophysins after cleavage remains largely unknown. Their primary recognized role is acting as an essential carrier protein during the intracellular packaging and axonal transport of the hormone, ensuring proper folding and preventing premature diffusion out of the axons.
* **Clinical Relevance:** Because they are co-secreted in equimolar amounts, circulating levels of neurophysins can sometimes be used as surrogate laboratory markers to estimate the secretory rate of posterior pituitary hormones. Genetic defects affecting the synthesis of Neurophysin II can lead to improper packaging and loss of ADH, resulting in familial forms of Central Diabetes Insipidus.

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
