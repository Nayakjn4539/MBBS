---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 376
---

# Responses of Kidney in Acid-Base Disorders

> [!warning] Diagram Alert
> flowchart showing the mechanisms of hydrogen ion secretion, bicarbonate reabsorption, and ammoniagenesis in the renal tubules during acidosis and alkalosis

### Overview of Renal Acid-Base Regulation
The kidneys play a critical, long-term role in maintaining the normal [[Acid Base Equillibrium|blood pH]] (7.35-7.45) by managing the concentration of bicarbonate (HCO3â») and [[Chemical acid-base buffer systems\|hydrogen ions]] (Hâº) in the [[extracellular fluid]]. The renal system regulates acid-base balance through three primary mechanisms:
1. **Secretion of hydrogen ions** into the tubular lumen.
2. **Reabsorption of filtered bicarbonate** to prevent its loss in the urine.
3. **Production of new bicarbonate** via the excretion of titratable acid (primarily [[phosphate buffer]]) and ammonium (NH4âº).

Depending on the underlying disturbance, the renal tubules alter the rates of these three processes to compensate for the primary defect. 

---

### 1. Renal Response to [[Metabolic Acidosis]]
* **Primary Defect:** Decrease in plasma bicarbonate and a drop in blood pH. 
* **Physiological Goal:** Excrete the excess acid and generate new bicarbonate to restore buffer reserves.
* **Compensatory Mechanisms:**
  * **Complete Bicarbonate Reabsorption:** The filtered load of bicarbonate drops, allowing the secreted hydrogen ions to completely reabsorb all filtered HCO3â».
  * **Increased Hâº Secretion:** The low pH and increased intracellular acidity stimulate the sodium-hydrogen antiporter (NHE3) in the proximal tubule and the hydrogen-ATPase pumps in the Type A intercalated cells of the [[collecting duct]].
  * **Increased Titratable Acid Excretion:** Secreted Hâº is buffered by filtered [[phosphate]], forming H2PO4â» (titratable acid), which is excreted. Each Hâº excreted this way adds one new bicarbonate molecule to the blood.
  * **Enhanced Ammoniagenesis:** The proximal tubular cells upregulate the metabolism of [[glutamine]]. Each molecule of glutamine metabolized produces two molecules of ammonium (NH4âº) that are secreted into the urine and two molecules of new bicarbonate that enter the bloodstream. This is the most adaptable and powerful renal mechanism for eliminating chronic acid loads.
  * **Result:** Highly acidic urine (pH can drop to 4.5).

### 2. Renal Response to [[Respiratory Acidosis]]
* **Primary Defect:** Increase in partial pressure of carbon dioxide (PCO2) due to hypoventilation, leading to a drop in blood pH.
* **Physiological Goal:** Increase plasma bicarbonate to buffer the retained CO2.
* **Compensatory Mechanisms:**
  * High extracellular PCO2 causes CO2 to rapidly diffuse into the renal tubular cells.
  * Inside the cells, the enzyme carbonic anhydrase hydrates the excess CO2 to form H2CO3, which dissociates into Hâº and HCO3â».
  * This intracellular generation of Hâº heavily stimulates Hâº secretion into the tubular lumen across the entire [[nephron]].
  * The newly formed bicarbonate is transported across the basolateral membrane into the [[peritubular capillaries]].
  * **Result:** A marked increase in plasma bicarbonate (renal compensation) and highly acidic urine.

### 3. Renal Response to [[Metabolic Alkalosis]]
* **Primary Defect:** Increase in plasma bicarbonate and a rise in blood pH.
* **Physiological Goal:** Excrete the excess bicarbonate and retain Hâº.
* **Compensatory Mechanisms:**
  * **Decreased Hâº Secretion:** The decreased intracellular acidity directly suppresses Hâº secretion.
  * **Incomplete Bicarbonate Reabsorption:** Because the filtered load of bicarbonate far exceeds the limited amount of secreted Hâº available to neutralize it, the excess bicarbonate remains in the tubular fluid and is excreted in the urine.
  * **Decreased Ammoniagenesis and Titratable Acid Excretion:** Production of ammonium and excretion of phosphate buffer are heavily suppressed.
  * **Activation of Type B intercalated cells:** Located in the cortical collecting duct, these specialized cells reverse the usual transport polarity. They actively secrete bicarbonate into the tubular lumen via the pendrin transporter (Clâ»/HCO3â» exchanger) and reabsorb Hâº back into the blood via basolateral hydrogen-ATPase pumps.
  * **Result:** Alkaline urine (pH up to 8.0) and a gradual decrease in plasma bicarbonate.

### 4. Renal Response to [[Respiratory Alkalosis]]
* **Primary Defect:** Decrease in PCO2 due to hyperventilation, leading to a rise in blood pH.
* **Physiological Goal:** Decrease plasma bicarbonate to match the low PCO2.
* **Compensatory Mechanisms:**
  * The low PCO2 in the blood limits the intracellular availability of CO2 in the renal tubular cells.
  * Consequently, the carbonic anhydrase reaction produces less Hâº and HCO3â».
  * The reduced Hâº secretion means not enough Hâº is secreted to reabsorb the filtered bicarbonate.
  * Significant amounts of bicarbonate are lost in the urine.
  * **Result:** A compensatory decrease in plasma bicarbonate and alkaline urine.

---

### Mnemonic for Acid-Base Disorders
**ROME** helps you determine the primary defect before evaluating the renal compensation:
* **R**espiratory = **O**pposite (pH and PCO2 move in opposite directions).
* **M**etabolic = **E**qual (pH and HCO3â» move in the same direction).

---

### Summary of Acid-Base Disorders and Renal Compensation

| Disorder | Primary Defect | Renal Compensatory Response | Urine pH |
| :--- | :--- | :--- | :--- |
| **Metabolic Acidosis** | â†“ Plasma Bicarbonate | â†‘ Hâº secretion, â†‘ Ammoniagenesis, â†‘ Titratable acid excretion | Strongly Acidic (â†“) |
| **Respiratory Acidosis** | â†‘ PCO2 | â†‘ Hâº secretion, â†‘ generation of new Bicarbonate | Strongly Acidic (â†“) |
| **Metabolic Alkalosis** | â†‘ Plasma Bicarbonate | â†“ Hâº secretion, â†‘ Bicarbonate excretion via Type B intercalated cells | Strongly Alkaline (â†‘) |
| **Respiratory Alkalosis**| â†“ PCO2 | â†“ Hâº secretion, â†“ Bicarbonate reabsorption | Strongly Alkaline (â†‘) |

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
