---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 355
---

# Water diuresis and osmotic diuresis

### Overview of Diuresis
Diuresis refers to the increased excretion of water in the urine. Physiologically and clinically, it is broadly classified into two distinct mechanisms based on how the renal tubules handle water and solutes: **[[Water diuresis and osmotic diuresis#Water Diuresis|Water Diuresis]]** and **[[Water diuresis and osmotic diuresis#Osmotic Diuresis|Osmotic Diuresis]]**. Understanding the difference between these two processes is crucial for diagnosing fluid and electrolyte imbalances.

---

### Water Diuresis

**Definition:**
Water diuresis is the increased urinary output of free water without a proportionate increase in solute excretion. It occurs primarily due to a decrease in the secretion or action of [[Antidiuretic Hormone]] (ADH, also known as Vasopressin).

**Mechanism of Action:**
*   **Normal Proximal Reabsorption:** The [[proximal convoluted tubule]] continues to reabsorb a normal fraction of filtered water (~65%) because proximal water reabsorption is obligatory and coupled to solute transport.
*   **Impermeability of Distal Segments:** In the absence of Antidiuretic Hormone, the late distal tubule and the [[collecting duct]] become essentially impermeable to water. 
*   **Failure of Water Extraction:** As tubular fluid passes through the hyperosmotic renal medulla, water cannot be extracted back into the [[vasa recta]].
*   **Dilution of Interstitium:** During a continuous water diuresis, the rapid flow of fluid and lack of urea recycling partially wash out the hyperosmotic gradient of the [[medullary interstitium]].

**Urine Characteristics:**
*   **Urine Volume:** Can be massive, reaching up to 16 mL/min (approximately 18 to 23 Liters/day).
*   **Urine Osmolality:** Highly dilute, often dropping as low as 30 to 50 mOsm/kg H2O (markedly hypotonic compared to plasma).

**Clinical Correlates:**
*   **Central Diabetes Insipidus:** Failure of the posterior pituitary to secrete ADH.
*   **[[Nephrogenic Diabetes Insipidus]]:** Failure of the kidneys (specifically the V2 receptors or aquaporin channels) to respond to normal or elevated levels of ADH.
*   **Psychogenic Polydipsia:** Compulsive overconsumption of water leading to physiological suppression of ADH.

---

### Osmotic Diuresis

**Definition:**
Osmotic diuresis is the increased urine flow caused by the presence of large quantities of un-reabsorbed, osmotically active solutes within the tubular lumen.

**Mechanism of Action:**
*   **Osmotic Retention of Water:** When a high load of impermeable or un-reabsorbed solutes (like [[glucose]] or [[mannitol]]) enters the proximal convoluted tubule and [[loop of Henle]], these solutes exert a strong [[osmotic pressure]].
*   **Decreased Proximal Reabsorption:** This osmotic force holds water inside the tubular lumen, preventing its normal reabsorption in the proximal segments.
*   **Flushing Effect:** The massive volume of fluid overwhelming the proximal tubule rapidly flushes through the distal segments of the [[nephron]]. 
*   **Overcoming ADH:** Even if Antidiuretic Hormone is present at maximal levels, the sheer volume and osmotic pull of the fluid overwhelm the concentrating ability of the collecting duct.

**Urine Characteristics:**
*   **Urine Volume:** Extremely high, often exceeding the maximum volumes seen in pure water diuresis.
*   **Urine Osmolality:** As the solute load increases, the urine osmolality approaches that of [[Blood|blood plasma]] (approximately 300 mOsm/L). This happens because an increasingly large fraction of the excreted urine consists of isotonic proximal tubular fluid that was swept through the nephron without being modified.

**Clinical Correlates:**
*   **[[Diabetes Mellitus]]:** When the filtered load of glucose exceeds the transport maximum of the proximal tubule, the excess glucose remains in the lumen, causing [[glycosuria]] and subsequent osmotic diuresis.
*   **Therapeutic Diuretics:** Intravenous administration of Mannitol (an [[osmotic diuretic]]) is used to reduce intracranial pressure or cerebral edema.
*   **High Protein Diets / Urea Loading:** Breakdown yields large amounts of urea which can act as an osmotic diuretic if it exceeds reabsorptive capacity.

---

### Key Differences: Water Diuresis vs. Osmotic Diuresis

| Feature | Water Diuresis | Osmotic Diuresis |
| :--- | :--- | :--- |
| **Primary Defect** | Lack of Antidiuretic Hormone or receptor resistance | Un-reabsorbed osmotically active solutes in the lumen |
| **Proximal Tubule Water Reabsorption** | Normal (~65% reabsorbed) | Markedly Decreased (water held in lumen by solutes) |
| **Urine Osmolality** | Highly hypotonic (30 - 50 mOsm/L) | Isotonic, approaches plasma osmolality (~300 mOsm/L) |
| **Solute Excretion** | Normal | Significantly Increased (e.g., Glucose, [[Sodium]]) |
| **Effect of Exogenous ADH** | Stops diuresis (only in Central Diabetes Insipidus) | No significant effect (osmotic force overrides ADH) |
| **Classic Example** | [[Diabetes Insipidus]] | Diabetes Mellitus |

---

> [!warning] Diagram Alert
> Flowchart comparing the mechanisms and resulting urine osmolality curves of water diuresis versus osmotic diuresis along the segments of the nephron

### ðŸ§  Mnemonic for Causes of Osmotic Diuresis
To remember the common substances that cause Osmotic Diuresis, remember **MUGS**:
*   **M** = Mannitol (exogenous osmotic diuretic)
*   **U** = Urea (high protein intake or tissue breakdown)
*   **G** = Glucose (uncontrolled Diabetes Mellitus)
*   **S** = [[Cleaning Agents|Sodium Chloride]] (infusion of large amounts of hypertonic saline)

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
