---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 302
---

# Pasteur Effect

**Definition**
The Pasteur effect is defined as the inhibition of [[glycolysis]] by the presence of oxygen (aerobic conditions). 

**Discovery and Historical Context**
* It was discovered by [[Louis Pasteur]] over a century ago while he was studying [[Bacterial Metabolism|fermentation]] in [[yeast]].
* **Key Observation:** He noted that when anaerobic yeast cultures were suddenly exposed to air (introducing oxygen), their overall utilization of [[glucose]] decreased by nearly seven-fold.

**Biochemical Basis of the Pasteur Effect**
The core mechanism behind the Pasteur effect relies on the drastic difference in energy yield between aerobic and anaerobic metabolic pathways:
1. **Under Anaerobic Conditions:** Cells rely entirely on [[anaerobic glycolysis]] to meet their energy demands, yielding a net of only **2 [[Adenosine Triphosphate|ATP]]** per molecule of glucose. To maintain sufficient cellular energy, the rate of glycolysis must be incredibly high, resulting in massive glucose consumption and the accumulation of lactate.
2. **Under Aerobic Conditions:** The presence of oxygen allows the cell to completely oxidize glucose via the [[citric acid cycle]] and [[Oxidative Phosphorylation|oxidative phosphorylation]] (using the [[electron transport chain]]). This route is highly efficient, producing approximately **32 ATP** per glucose molecule.
3. **The Metabolic Shift:** Because [[aerobic metabolism]] produces exponentially more ATP, the cell requires significantly less glucose to satisfy its energy needs. The high intracellular levels of ATP and [[citrate]] generated aerobically act as powerful allosteric inhibitors of phosphofructokinase-1 (the rate-limiting enzyme of glycolysis), thereby suppressing the overall glycolytic rate.

**Comparison of Metabolic States**

| Metabolic State | Presence of Oxygen | Primary Energy Pathway | Energy Yield per Glucose | Rate of Glucose Utilization |
| :--- | :--- | :--- | :--- | :--- |
| **Anaerobic** | Absent | Anaerobic glycolysis | 2 ATP | Very High (increased up to 7-8x) |
| **Aerobic** | Present | Aerobic glycolysis + Citric acid cycle + Oxidative phosphorylation | ~32 ATP | Low / Normal |

> [!warning] Diagram Alert
> flowchart comparing glucose utilization rates and atp yield in aerobic versus anaerobic conditions to illustrate the pasteur effect

**Physiological and Clinical Significance: The Brain**
The Pasteur effect is a highly relevant physiological concept for human survival, particularly serving as a protective mechanism during sudden oxygen deprivation:
* **Protection against [[Hypoxia|Anoxia]]:** The brain has an obligatory requirement for glucose to function. The Pasteur effect acts as the brain's rapid defense mechanism against conditions of anoxia.
* **Rapid Compensation:** During anoxia, the lack of oxygen lifts the aerobic inhibition on glycolysis. Consequently, the rate of lactate production via glycolysis in the brain spikes dramatically, rising 5 to 8 times its normal rate within just one minute. 
* **Survival Value:** This sudden, massive acceleration of anaerobic glycolysis attempts to quickly compensate for the loss of aerobic ATP production, temporarily sustaining basic energy generation to protect brain cells from immediate energy failure and death.

*Mnemonic for rapid recall:*
**PASTEUR**: **P**resence of **A**erobic **S**tate **T**erminates **E**xcessive **U**tilization of sugar **R**apidly.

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
