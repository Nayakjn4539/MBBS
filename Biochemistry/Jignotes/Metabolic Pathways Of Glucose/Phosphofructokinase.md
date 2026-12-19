---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 295
---

# Phosphofructokinase

### Phosphofructokinase (PFK) in Glycolysis

[[Phosphofructokinase|Phosphofructokinase-1]] (PFK-1) is the most critical regulatory enzyme in the [[glycolysis]] pathway. It acts as the primary rate-limiting enzyme, the "bottleneck," and the committed step of glucose degradation. 

> [!warning] Diagram Alert
> Flowchart showing the conversion of Fructose 6-phosphate to Fructose 1,6-bisphosphate catalyzed by Phosphofructokinase-1, highlighting ATP utilization and the points of allosteric activation and inhibition

#### Key Biochemical Reaction
*   **Reaction:** Conversion of Fructose 6-phosphate to Fructose 1,6-bisphosphate.
*   **Enzyme:** Phosphofructokinase-1 (PFK-1).
*   **Energy Requirement:** Utilizes 1 molecule of [[Adenosine Triphosphate|ATP]] (transferred as a phosphate group) and yields 1 molecule of [[Adenosine Diphosphate\|ADP]].
*   **Reversibility:** This is a physiologically **irreversible reaction** (one of the three irreversible kinase steps in glycolysis).

---

### Regulation of Phosphofructokinase-1 (PFK-1)
PFK-1 is subject to tight allosteric and hormonal regulation to align cellular energy needs with glucose breakdown. 

#### Allosteric Regulation
PFK-1 functions as a major sensor for the energy status of the cell. 

| **Regulatory Effect** | **Effectors/Modifiers** | **Metabolic Significance** |
| :--- | :--- | :--- |
| **Allosteric Activators** | [[Adenosine monophosphate\|AMP]], Fructose 2,6-bisphosphate, Fructose 6-phosphate | High AMP signals energy depletion, stimulating glycolysis to produce more ATP. |
| **Allosteric Inhibitors** | ATP, [[Citrate]], Low intracellular pH (e.g., from [[Lactic Acid Formation\|lactic acid]]) | Abundant ATP or citrate signals that energy requirements are met. Low pH inhibits the enzyme to prevent excessive [[Metabolic Acidosis\|lactic acidosis]]. |

*Mnemonic to remember inhibitors:* **CAP** puts a cap on Glycolysis (**C**itrate, **A**TP, **P**rotons/low pH).

#### The Role of Fructose 2,6-Bisphosphate and PFK-2
Fructose 2,6-bisphosphate (F-2,6-BP) is the most potent allosteric activator of PFK-1. Its concentration is regulated by a unique bifunctional enzyme containing two domains: Phosphofructokinase-2 (PFK-2) and Fructose 2,6-bisphosphatase (FBPase-2). 

This bifunctional enzyme is under **covalent modification** (phosphorylation/dephosphorylation) controlled by hormonal signals:

1.  **In the Well-Fed State (High [[Insulin]] / Low [[Glucagon]]):**
    *   Insulin activates Phosphoprotein phosphatase.
    *   The bifunctional enzyme is **dephosphorylated**.
    *   The **PFK-2 domain** becomes active (and FBPase-2 is inactive).
    *   Levels of Fructose 2,6-bisphosphate increase.
    *   **Result:** PFK-1 is activated, heavily stimulating glycolysis.
2.  **In the Fasting State (Low Insulin / High Glucagon):**
    *   Glucagon triggers an increase in [[Adenylyl Cyclase-cAMP System|cAMP]], which activates Protein kinase A (PKA).
    *   The bifunctional enzyme is **phosphorylated**.
    *   The **FBPase-2 domain** becomes active (and PFK-2 is inactive).
    *   Levels of Fructose 2,6-bisphosphate drop.
    *   **Result:** PFK-1 loses its major activator, strongly inhibiting glycolysis and allowing [[gluconeogenesis]] to proceed.

> [!warning] Diagram Alert
> Schematic of the reciprocal regulation of glycolysis and gluconeogenesis by the bifunctional enzyme PFK-2/FBPase-2 under the influence of Insulin and Glucagon

---

### Tissue-Specific Variations
*   **Liver:** Driven by the glucagon/insulin ratio to maintain blood glucose homeostasis. Phosphorylation of liver PFK-2 inhibits its kinase activity.
*   **[[Cardiac Muscle]]:** The heart isoenzyme of PFK-2 responds differently. Phosphorylation by [[epinephrine]]-induced signaling actually *activates* the kinase domain, increasing glycolysis to meet the high energy demands of a working heart during stress.
*   **[[Physiological Anatomy of Skeletal Muscle|Skeletal Muscle]]:** Relies heavily on high AMP levels (during muscle contraction) to allosterically activate PFK-1. Muscle lacks glucagon receptors.

---

### Clinical Correlations

#### 1. Tarui's Disease (Type VII Glycogen Storage Disease)
*   **Defect:** Autosomal recessive deficiency of muscle phosphofructokinase (and erythrocyte PFK-1).
*   **Pathophysiology:** Inability to break down glucose for energy in exercising muscle leads to a backup of glycolytic intermediates, stimulating [[glycogen]] synthesis and causing glycogen accumulation. 
*   **Clinical Presentation:**
    *   Severe exercise intolerance and muscle cramping, typically acute after carbohydrate-rich meals.
    *   Myoglobinuria (burgundy-colored urine) due to [[rhabdomyolysis]].
    *   Compensated hemolytic anemia (erythrocytes lack mitochondria and rely entirely on glycolysis for ATP; without PFK-1, RBCs undergo lysis).
    *   *Note:* Unlike McArdle's disease, patients with Tarui's disease do **not** experience the spontaneous "second-wind" phenomenon.

#### 2. Cancer Metabolism and the Warburg Effect
*   **Pathophysiology:** Cancer cells exhibit high rates of aerobic glycolysis (the [[Warburg effect]]). They overexpress specific hypoxia-inducible forms of the bifunctional enzyme (PFK-2/FBPase-2).
*   **Result:** High kinase activity continuously generates Fructose 2,6-bisphosphate, maintaining PFK-1 in an active state. This provides tumor cells with the necessary ATP and metabolic intermediates for rapid proliferation, even in low-oxygen (hypoxic) environments.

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
