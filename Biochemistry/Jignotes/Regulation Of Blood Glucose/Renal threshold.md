---
status: pending
tags: []
subject: Biochemistry
topic: Regulation Of Blood Glucose
up: 343
---

# Renal threshold

### Renal Threshold for Glucose

**Definition:** The renal threshold for a substance is its concentration in the [[Blood|blood plasma]] beyond which it begins to be excreted into the urine. 
*   For [[glucose]], the normal renal threshold is **160 to 180 mg/dL** (approximately 10 mmol/L).

### Physiological Mechanism of Glucose Handling
The [[kidney]] plays a crucial, passive regulatory role in [[blood glucose homeostasis]].
*   **Filtration:** Glucose is continuously and freely filtered from the blood by the glomeruli of the kidneys.
*   **Reabsorption:** Under normal conditions, practically all of the filtered glucose (about 170 g/day) is completely reabsorbed by the renal tubular epithelial cells (primarily in the [[proximal convoluted tubule]]) and returned to the bloodstream.
*   **Active Transport:** This reabsorption is an active, energy-dependent process mediated by carrier proteins, specifically sodium-dependent glucose cotransporters (like SGLT1 and SGLT2).

> [!warning] Diagram Alert
> mechanism of glucose filtration and reabsorption in the nephron showing the saturation point of SGLT transporters at 180 mg/dL

### Tubular Maximum for Glucose (TmG)
*   The capacity of the renal tubular system to reabsorb glucose is limited and constant.
*   The maximal rate at which glucose can be reabsorbed by the tubules is called the **tubular maximum for glucose (TmG)**.
*   The normal value for **TmG is approximately 350 mg/minute**.
*   When the blood glucose concentration rises above the renal threshold (>180 mg/dL), the filtered load of glucose exceeds the TmG, the [[glucose transporters]] become completely saturated, and complete tubular reabsorption fails. The excess glucose "spills over" and is excreted in the urine.

### Clinical Significance: Glycosuria
The excretion of detectable amounts of reducing sugar (glucose) in the urine is termed **[[glycosuria]]**. It occurs either when the blood glucose level is pathologically elevated or when the renal threshold itself is lowered.

| Type of Glycosuria | Underlying Mechanism | Associated Clinical Conditions |
| :--- | :--- | :--- |
| **Diabetic Glycosuria (Hyperglycemic)** | Blood glucose level strictly exceeds the normal renal threshold (>180 mg/dL), overwhelming the tubular reabsorption capacity. | Uncontrolled [[diabetes mellitus]] (lack of [[insulin]] or [[Metabolic Syndrome\|insulin resistance]]),[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]], [[Cushing Syndrome\|Cushing's syndrome]], hyperactivity of the anterior pituitary. |
| **Renal Glycosuria** | The renal threshold is abnormally lowered (e.g., 130–150 mg/dL) due to a defect in tubular reabsorption. Glucose appears in urine despite normal or subnormal [[Blood glucose homeostasis\|blood glucose levels]] (< 100 mg/dL). | Benign inherited defects (e.g., mutations in the SLC5A2 gene encoding SGLT2), acquired kidney diseases (heavy metal poisoning), and physiological lowering during normal pregnancy. |
| **Alimentary Glycosuria (Lag Storage)** | A rapid spike in blood glucose post-meal temporarily exceeds the renal threshold before returning rapidly to normal levels (within 2 hours). | Can occur in normal individuals after a heavy carbohydrate meal, or in patients with hyperthyroidism and [[Peptic Ulcer Disease\|peptic ulcer]]. |

### Diagnostic Importance
*   **Screening:** Detection of glucose in urine (via Benedict's test or dipstick) serves as a first-line screening test for diabetes mellitus.
*   **Glucose Tolerance Test (GTT):** Testing urine samples corresponding to blood glucose peaks during an OGTT helps differentiate between true diabetes mellitus and renal glycosuria. In renal glycosuria, the glucose tolerance curve is flat or normal, but concurrent urine tests are positive for glucose.

*Mnemonic to remember Renal Threshold limits:*
**"One-Eighty is the Gate-y"**
*If blood glucose drives past 180 mg/dL, the kidney opens the "gate" and spills sugar into the urine!*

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
