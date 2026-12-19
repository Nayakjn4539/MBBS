---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 631
---

# Renal regulation of pH

The kidneys act as the third and most effective line of defense in the maintenance of acid-base balance. While blood buffers react immediately and the respiratory system responds within minutes, the renal mechanism provides a permanent solution to acid-base disturbances by slowly but definitively eliminating excess acids or bases from the body. Normal urine pH is slightly acidic (~6.0) but can range from 4.5 to 9.8 depending on the metabolic state.

To easily remember the four mechanisms of renal pH regulation, use the mnemonic **HERA**:
*   **H**ydrogen ion excretion
*   **E**xcretion of titratable acid
*   **R**eabsorption of bicarbonate
*   **A**mmonium ion excretion

> [!warning] Diagram Alert
> flowchart showing the four mechanisms of renal tubular regulation of acid-base balance including hydrogen ion secretion, bicarbonate reabsorption, phosphate buffering, and ammonia production

### 1. Excretion of Hydrogen Ions (H+)
This mechanism ensures the net elimination of acid and the generation of new base to replenish the alkali reserve.
*   **Location:** Primarily occurs in the [[proximal convoluted tubule]].
*   **Process:** Within the renal tubular cells, CO2 combines with water to form carbonic acid (H2CO3), a reaction catalyzed by the zinc-containing enzyme carbonic anhydrase.
*   H2CO3 readily dissociates into H+ and HCO3-.
*   The H+ ions are secreted into the tubular lumen via a Sodium-Hydrogen exchanger (antiport) in exchange for filtered Na+.
*   **Result:** The secreted H+ is lost in the urine, while the newly generated HCO3- is reabsorbed into the bloodstream alongside Na+, creating a net gain of bicarbonate for the body.

### 2. Reabsorption (Reclamation) of Bicarbonate
This process prevents the loss of filtered bicarbonate in the urine, ensuring the body's existing base is conserved. There is no net excretion of H+ in this cycle.
*   **Location:** Proximal convoluted tubule.
*   **Process:** Bicarbonate freely filters through the glomerulus into the tubular lumen, where it combines with secreted H+ to form H2CO3.
*   Brush border carbonic anhydrase converts this H2CO3 into CO2 and H2O.
*   The CO2 diffuses across the cell membrane back into the tubular cell, where intracellular carbonic anhydrase reconverts it to H2CO3, which then splits into H+ and HCO3-.
*   **Result:** The H+ is cycled back into the lumen to reclaim more bicarbonate, and the HCO3- is reabsorbed into the plasma. The kidney reabsorbs almost 100% of filtered bicarbonate under normal physiological conditions.

### 3. Excretion of Titratable Acid
This mechanism relies on urinary buffers to trap secreted H+ ions so that the urine does not become too acidic. 
*   **Location:** [[Distal convoluted tubule]] and collecting ducts.
*   **Definition:** Titratable acidity is a measurable value representing the number of milliliters of N/10 NaOH required to titrate 1 liter of urine back to the normal blood pH of 7.4.
*   **Process:** Secreted H+ ions are buffered by the [[phosphate buffer]] system in the tubular fluid.
*   Basic phosphate (disodium hydrogen phosphate, Na2HPO4) accepts a secreted H+ and is converted to acid phosphate (monosodium dihydrogen phosphate, NaH2PO4). 
*   **Limitation:** The maximum limit of urine acidification (the lowest possible urine pH) is 4.5. 

### 4. Excretion of Ammonium Ions (NH4+)
This is a highly adaptable mechanism that traps H+ in the urine without drastically lowering urine pH, conserving vital cations like Na+ and K+.
*   **Location:** Distal convoluted tubule.
*   **Process:** The enzyme glutaminase hydrolyzes [[glutamine]] inside the renal tubular cells to yield glutamate and [[ammonia]] (NH3).
*   Being a gas, NH3 freely diffuses into the tubular lumen where it combines with secreted H+ to form the ammonium ion (NH4+).
*   **Ion Trapping:** The cell membrane is impermeable to the positively charged NH4+, trapping it in the lumen.
*   **Clinical Significance:** NH4+ is excreted with anions like chloride (as NH4Cl). During prolonged [[metabolic acidosis]], glutaminase activity dramatically increases, allowing the kidneys to eliminate huge quantities of acid (up to 400 mEq/day) as ammonium ions.

### Factors Influencing Renal pH Regulation

| Factor | Effect on Renal Acid-Base Regulation |
| :--- | :--- |
| **[[Carbonic anhydrase inhibitors]]** | Drugs like [[acetazolamide]] block carbonic anhydrase, reducing H+ secretion and preventing HCO3- reabsorption. This leads to alkaline urine, loss of sodium and water (diuresis), and metabolic acidosis. |
| **[[Hypokalemia]]** | Low serum potassium forces K+ out of the cells and H+ into the cells (intracellular acidosis). To compensate, the kidneys secrete excess H+ (instead of K+) into the lumen in exchange for Na+. This results in the excretion of acidic urine despite the patient having systemic [[metabolic alkalosis]]—a condition known as **paradoxic aciduria**. |
| **Blood pCO2** | An increase in pCO2 (as in [[respiratory acidosis]]) accelerates intracellular H2CO3 formation, driving increased H+ secretion and enhanced HCO3- reabsorption. |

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
