---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 348
Date: 2026-11-10
Time: 21:17
video link:
---

# Formation of urine

### Steps of Urine Formation
The formation of urine by the kidneys involves three fundamental processes that occur across the varying segments of the [[nephron]]: **glomerular filtration**, **tubular reabsorption**, and **tubular secretion**.

> [!warning] Diagram Alert
> a flowchart showing the three major steps of urine formation taking place within the nephron and the surrounding peritubular capillaries

#### 1. Glomerular Filtration (Ultrafiltration)
*   **Definition:** The first step in urine formation begins with the passive movement of fluid from the glomerular capillaries into Bowman's space. 
*   **Mechanism:** Driven by hydrostatic and osmotic pressure gradients, plasma is filtered to create a plasma ultrafiltrate. 
*   **Composition:** This ultrafiltrate is remarkably similar in composition to [[Blood|blood plasma]], except that its protein concentration is significantly lower because the intact glomerulus acts as a barrier to large [[plasma proteins]]. 
*   *Note:* The entire volume of plasma entering the kidneys is continually filtered through the renal corpuscle.

#### 2. Tubular Reabsorption
*   **Definition:** As the glomerular filtrate passes down the renal tubules, specific substances and water are transported from the tubular fluid back into the blood of the surrounding [[peritubular capillaries]].
*   **Significance:** Quantitatively, [[tubular reabsorption]] is much more important than [[tubular secretion]] in the formation of urine. It is responsible for reducing the massive volume of the initial filtrate down to the much smaller volume of the final excreted urine.
*   **Substance Handling:**
    *   **Completely Reabsorbed:** Essential nutritional substances like [[amino acids]] and [[glucose]] do not normally appear in the urine because they are completely reabsorbed back into the bloodstream.
    *   **Highly Reabsorbed:** Electrolytes such as sodium ions, chloride ions, and bicarbonate ions are avidly reabsorbed, leaving only small, regulated amounts in the final urine.
    *   **Poorly Reabsorbed:** Metabolic end products such as urea, [[Routine urine analysis|creatinine]], [[Uric Acid Synthesis Inhibitors\|uric acid]], and urates are poorly reabsorbed and are therefore excreted in large amounts.

#### 3. Tubular Secretion
*   **Definition:** The active or passive transport of selected solutes from the blood directly into the tubular fluid.
*   **Significance:** While less quantitatively massive than reabsorption, tubular secretion is highly vital for regulating specific electrolytes and clearing the body of toxins.
*   **Substance Handling:** It plays a crucial role in determining the final urinary excretion rates of potassium ions and [[Chemical acid-base buffer systems|hydrogen ions]]. Additionally, foreign substances, certain drugs, and metabolites are cleared primarily via this secretory pathway.

### Summary of Tubular Handling of Substances

| Process | Description | Key Substances Handled |
| :--- | :--- | :--- |
| **[[Measurement of GFR\|Glomerular Filtration]]** | Passive filtration of plasma from glomerular capillaries to Bowman's space. | Water, small solutes, ions (excludes large plasma proteins). |
| **Tubular Reabsorption** | Movement of water and solutes from tubular fluid back to the blood. | Glucose, amino acids, water, sodium ions, chloride ions. |
| **Tubular Secretion** | Movement of selected solutes from blood into tubular fluid. | Potassium ions, hydrogen ions, specific wastes, foreign chemicals. |

> **Mnemonic:** 
> To remember the physiological steps of urine formation in order, think:
> **F**iltering **R**eally **S**aves **E**veryone!
> * **F**iltration (Glomerular)
> * **R**eabsorption (Tubular)
> * **S**ecretion (Tubular)
> * **E**xcretion (Final Urine)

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
