---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 294
---

# Hexokinase

### Overview of Hexokinase in Carbohydrate Metabolism

Hexokinase is a critical regulatory enzyme that catalyzes the very first step of [[Glycolysis]] and other major [[glucose]] utilization pathways. By phosphorylating intracellular hexoses, it essentially traps them inside the cell, committing them to subsequent metabolic processes.

> [!warning] Diagram Alert
> biochemical reaction showing the conversion of glucose to glucose-6-phosphate by the enzyme hexokinase with ATP and magnesium as cofactors

### The Biochemical Reaction

The primary reaction catalyzed by Hexokinase is an energy-requiring, irreversible phosphorylation step:
*   **Substrate:** Glucose (or other hexoses)
*   **Product:** Glucose-6-Phosphate
*   **Phosphate Donor:** [[Adenosine Triphosphate|ATP]] (which is converted to [[Adenosine Diphosphate\|ADP]]).
*   **Cofactor:** [[Magnesium]] ions ($Mg^{2+}$) are strictly required because ATP reacts exclusively as an $Mg-ATP$ complex. 

### Key Properties and Kinetics

1.  **Tissue Distribution:** Hexokinase is ubiquitously distributed and present in almost all tissues of the body, functioning as a "housekeeping" enzyme. It is found in both fetal and adult liver. 
2.  **Substrate Specificity:** It is a relatively non-specific enzyme. While it has a strong preference for glucose, it can also readily phosphorylate other hexoses such as [[fructose]] and [[mannose]].
3.  **Enzyme Kinetics:**
    *   **Low Km:** It possesses a very low Michaelis constant ($K_m \approx 0.1$ mM), which equates to a very high affinity for glucose. 
    *   **Clinical Implication:** Because of this high affinity, Hexokinase is highly efficient at capturing and utilizing blood glucose even when systemic concentrations are extremely low (such as during fasting or starvation).
4.  **Isozymes:** Humans possess four main isozymes of this enzyme, designated as I through IV. Hexokinase IV is uniquely known as Glucokinase and operates under completely different kinetic rules.

### Regulation of Hexokinase

*   **Allosteric Inhibition:** Hexokinase is strongly regulated via negative [[feedback inhibition]] by its own direct product, Glucose-6-Phosphate. This ensures that once cellular energy demands are met and the intermediate builds up, cellular uptake and phosphorylation safely halt.
*   **Hormonal Independence:** Unlike its hepatic counterpart (Glucokinase), standard Hexokinase is *not* induced or altered by the presence of [[Insulin]] or changes in nutritional status (such as diabetes or fasting). 

### Biomedical and Clinical Significance

*   **Intracellular Trapping:** Because Glucose-6-Phosphate lacks a membrane transporter and carries a strong negative charge, it is completely impermeable to the [[cell membrane]]. Therefore, the action of Hexokinase locks glucose inside the cell.
*   **Erythrocyte Metabolism:** Mature [[Red Cells|erythrocytes]] lack mitochondria and are entirely dependent on anaerobic Glycolysis for survival. 
*   **Hexokinase Deficiency:** An inherited genetic defect in this enzyme predominantly affects red blood cells. The resulting severe impairment of Glycolysis leads to a lack of ATP and premature red cell destruction, clinically manifesting as [[Auto-immune hemolytic anemia|Hemolytic anemia]].

### Comparison: Hexokinase vs. Glucokinase (Hexokinase IV)

For exam purposes, contrasting standard Hexokinase with Glucokinase is highly tested.

| Feature | Hexokinase | Glucokinase (Hexokinase IV) |
| :--- | :--- | :--- |
| **Site of Action** | Almost all tissues | Liver parenchyma and pancreatic beta cells |
| **Substrate Specificity** | Non-specific (glucose, fructose, mannose) | Specific for glucose only |
| **Affinity ($K_m$)** | High affinity (Low $K_m$ ~ 0.1 mM) | Low affinity (High $K_m$ ~ 10.0 mM) |
| **Feedback Inhibition** | Strongly inhibited by Glucose-6-Phosphate | NOT inhibited by Glucose-6-Phosphate |
| **Hormonal Control** | Unaffected by Insulin | Strongly induced by Insulin |
| **Physiological Role** | Basal tissue glucose uptake even during fasting | Functions as a "glucose sensor"; clears postprandial glucose |
| **Starvation/Diabetes** | Activity remains normal | Activity is severely depressed |

> **Mnemonic for Hexokinase vs. Glucokinase:**
> *   **G**lucokinase is for **G**luttony: It works when glucose is abundant (high $K_m$), is driven by **G**aining weight (Insulin), and stores excess in the **G**ut area (Liver/Pancreas).
> *   **H**exokinase is for **H**ome: It provides standard "housekeeping" functions for all tissues, keeps the lights on even when resources are low (low $K_m$), and knows when to stop (inhibited by its own product).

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
