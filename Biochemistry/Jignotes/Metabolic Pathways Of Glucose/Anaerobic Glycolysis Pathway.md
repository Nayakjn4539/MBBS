---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 291
---

# Anaerobic Glycolysis Pathway

### Overview of Anaerobic Glycolysis

[[Anaerobic Glycolysis]] is the sequence of reactions that converts [[glucose]] to lactate in the absence of oxygen, accompanied by the production of a small amount of ATP. 

*   **Site of Reaction:** The entire pathway occurs in the [[cytoplasm]] (cytosol) of all cells.
*   **Physiological Importance:** It is the primary energy source for tissues that lack [[mitochondria]] (such as mature [[Red Cells|erythrocytes]], the [[cornea]], and the [[lens]] of the eye). It also serves as a crucial emergency energy-yielding pathway for tissues subjected to [[hypoxia]], such as actively contracting skeletal muscle during vigorous exercise.

> [!warning] Diagram Alert
> Flowchart detailing the 11 steps of the Anaerobic Glycolysis pathway from Glucose to Lactate, highlighting ATP consumption, ATP production, and NAD+ regeneration.

---

### Phases and Steps of the Pathway

The breakdown of glucose (a 6-carbon compound) to two molecules of lactate (a 3-carbon compound) involves eleven sequential enzyme-catalyzed steps divided into two phases.

#### Phase I: Preparatory / Energy Investment Phase
This phase consumes energy (ATP) to activate the glucose molecule.

1.  **Phosphorylation of Glucose:** Glucose is phosphorylated to Glucose-6-phosphate by the enzyme [[Hexokinase]] (or [[Glycolysis|Glucokinase]] in the liver). This step consumes 1 ATP, requires $Mg^{2+}$, and is **irreversible**. 
2.  **Isomerization:** Glucose-6-phosphate is isomerized to Fructose-6-phosphate by Phosphohexose isomerase.
3.  **Second Phosphorylation (Committed Step):** Fructose-6-phosphate is phosphorylated to Fructose-1,6-bisphosphate by [[Phosphofructokinase|Phosphofructokinase-1]] (PFK-1). This uses 1 ATP, is **irreversible**, and serves as the primary rate-limiting step of the pathway.
4.  **Cleavage:** Fructose-1,6-bisphosphate is cleaved by Aldolase into two 3-carbon isomers: Glyceraldehyde-3-phosphate (G3P) and Dihydroxyacetone phosphate (DHAP).
5.  **Isomerization of DHAP:** Triose phosphate isomerase rapidly converts DHAP into a second molecule of G3P. *(From this point forward, all reactions occur twice per original glucose molecule).*

#### Phase II: Payoff / Energy Generation Phase
This phase extracts energy to form ATP and regenerating reducing equivalents.

6.  **Oxidation and Phosphorylation:** Two molecules of Glyceraldehyde-3-phosphate are oxidized to two molecules of 1,3-Bisphosphoglycerate (1,3-BPG) by Glyceraldehyde-3-phosphate dehydrogenase. This step reduces 2 $NAD^+$ to 2 NADH + $H^+$.
7.  **First Substrate-Level Phosphorylation:** The high-energy phosphate from 1,3-BPG is transferred to ADP by Phosphoglycerate kinase, yielding 2 ATP and two molecules of 3-Phosphoglycerate. This is a reversible kinase reaction.
8.  **Shift of Phosphate Group:** 3-Phosphoglycerate is converted to 2-Phosphoglycerate by Phosphoglycerate mutase.
9.  **Dehydration:** 2-Phosphoglycerate is dehydrated by Enolase (which requires $Mg^{2+}$ or $Mn^{2+}$) to form the high-energy compound Phosphoenolpyruvate (PEP).
10. **Second Substrate-Level Phosphorylation:** The high-energy phosphate from PEP is transferred to ADP by Pyruvate kinase, generating 2 ATP and two molecules of [[Pyruvate]]. This step is **irreversible**.
11. **Anaerobic Step (Reduction to Lactate):** In the absence of oxygen, the mitochondrial electron transport chain cannot reoxidize NADH. To prevent glycolysis from halting due to $NAD^+$ depletion, [[Lactate dehydrogenase]] (LDH) reduces Pyruvate to Lactate. This reaction consumes the 2 NADH generated in Step 6, regenerating the 2 $NAD^+$ required for glycolysis to continue. 

> **Mnemonic for Glycolysis Substrates:**
> **G**irls **G**et **F**ood **F**irst, **D**ining **G**ood **B**oys **P**refer **P**reparing **P**epperoni **P**izzas **L**ightly.
> *(**G**lucose, **G**lucose-6-P, **F**ructose-6-P, **F**ructose-1,6-BP, **D**HAP, **G**3P, 1,3-**B**PG, 3-**P**G, 2-**P**G, **P**EP, **P**yruvate, **L**actate)*

---

### Energetics of Anaerobic Glycolysis

Under anaerobic conditions, the net yield of ATP is dramatically lower than under aerobic conditions, but it is generated much faster.

| Reaction Step | Enzyme Catalyzing the Step | ATP Consumed | ATP Produced |
| :--- | :--- | :--- | :--- |
| Glucose $\rightarrow$ Glucose-6-P | Hexokinase / Glucokinase | 1 | 0 |
| Fructose-6-P $\rightarrow$ Fructose-1,6-BP | Phosphofructokinase-1 | 1 | 0 |
| 1,3-BPG $\rightarrow$ 3-Phosphoglycerate | Phosphoglycerate kinase | 0 | 2 |
| PEP $\rightarrow$ Pyruvate | Pyruvate kinase | 0 | 2 |
| **Total** | | **2** | **4** |

*   **Net ATP Yield:** 4 ATP (produced) - 2 ATP (consumed) = **2 ATP per molecule of glucose**.
*   **Net NADH Yield:** 0 (The 2 NADH produced in step 6 are consumed in step 11).

---

### Clinical Significance and Correlations

*   **[[Metabolic Acidosis|Lactic Acidosis]]:** Under conditions of severe tissue hypoxia (e.g., [[Myocardial Infarction)\|myocardial infarction]], severe shock, or uncontrolled hemorrhage), oxidative phosphorylation collapses. Cells are forced to rely entirely on anaerobic glycolysis for survival, leading to a massive accumulation of [[Lactic Acid Formation\|lactic acid]] in the blood. This drops the blood pH, resulting in life-threatening lactic acidosis.
*   **[[Cori Cycle]] (Lactic Acid Cycle):** Lactate produced by actively contracting muscles and RBCs cannot be further metabolized in those tissues. It diffuses into the bloodstream and is taken up by the liver. The liver oxidizes it back to pyruvate and converts it to glucose via [[gluconeogenesis]]. This glucose is then sent back to the blood to feed the muscles/RBCs.
*   **Pyruvate Kinase Deficiency:** Since mature RBCs lack mitochondria, they depend 100% on anaerobic glycolysis for ATP. A genetic deficiency in Pyruvate kinase limits ATP production, disrupting the RBC's $Na^+/K^+$ ATPase pump. The cells swell, lose their biconcave shape, and undergo lysis, resulting in a condition known as hemolytic anemia.
*   **Fluoride Inhibition:** Enolase is heavily inhibited by [[fluoride]]. In clinical practice, blood samples collected for glucose estimation are drawn into tubes containing sodium fluoride. This stops erythrocytes from continuing glycolysis in the tube, preventing falsely lowered blood glucose readings.
*   **[[Warburg Effect]] in Cancer:** Rapidly dividing cancer cells abnormally rely on anaerobic glycolysis (fermentation to lactate) for energy and biomass generation, *even in the presence of ample oxygen* (aerobic glycolysis). This metabolic reprogramming is exploited in diagnostic imaging (e.g., FDG-PET scans) which visualizes the massively increased glucose uptake by tumors.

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
