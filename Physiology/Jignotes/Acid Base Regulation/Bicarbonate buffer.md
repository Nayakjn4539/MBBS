---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 372
---

# Bicarbonate buffer

### [[Bicarbonate Buffer|Bicarbonate Buffer System]]

The bicarbonate buffer system is the primary and most important buffer system in the [[extracellular fluid]] (ECF). It serves as the body's first line of defense against sudden changes in [[Acid Base Equillibrium|blood pH]], actively working to maintain the narrow physiological pH range of 7.35 to 7.45.

#### Components of the Buffer System
A buffer typically consists of a weak acid and its conjugate base. In this system:
*   **Weak Acid:** Carbonic acid ($H_2CO_3$), formed by the hydration of dissolved carbon dioxide ($CO_2$).
*   **Conjugate Base:** Bicarbonate ion ($HCO_3^-$), primarily present as [[sodium bicarbonate]] ($NaHCO_3$) in the ECF.

#### The Chemical Reaction
The function of the bicarbonate buffer system is defined by the following reversible reaction:
$$CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-$$
*   The first step (hydration of $CO_2$) is extremely slow in plasma but is rapidly catalyzed inside [[Red Cells|erythrocytes]] and renal tubular cells by the enzyme carbonic anhydrase.
*   The second step is the rapid dissociation of carbonic acid into a hydrogen ion ($H^+$) and a bicarbonate ion ($HCO_3^-$).

> [!warning] Diagram Alert
> Chemical reaction flowchart of the bicarbonate buffer system, illustrating the conversion of CO2 and water to carbonic acid catalyzed by carbonic anhydrase, and its subsequent dissociation into hydrogen and bicarbonate ions

#### Henderson-Hasselbalch Equation
The efficiency and current state of the buffer system can be calculated using the Henderson-Hasselbalch equation. It relates the pH of the blood to the ratio of the base to the acid:
$$pH = pK + \log \frac{[HCO_3^-]}{[H_2CO_3]}$$

*   **pK value:** The $pK$ of the bicarbonate buffer system is 6.1.
*   **Physiological Ratio:** At a normal arterial blood pH of 7.4, the ratio of bicarbonate to dissolved $CO_2$ (which represents $H_2CO_3$) is **20:1**.
*   **Clinical Calculation:** Because dissolved $CO_2$ is proportional to the partial pressure of carbon dioxide ($PCO_2$), the equation is often written clinically as:
    $$pH = 6.1 + \log \frac{[HCO_3^-]}{0.03 \times PCO_2}$$

#### Why is the Bicarbonate Buffer System So Effective?
Chemically, a buffer is most effective when the pH of the solution is within $\pm 1$ unit of its $pK$. Given that the $pK$ of this system is 6.1 and the physiological pH is 7.4, it operates outside its optimal chemical buffering range. However, it is the most powerful physiological buffer due to the following reasons:
1.  **Open System Dynamics:** Unlike closed chemical buffers in a test tube, the human body is an open system.
2.  **Respiratory Regulation:** The concentration of the acid component ($CO_2$) is continuously regulated by the [[Examination of the Newborn#Respiratory System|respiratory system]]. Increased ventilation rapidly blows off excess $CO_2$, while hypoventilation retains it.
3.  **Renal Regulation:** The concentration of the base component ($HCO_3^-$) is carefully regulated by the renal system. The kidneys constantly filter and reabsorb bicarbonate, and they can generate "new" $HCO_3^-$ to replenish stores depleted by buffering non-volatile acids.

#### Bicarbonate Buffer Titration Curve
*   When the concentrations of $HCO_3^-$ and $CO_2$ are equal, the pH of the extracellular fluid equals the $pK$ (6.1).
*   Adding a strong acid to the system converts $HCO_3^-$ into dissolved $CO_2$, lowering the ratio and the pH.
*   Adding a strong base converts $CO_2$ into $HCO_3^-$, raising the ratio and the pH.

> [!warning] Diagram Alert
> Titration curve of the bicarbonate buffer system plotting pH against the percentage of buffer in the form of bicarbonate vs CO2, highlighting the pK at 6.1 and the normal physiological operating point at pH 7.4

#### Dual Organ Regulation of the Bicarbonate Buffer System

| Regulatory Organ | Buffered Component | Mechanism of Action | Response Time |
| :--- | :--- | :--- | :--- |
| **Lungs** | Carbon Dioxide ($CO_2$) | Regulates [[alveolar ventilation]] to expel or retain $CO_2$ (volatile acid) via the respiratory center. | Rapid (Minutes to hours) |
| **Kidneys** | Bicarbonate ($HCO_3^-$) | Reabsorbs filtered $HCO_3^-$; secretes $H^+$ into the tubules; generates new $HCO_3^-$ via ammoniagenesis and titratable acids. | Slow (Days) |

**Mnemonic:**
To remember the dynamic regulation of the Bicarbonate System, remember the **ABC**s of Acid-Base:
*   **A**lveoli blow off Acid ($CO_2$)
*   **B**uffer works in the Blood ($HCO_3^-$/$H_2CO_3$)
*   **C**onservation of Base ($HCO_3^-$) by the Kidneys

#### Clinical Application: Acid-Base Disorders
Because the pH relies on the ratio of $HCO_3^-$ to $PCO_2$, primary disturbances in either component lead to specific acid-base disorders:
1.  **[[Metabolic Acidosis]]:** A primary decrease in $[HCO_3^-]$ (e.g., due to severe diarrhea or [[diabetic ketoacidosis]]). The body compensates via hyperventilation to decrease $PCO_2$.
2.  **[[Metabolic Alkalosis]]:** A primary increase in $[HCO_3^-]$ (e.g., due to severe vomiting). The body compensates via hypoventilation to increase $PCO_2$.
3.  **[[Respiratory Acidosis]]:** A primary increase in $PCO_2$ (e.g., due to respiratory failure or [[Chronic Bronchitis|COPD]]). The kidneys compensate by increasing $HCO_3^-$ reabsorption and $H^+$ excretion.
4.  **[[Respiratory Alkalosis]]:** A primary decrease in $PCO_2$ (e.g., due to hyperventilation from anxiety or high altitude). The kidneys compensate by decreasing $HCO_3^-$ reabsorption.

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
