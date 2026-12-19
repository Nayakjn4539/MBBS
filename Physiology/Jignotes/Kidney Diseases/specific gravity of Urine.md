---
status: pending
tags: []
subject: Physiology
topic: Kidney Diseases
up: 393
---

# specific gravity of Urine

### Urine Specific Gravity

Urine specific gravity is a fundamental clinical metric utilized to provide a rapid estimate of urine solute concentration. It acts as an indicator of the hydration status of the patient and the functional ability of the kidneys to concentrate or dilute urine. 

#### Normal Values & Measurement
*   **Normal Range:** In humans, it normally ranges from **1.002 to 1.028 g/mL**.
*   **Measurement Tools:** Approximations can be rapidly obtained using urine dipsticks, but clinical laboratories achieve precise measurements utilizing a refractometer.
*   **Linear Relationship:** It generally increases linearly with increasing urine osmolarity, typically rising by 0.001 for every 35- to 40-mOsm/L increase in osmolarity.

#### Specific Gravity vs. Osmolarity
While often used interchangeably in clinical vernacular, urine specific gravity and urine osmolarity measure fundamentally different properties of solutes in the urine.

| Feature | Urine Specific Gravity | Urine Osmolarity |
| :--- | :--- | :--- |
| **Definition** | Measure of the total *weight* of solutes in a given volume of urine compared to distilled water. | Measure of the total *number* of solute particles in a given volume. |
| **Dependency** | Depends on both the **number** and the **size/molecular weight** of the solute molecules. | Depends **only** on the **number** of solute molecules, regardless of their size. |
| **Units** | g/mL | mOsm/L (or mOsm/kg for osmolality) |

> [!warning] Diagram Alert
> Line graph demonstrating the linear relationship between urine specific gravity (g/ml) on the x-axis and urine osmolarity (mOsm/L) on the y-axis

#### Clinical Significance in Kidney Diseases

**1. High Specific Gravity (Hypersthenuria)**
A high specific gravity indicates highly concentrated urine. 
*   **Physiological:** Severe dehydration or decreased fluid intake.
*   **Pathological:** Syndrome of inappropriate antidiuretic hormone (SIADH).
*   *Clinical Pearl / False Elevations:* Because specific gravity depends heavily on molecular weight, the presence of large molecules can falsely elevate specific gravity. For example, in a diabetic patient with severe [[glycosuria]], or a patient who has just received intravenous radiocontrast media or high-dose antibiotics, the specific gravity can read very high (e.g., 1.040 to 1.050) even if the true urine osmolality is completely normal (e.g., 300 mOsm/kg H2O).

**2. Low Specific Gravity (Hyposthenuria)**
A low specific gravity indicates highly dilute urine.
*   **Physiological:** Excessive water ingestion (primary polydipsia).
*   **Pathological:** [[Diabetes insipidus]] (either central lack of [[antidiuretic hormone]] or nephrogenic resistance to it), which impairs the kidney's ability to reabsorb water. 

**3. Fixed Specific Gravity ([[Isosthenuria]])**
Isosthenuria refers to the excretion of urine with a fixed specific gravity that exactly matches that of the glomerular filtrate (and protein-free plasma), which is **1.010**.
*   **Pathophysiology:** As progressive [[chronic renal failure]] destroys functional nephrons, the surviving nephrons undergo hypertrophy and osmotic diuresis. Eventually, the kidney entirely loses its capability to either concentrate or dilute the tubular fluid. 
*   **Clinical Consequence:** Regardless of the patient's hydration status, the specific gravity remains fixed at ~1.010, indicating severe end-stage renal damage.

> [!warning] Diagram Alert
> Graph showing the development of isosthenuria. As the number of functional nephrons drops to critical levels in kidney failure, the maximum and minimum specific gravity lines converge at a fixed value of 1.010

#### Diagnostic Application: Urine Concentration Test
The specific gravity is the primary metric evaluated during a urine concentration test (water deprivation test).
*   **Procedure:** The patient restricts fluid intake for 12 to 14 hours (often overnight). 
*   **Normal Result:** If the renal tubules are functioning correctly and responding to antidiuretic hormone, the morning urine specific gravity should rise to **more than 1.022**. Failure to reach this threshold indicates a defect in the renal concentrating mechanism.

> **Mnemonic for high specific gravity fake-outs:**
> **C**ontrast **G**ives **A**bnormal **S**pecific **G**ravity
> (**C**ontrast media, **G**lucose, **A**ntibiotics cause **S**pecific **G**ravity to rise disproportionately to osmolarity).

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
