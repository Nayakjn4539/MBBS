---
status: pending
tags: []
subject: Physiology
topic: Glomerular Filtration
up: 317
---

# Measurement of GFR

# Measurement of Glomerular Filtration Rate (GFR)

The Glomerular Filtration Rate (GFR) is equal to the sum of the filtration rates of all functioning nephrons and serves as an aggregate index of overall [[Kidney function tests|kidney function]]. Serial assessment of a patient's GFR is essential to evaluate the severity and progression of kidney disease. In a healthy adult, the normal GFR is approximately 120 to 145 mL/min.

### Principle of Renal Clearance
Measurement of GFR is based on the concept of renal clearance, which is defined as the virtual volume of plasma from which a substance is completely removed and excreted into the urine per unit of time. 

To accurately measure GFR, an ideal indicator substance must be:
1.  **Completely filtered** at the glomerulus.
2.  **Neither reabsorbed nor secreted** by the renal tubules.
3.  Physiologically inert and not metabolized by the kidneys.

The mathematical formula used to calculate renal clearance is:
**C = (U Ã— V) / P**
*   **C** = [[Clearance]] (mL/min)
*   **U** = Concentration of the substance in the urine (mg/mL)
*   **V** = Volume of urine excreted per minute (mL/min)
*   **P** = Concentration of the substance in the plasma or serum (mg/mL)

> [!warning] Diagram Alert
> schematic diagram demonstrating the principle of renal clearance, comparing substances that are only filtered versus those that are filtered and reabsorbed or secreted

### Substances Used to Measure GFR

Various endogenous and exogenous markers are utilized to estimate or measure GFR in clinical and experimental settings. 

| Marker | Characteristics and Clinical Utility | Limitations / Notes |
| :--- | :--- | :--- |
| **Inulin** | An exogenous fructose polymer. It is completely filtered and neither reabsorbed nor excreted by the tubules, meaning its clearance equals exact GFR. It is considered the **gold standard** for GFR measurement. | Requires continuous intravenous infusion and serial blood/urine sampling; mostly reserved for research rather than routine clinical practice. |
| **[[Kidney function tests\|Creatinine]]** | An endogenous byproduct of muscle metabolism. It is the most commonly used (m/c) marker for clinical assessment of GFR. Used in the creatinine clearance test. | Its concentration is inversely related to GFR. A small amount is secreted by the tubules, making it slightly less accurate than inulin. |
| **Cystatin C** | A newer endogenous marker for measuring GFR. | Used to provide a more stable estimate in certain clinical scenarios where creatinine is unreliable. |
| **Urea** | An endogenous waste product evaluated via the urea clearance test. | It is filtered and partially reabsorbed, so its clearance is less than actual GFR. |

> **Mnemonic for Ideal GFR Marker:**
> **F-I-N-E**
> **F**reely filtered
> **I**nert (non-toxic, not metabolized)
> **N**ot reabsorbed or secreted
> **E**xcreted completely in urine

### Clinical Assessment and Estimated GFR (eGFR)
Because direct measurements of clearance (like the 24-hour urine collection for creatinine or inulin infusion) are cumbersome, GFR is usually assessed in clinical settings by measuring the plasma concentration of creatinine ($P_{Cr}$). 

*   **Inverse Relationship:** $P_{Cr}$ is inversely related to GFR.
*   **Compensatory Hypertrophy:** A 50% loss of functioning nephrons reduces GFR by only about 25% because the remaining healthy nephrons compensate. 
*   **Diagnostic Lag:** GFR must decline substantially before a significant increase in $P_{Cr}$ can be detected. For example, if GFR falls from 120 to 100 mL/min (a nearly 20% drop), $P_{Cr}$ may only increase from 1.0 to 1.2 mg/dL. Thus, a fall in GFR is often the first and only clinical sign of early kidney disease.
*   **Estimated GFR (eGFR):** To improve diagnostic accuracy without 24-hour urine collections, clinical calculators use $P_{Cr}$ along with other demographic factors (age, sex, body size, and race) to determine the eGFR.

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
