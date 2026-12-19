---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 637
---
# Metabolic Alkalosis

**Metabolic Alkalosis** is a primary acid-base disorder characterized by an abnormal rise in [[Acid Base Equillibrium|blood pH]] (> 7.45) due to a primary excess of bicarbonate ($HCO_3^-$) in the [[extracellular fluid]] or a primary loss of [[Chemical acid-base buffer systems\|hydrogen ions]] ($H^+$). 

*   **Primary Defect:** Increase in plasma bicarbonate concentration.
*   **Ratio:** The ratio of $[HCO_3^-]$ to $[H_2CO_3]$ becomes greater than **20:1**.

---

### Etiology and Causes

The causes of metabolic alkalosis can be broadly classified into either a loss of acid or a gain of base. 

**Mnemonic to remember causes of Metabolic Alkalosis: VOMIT**
*   **V** - Vomiting (severe and prolonged) / Volume contraction
*   **O** - Overuse of antacids (Milk-alkali syndrome)
*   **M** - Mineralocorticoid excess (Conn's syndrome, Cushing's syndrome)
*   **I** - Iatrogenic (massive blood transfusion with citrate, IV bicarbonate)
*   **T** - Thiazide and Loop [[Classification and mechanism of action of diuretics|diuretics]]

#### 1. Loss of Acid ($H^+$)
*   **Gastrointestinal Loss:** Prolonged and severe vomiting or nasogastric aspiration leads to a massive loss of [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) and chloride ions from the stomach.
*   **Renal Loss:** Use of [[loop diuretics]] or [[thiazide diuretics]] block the reabsorption of sodium and chloride, leading to increased distal delivery of sodium and subsequent $H^+$ and $K^+$ wasting.

#### 2. Excess Base Gain
*   **Exogenous Alkali:** Therapeutic administration of large doses of [[sodium bicarbonate]] or prolonged intake of antacids for peptic ulcers.
*   **Massive Blood Transfusion:** [[Sodium citrate]] used as an anticoagulant in stored blood is metabolized to bicarbonate by the liver.

#### 3. Potassium Depletion ([[Hypokalemia]])
*   Severe potassium depletion causes an intracellular shift of $H^+$ to replace missing $K^+$. 
*   In the renal tubules, $H^+$ is secreted in exchange for $Na^+$ reabsorption instead of $K^+$, leading to increased acid excretion despite systemic alkalosis.

#### 4. Endocrine Causes
*   **[[Primary Hyperaldosteronism\|Hyperaldosteronism]] (Conn's syndrome)** and **[[Cushing Syndrome|Cushing's syndrome]]**: Excess mineralocorticoid activity promotes enhanced renal retention of $Na^+$ in exchange for increased excretion of $K^+$ and $H^+$.

---

### Subclassification of Metabolic Alkalosis

Based on urinary chloride levels, metabolic alkalosis is clinically divided into two major types:

| Feature | Chloride Responsive Alkalosis | Chloride Resistant Alkalosis |
| :--- | :--- | :--- |
| **Urinary Chloride** | $< 10$ mmol/L | $> 20$ mmol/L |
| **Volume Status** | Hypovolemia (Volume contracted) | Hypervolemia or Euvolemic |
| **Common Causes** | Prolonged vomiting, nasogastric suction, prior diuretic therapy | Hyperaldosteronism, Cushing's syndrome, severe hypokalemia, Bartter's syndrome |
| **Pathophysiology** | Associated with $Cl^-$, $K^+$, and fluid loss. Kidneys avidly reabsorb $Na^+$ and $HCO_3^-$ | Defective renal $Cl^-$ reabsorption due to excess [[mineralocorticoids]] |
| **Treatment Response** | Responds well to intravenous normal saline (NaCl) | Does not respond to NaCl; requires correcting the underlying endocrine defect or $K^+$ |

---

### Compensatory Mechanisms

The body attempts to restore the $[HCO_3^-] / [H_2CO_3]$ ratio back to 20:1 through respiratory and renal adaptations.

> [!warning] Diagram Alert
> flowchart showing the respiratory and renal compensatory mechanisms in response to primary metabolic alkalosis

#### 1. Primary Compensation: Respiratory Mechanism
*   The elevated blood pH depresses the respiratory center in the medulla.
*   This leads to **hypoventilation** (shallow and irregular breathing).
*   Decreased alveolar ventilation causes retention of carbon dioxide ($CO_2$), thereby increasing the partial pressure of $CO_2$ ($pCO_2$) and carbonic acid ($H_2CO_3$) levels in the blood.
*   *Limitation:* Respiratory compensation is often incomplete because severe hypoventilation leads to [[hypoxia]], which eventually overrides the alkalosis and stimulates respiration. $pCO_2$ rarely rises above 55 mmHg.

#### 2. Secondary Compensation: Renal Mechanism
*   **Decreased $H^+$ Secretion:** The renal tubular cells decrease the $H^+$-$Na^+$ exchange.
*   **Increased Bicarbonate Excretion:** Decreased $H^+$ availability leads to diminished reabsorption of filtered $HCO_3^-$, allowing excess alkali to be excreted in the urine.
*   **Decreased Ammonia Formation:** Glutaminase activity decreases, leading to reduced ammonium ion ($NH_4^+$) excretion.
*   **Increased Potassium Excretion:** To conserve $H^+$, the kidneys excrete more $K^+$, which can precipitate or worsen hypokalemia.

---

### Biochemical Characteristics and Stages of Compensation

| Stage | Blood pH | Primary Change ($HCO_3^-$) | Compensatory Change ($pCO_2$) | Ratio ($HCO_3^-$ / $H_2CO_3$) |
| :--- | :--- | :--- | :--- | :--- |
| **Uncompensated** | Increased ($> 7.45$) | Markedly Increased | Normal | $> 20:1$ |
| **Partially Compensated**| Increased ($> 7.45$) | Markedly Increased | Increased | $> 20:1$ (but closer to 20 than uncompensated) |
| **Fully Compensated** | Normal ($7.35 - 7.45$) | Increased | Increased | $20:1$ |

---

### Clinical Features

*   **Neuromuscular Hyperexcitability:** Alkalosis causes an increase in the negative charge on [[plasma proteins]] (like [[albumin]]), leading to increased binding of calcium ions. This results in a decrease in free ionized calcium (without changing total serum calcium), precipitating **tetany**, muscle cramps, tingling, and paresthesia.
*   **Cardiac Arrhythmias:** Driven primarily by the associated hypokalemia.
*   **Respiratory Changes:** Hypoventilation as a compensatory mechanism.
*   **Paradoxical Aciduria:** In cases of severe hypokalemia accompanied by metabolic alkalosis, the intracellular compartment becomes acidic as $K^+$ exits the cell and $H^+$ enters. The renal tubular cells, perceiving an intracellular acidosis, actively secrete $H^+$ into the urine. This leads to the paradoxical excretion of an acidic urine despite a systemic blood alkalosis.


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
