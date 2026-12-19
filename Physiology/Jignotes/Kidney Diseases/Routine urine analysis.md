---
status: pending
tags: []
subject: Physiology
topic: Kidney Diseases
up: 392
---

### Routine Urine Analysis

Routine urine analysis is a fundamental, non-invasive clinical and laboratory investigation used to evaluate [[Kidney function tests|kidney function]], detect kidney disease, and identify various systemic and metabolic disorders. A comprehensive urine analysis includes macroscopic (physical) assessment, biochemical evaluation, and microscopic examination of the urinary sediment.

> [!warning] Diagram Alert
> Flowchart detailing the sequential steps of routine urine analysis from sample collection to physical, biochemical, and microscopic evaluation

#### 1. Physical Characteristics & Volume Assessment
The physical examination involves the visual and measurable properties of the urine sample.

*   **Urine Volume:** Normal water excretion ranges between **0.5 and 1.5 L/day**.
    *   *Polyuria:* Increased urine output (>3 L/day), commonly seen in [[diabetes mellitus]], [[diabetes insipidus]], or excessive water drinking.
    *   *Oliguria:* Decreased urine output (<400 mL/day), indicating possible [[acute renal failure]] or hypovolemia.
    *   *Anuria:* Absence or extremely low urine output (<50 mL/day), a sign of severe renal failure or urinary tract obstruction.
    *   *Nocturia:* Frequent urination at night.
*   **Specific Gravity & Osmolality:** 
    *   Normal osmolality ranges from **500 to 800 mOsm/kg H2O**.
    *   Specific gravity indirectly measures urine concentration and the kidneys' ability to concentrate or dilute urine. 
*   **Color and Clarity:** Normal urine is clear and pale yellow due to urochrome. Dark, cloudy, or oddly colored urine can indicate bleeding, infection, or the presence of bile pigments.

#### 2. Normal Composition of Urine
The normal composition of urine reflects the final product of [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]], [[tubular reabsorption]], and [[tubular secretion]].

| Substance | Average Normal Range / Concentration |
| :--- | :--- |
| **[[Sodium]] (Na+)** | 50–130 mEq/L |
| **[[Potassium]] (K+)** | 20–70 mEq/L |
| **Chloride (Cl-)** | 50–130 mEq/L |
| **[[Calcium]] (Ca2+)** | 5–12 mEq/L |
| **Ammonium (NH4+)** | 30–50 mEq/L |
| **Urea** | 200–400 mmol/L |
| **[[Kidney function tests\|Creatinine]]** | 6–20 mmol/L |
| **pH** | 5.0–7.0 |

*Note: In healthy individuals, the following substances are normally **absent (0)** in urine: [[Glucose]], [[Amino acids]], [[Protein]], [[Blood]], Ketones, White Blood Cells, and [[Bilirubin]].*

#### 3. Biochemical Evaluation (Dipstick Test)
Biochemical testing is typically performed using dipstick reagent strips, which are inexpensive, rapid (<5 minutes), and highly useful for screening. 

*   **pH:** Evaluates acid-base balance. Acidic urine helps prevent bacterial growth in the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]].
*   **Protein:** Normal urine has <0.03 g of protein/24 hours. The dipstick primarily detects [[albumin]].
*   **Glucose:** Normally completely reabsorbed in the proximal tubule. Its presence defines [[glycosuria]].
*   **Ketones:** Products of fat metabolism, absent in normal urine.
*   **Blood / [[Hemoglobin]]:** Tests for intact red blood cells or free hemoglobin/[[myoglobin]].
*   **Bilirubin & [[Bilirubin Metabolism|Urobilinogen]]:** Markers for hepatobiliary disease or hemolysis.

#### 4. Microscopic Examination of Urinary Sediment
Microscopic evaluation identifies formed elements in the urine that cannot be detected by biochemical tests alone.
*   **Red Blood Cells (RBCs):** Indicate bleeding anywhere along the urinary tract or glomerular damage.
*   **Leukocytes (WBCs):** Presence typically indicates inflammation or urinary tract infection.
*   **Casts:** Proteinaceous materials (often based on Tamm-Horsfall glycoprotein) that precipitate in the renal tubules and are washed into the bladder. Types include RBC casts, WBC casts, and granular casts.

#### 5. Common Pathological Findings & Clinical Significance

*   **[[Proteinuria]] / Albuminuria:** 
    *   Indicates increased permeability of the glomerular capillary membrane.
    *   Significant protein loss can exceed hepatic synthesis capabilities, leading to hypoproteinemia, reduced oncotic pressure, and generalized [[edema]] (e.g., in Nephrotic syndrome).
    *   *Special types:* Microalbuminuria (early sign of [[diabetic nephropathy]]) and Bence-Jones proteinuria (seen in [[multiple myeloma]]).
*   **Glycosuria:** 
    *   Occurs when the filtered load of glucose exceeds the transport maximum (TmG) of the proximal tubule. 
    *   Commonly causes [[Water diuresis and osmotic diuresis#Osmotic Diuresis|osmotic diuresis]], resulting in the polyuria and polydipsia classically seen in diabetes mellitus.
*   **[[Hematuria]] and Hemoglobinuria:**
    *   Hematuria: Presence of intact RBCs (e.g., from kidney stones, tumors, or [[glomerulonephritis]]).
    *   Hemoglobinuria: Presence of free hemoglobin due to severe [[Pre-Hepatic Jaundice|intravascular hemolysis]], bypassing the ability of haptoglobin to bind it.
*   **Bilirubinuria:** 
    *   Only conjugated, water-soluble bilirubin can be excreted by the kidneys. Its presence typically points to [[Post-Hepatic Jaundice|obstructive jaundice]] or hepatic disease.

#### Mnemonic for Dipstick Urine Analysis Components
To remember the key substances checked on a standard urine dipstick, use the mnemonic:
**"Please Go Bring Kids Back Promptly"**
*   **P** = **P**H
*   **G** = **G**lucose
*   **B** = **B**ilirubin
*   **K** = **K**etones
*   **B** = **B**lood
*   **P** = **P**rotein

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
