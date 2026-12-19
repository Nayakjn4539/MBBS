---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 58
---

# Hyperphosphatemia

### Definition and Pathophysiology
Hyperphosphatemia is defined as an abnormally elevated level of serum phosphate in the blood. 
*   It primarily occurs when the glomerular filtration rate (GFR) falls below 25% of normal, leading to impaired excretion of urinary phosphate.
*   High serum phosphate chelates serum calcium, resulting in extracellular deposition of [[calcium]] and causing [[hypocalcemia]]. 
*   This secondary decrease in serum calcium stimulates the [[parathyroid glands]], leading to [[secondary hyperparathyroidism]].

### Etiology
The causes of hyperphosphatemia can be broadly classified into three major mechanisms: decreased renal excretion, increased phosphate load/intake, and intracellular release of phosphate.

| Mechanism | Underlying Conditions |
| :--- | :--- |
| **Decreased Renal Excretion** | - [[Acute kidney injury]] (AKI) <br> - [[Chronic kidney disease]] (CKD) <br> - [[Hypoparathyroidism]] <br> - [[Pseudohypoparathyroidism]] |
| **Intracellular Release (Tissue Lysis)** | - Tumor lysis syndrome (characteristically presents with phosphorus >6.5 mg/dL) <br> - Hemolysis <br> - [[Rhabdomyolysis]] |
| **Increased Intake / Exogenous Load** | - High phosphate infant formulas or cow milk feeding in neonates <br> - Excessive enteral or parenteral phosphate supplementation |

### Clinical Features
Symptoms of hyperphosphatemia are often vague and nonspecific on their own but become prominent due to the resulting hypocalcemia and mineral bone disease.
*   **Musculoskeletal**: Bone pain, muscle weakness, growth retardation, and skeletal deformities.
*   **Neurological (due to accompanying hypocalcemia)**: Lethargy, jitteriness, tetany (e.g., carpopedal spasm), and [[seizures]].
*   **Ectopic Calcification**: Extracellular deposition of calcium-phosphate complexes in soft tissues, blood vessels, and kidneys (causing [[nephrocalcinosis]]).

### Laboratory Findings and Diagnosis
Evaluation requires a combination of serum electrolytes and hormonal assays to pinpoint the etiology.
*   **Serum Electrolytes**: Elevated serum phosphate and low serum calcium.
*   **Hormonal Assays**:
    *   *High [[Parathyroid hormone]] (PTH) & Normal 25-hydroxyvitamin D*: Points towards [[Acute renal failure|renal failure]] or pseudohypoparathyroidism.
    *   *Low Parathyroid hormone (PTH) & Normal 25-hydroxyvitamin D*: Points towards hypoparathyroidism.
*   **Enzymes**: Raised levels of [[alkaline phosphatase]] are prominent in the setting of chronic kidney disease and secondary hyperparathyroidism.

### Radiological Findings
*   **X-rays**: Reveal changes suggestive of [[Rickets|rickets]] and/or secondary hyperparathyroidism.
*   **Bone changes**: Osteopenia and [[bone resorption]] (especially prominent in the terminal phalanges) are hallmarks of mineral bone disease.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic algorithm for hyperphosphatemia based on PTH levels and renal function tests

### Management
The primary goals of intervention are to maintain normal bone mineralization and growth, avoid hypocalcemia, and prevent or reverse increased PTH secretion.

#### 1. Dietary Modification
*   **Phosphate Restriction**: Restrict foods high in phosphate, such as dairy products (milk, cheese), high protein diets, and sodas.

#### 2. Pharmacological Therapy (Phosphate Binders)
Phosphate binders are administered orally with meals to reduce the intestinal absorption of phosphate.
*   **Calcium-based binders**: [[Calcium carbonate]] or calcium acetate (0.5–1 g/day with meals).
*   **Non-calcium-based binders**: Sevelamer carbonate (a calcium and aluminum-free ion-exchange resin) is highly effective and safe.
*   *Note*: Prolonged use of aluminum hydroxide should be avoided to prevent aluminum accumulation, which increases the risk of [[Urea Cycle|encephalopathy]] and severe bone disease.

#### 3. Management of Secondary Hyperparathyroidism
*   If PTH remains elevated despite correcting nutritional vitamin D deficiency and managing hyperphosphatemia, therapy with activated vitamin D analogs is initiated.
*   **Agents used**: [[1,25-Dihydroxycholecalciferol|Calcitriol]] (20–50 ng/kg/day) or 1-alphacalcidiol (25–50 ng/kg/day).
*   *Caution*: Excessive [[vitamin D]] intake can cause hypercalcemia and a dangerously high calcium-phosphorus product, worsening ectopic calcification.

#### 4. Emergency Management
*   In acute settings with severe acute kidney injury or clinical tumor lysis syndrome causing massive intracellular phosphate release, hemodialysis or renal replacement therapy is indicated.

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
