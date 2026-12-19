---
status: pending
tags: []
subject: Physiology
topic: Transport Of Gases In Blood
up: 550
---
# Respiratory Exchange Ratio

### Definition and Formula
The Respiratory Exchange Ratio (RER) is defined as the ratio of the output of carbon dioxide ($CO_2$) by the lungs divided by the uptake of oxygen ($O_2$) during the same period. 

*   **Formula:** $RER = \frac{VCO_2}{VO_2}$ 
    *   $VCO_2$ = Volume of carbon dioxide eliminated per minute.
    *   $VO_2$ = Volume of oxygen consumed per minute.

> [!warning] Diagram Alert
> Formula and flowchart showing the measurement of VCO2 and VO2 at the mouth to calculate the Respiratory Exchange Ratio

### Relationship with Respiratory Quotient (RQ)
While the Respiratory Exchange Ratio is measured via pulmonary gas exchange at the mouth, the Respiratory Quotient (RQ) reflects the actual ratio of $CO_2$ produced to $O_2$ consumed at the cellular level during metabolic reactions. 
*   **Steady State:** During a steady-state period of 1 hour or more, the Respiratory Exchange Ratio exactly equals the average Respiratory Quotient of the metabolic reactions occurring throughout the body.

### Clinical and Metabolic Significance
The RER/RQ value is a highly useful clinical indicator of the specific macronutrients being oxidized by the tissues for energy. Since we generally ignore the normally small amount of [[Metabolic Changes During Lactation#Protein Metabolism|protein metabolism]], the RER closely traces the balance between [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]] and fat metabolism.

| RER / RQ Value | Predominant Metabolic Fuel | Physiologic Basis |
| :--- | :--- | :--- |
| **1.0** | [[Carbohydrates]] | The body is metabolizing carbohydrates almost exclusively. Carbohydrate molecules inherently contain equimolar amounts of carbon and oxygen, meaning for every molecule of $O_2$ consumed during cellular respiration, exactly one molecule of $CO_2$ is produced. |
| **0.70** | [[Fats]] | The body is metabolizing mostly fats, to the exclusion of carbohydrates and proteins. [[Fatty acids]] contain much less oxygen relative to carbon in their structure, thus requiring more $O_2$ consumption from the blood for complete oxidation. |
| **0.70 - 1.0** | Mixed Substrates | Describes the approximate ratios of carbohydrate metabolism to fat metabolism working simultaneously in the body. |

**Mnemonic to remember RER fuel values:**
*   ***"Carbs are 1derful (1.0), Fats are lucky 7 (0.70)"***

### Factors Influencing RER
Though RER normally equals RQ, transient physiological events can cause RER to fluctuate independently of cellular metabolism:
*   **Hyperventilation:** Blowing off excess $CO_2$ increases $VCO_2$ without changing $VO_2$, temporarily driving the RER *above* 1.0.
*   **Intense Exercise:** Lactic acid buildup is buffered by bicarbonate, generating extra non-metabolic $CO_2$ that is exhaled by the lungs, temporarily pushing RER > 1.0. 
*   **Hypoventilation:** Retaining $CO_2$ decreases pulmonary $VCO_2$, temporarily driving RER *below* 0.70.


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
