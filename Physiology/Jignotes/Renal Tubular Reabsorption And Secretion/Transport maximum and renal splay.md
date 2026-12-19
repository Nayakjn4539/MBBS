---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 336
---

# Transport maximum and renal splay

### Transport Maximum (Tm)

*(Note: While the provided sources highlight transport maximum, renal splay, and [[renal threshold]] as critical learning objectives and common examination topics, the specific numerical values and kinetic mechanisms described below are supplemented from outside medical knowledge to provide a complete and comprehensive answer.)*

**Definition:**
The transport maximum (Tm) is the maximum rate at which a specific solute can be actively reabsorbed or secreted by the renal tubules. 
* It occurs because the specific carrier proteins and [[Enzyme|enzymes]] involved in the [[secondary active transport]] of solutes become completely saturated.
* Once the filtered load of a substance exceeds its Tm, the excess amount cannot be reabsorbed and is consequently excreted in the urine.

**Glucose Transport Maximum (TmG):**
* Under normal physiological conditions, 100% of filtered [[glucose]] is reabsorbed in the [[proximal convoluted tubule]].
* This reabsorption is mediated by sodium-glucose cotransporters (specifically SGLT2 in the early proximal tubule and SGLT1 in the late proximal tubule).
* When plasma glucose levels become excessively high (such as in [[diabetes mellitus]]), the filtered load of glucose exceeds the available carrier proteins, leading to [[glycosuria]] (the presence of glucose in the urine).

---

### Renal Threshold

**Definition:**
The renal threshold is the specific plasma concentration of a solute at which it first begins to appear in the urine. 
* For glucose, the normal renal threshold is approximately **180 to 200 mg/dL**.
* Below this threshold, all filtered glucose is entirely reabsorbed. Above this threshold, glucose starts spilling into the urine because some nephrons have reached their individual transport capacities.

| Feature | Transport Maximum (Tm) | Renal Threshold |
| :--- | :--- | :--- |
| **What it measures** | The absolute maximum *rate* of tubular transport (reabsorption or secretion). | The *plasma concentration* at which urinary excretion first begins. |
| **Units of Measurement** | mg/min (Rate) | mg/dL (Concentration) |
| **Dependence** | Depends strictly on the total number of functioning carrier proteins in the nephrons. | Depends on both the transport maximum and the glomerular filtration rate (GFR). |

---

### Renal Splay

**Definition:**
Renal splay represents the gradual, rounded curve seen on a physiological graph plotting glucose reabsorption against plasma glucose concentration, rather than a sharp, abrupt angle at the saturation point. It represents the gap between the renal threshold (where glucose *first* appears in urine) and the absolute transport maximum (where *all* nephrons are fully saturated).

> [!warning] Diagram Alert
> Graph plotting plasma glucose concentration on the x-axis against glucose reabsorption and excretion on the y-axis, illustrating the concepts of transport maximum (TmG), renal threshold, and the rounded curve of renal splay

**Reasons for Renal Splay:**
The phenomenon of splay occurs due to two primary physiological reasons:

1. **Morphological Differences (Nephron Heterogeneity):** 
   Not all nephrons are anatomically identical. Some have shorter proximal tubules or fewer carrier proteins than others. The nephrons with fewer transporters reach their individual saturation points earlier, causing glucose to spill into the urine before the overall kidney reaches its absolute global Tm.
   
2. **Kinetic Differences (Enzyme Affinity):** 
   The carrier proteins do not have an infinite affinity for glucose. As the concentration of glucose approaches the Tm, the transporters are not operating at 100% efficiency simultaneously. Binding and unbinding kinetics cause some glucose molecules to "escape" reabsorption and pass into the urine just before complete saturation is achieved.

> **Mnemonic for Renal Splay:**
> Remember **SPLAY**:
> **S**aturation
> **P**oint
> **L**ags
> **A**mong
> **Y**our nephrons!
> *(This helps you quickly recall that nephron heterogeneity causes the saturation point to vary, creating a curve instead of a sharp angle).*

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
