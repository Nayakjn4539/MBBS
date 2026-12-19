---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 634
---
# Alkalosis

Alkalosis is an abnormal physiological state in which a deficiency of protons (H+) or an excess of bicarbonate ions (HCO3−) raises the [[Blood|blood plasma]] pH above 7.45. It represents a state where the ratio of bicarbonate to carbonic acid exceeds the normal 20:1 ratio. If the pH rises above 7.55, it becomes highly dangerous, inducing neuromuscular hyperexcitability and tetany, and values above 7.6 can be fatal.

> [!warning] Diagram Alert
> Flowchart demonstrating the regulation of blood pH and the diverging pathways leading to metabolic and respiratory alkalosis

Broadly, Alkalosis is classified into two major types based on the primary etiology:
1.  **[[Metabolic Alkalosis]]**
2.  **[[Respiratory Alkalosis]]**

---

### 1. Metabolic Alkalosis
**Definition:** A primary excess of bicarbonate resulting in a rise in blood pH. It occurs when excess base is added to the body, base excretion is defective, or acid is excessively lost. 

#### Causes
*   **Loss of Acid:** Severe and prolonged vomiting or nasogastric aspiration causes a massive loss of gastric juice (which contains HCl). This leads to hypochloremic alkalosis.
*   **Excessive Base Intake (Exogenous Base):** Therapeutic administration of large doses of alkali (e.g., for [[Peptic Ulcer Disease\|peptic ulcer]]), massive [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] (due to [[sodium citrate]] overload), or milk-alkali syndrome.
*   **Potassium Depletion ([[Hypokalemia]]):** Hypokalemia forces potassium to move from the [[extracellular fluid]] into the cells in exchange for hydrogen ions. Simultaneously, the kidneys attempt to conserve K+ by secreting H+ into the urine. This leads to an acidic urine despite systemic alkalosis, a condition known as **paradoxic aciduria**.
*   **Excessive Mineralocorticoids:** Conditions like [[Primary Hyperaldosteronism|Conn's syndrome]] (primary hyperaldosteronism) and [[Cushing Syndrome|Cushing's syndrome]] lead to excessive sodium retention at the expense of potassium and hydrogen ion loss in the renal tubules.
*   **Diuretic Therapy:** Loop diuretics block the reabsorption of Na+, K+, and Cl−, causing volume contraction and secondary hyperaldosteronism, which wastes H+ and K+.

#### Sub-classification of Metabolic Alkalosis
| Type | Urinary Chloride | Common Causes | Characteristics |
| :--- | :--- | :--- | :--- |
| **Chloride responsive alkalosis** | < 10 mmol/L | Prolonged vomiting, nasogastric suction, loop diuretics | Associated with hypovolemia. Responds well to the administration of sodium chloride (NaCl) and fluids. |
| **Chloride resistant alkalosis** | > 20 mmol/L | Hyperaldosteronism, Cushing's syndrome, severe potassium depletion, Bartter's syndrome | Defective renal Cl− reabsorption. Involves excess mineralocorticoid activity causing sodium retention with H+ and K+ wasting. Does not respond to NaCl alone. |

#### Clinical Features
*   **Hypoventilation:** The respiratory center is depressed by high pH in an attempt to retain carbon dioxide.
*   **Tetany:** Alkaline pH increases the negative charge on [[plasma proteins]] (like [[albumin]]), leading to increased binding of ionized calcium. This causes a decrease in **ionized calcium**, triggering muscle cramps, paresthesia, and carpopedal spasm (alkalotic tetany) even if total serum calcium is normal.

#### Compensatory Mechanisms
1.  **Primary (Respiratory):** *Hypoventilation.* High pH depresses the respiratory center to retain CO2 and increase carbonic acid levels to normalize the ratio. *Note: This is limited by the hypoxic drive (PaCO2 rarely rises above 55 mm Hg).*
2.  **Secondary (Renal):** The kidneys increase the excretion of bicarbonate (replacing Cl- in urine), decrease acid excretion, and diminish ammonia formation. 

---

### 2. Respiratory Alkalosis
**Definition:** A primary deficit of carbonic acid (H2CO3) or a primary decrease in PaCO2 (hypocapnia) resulting strictly from hyperventilation that washes out CO2 from the lungs.

#### Causes
**Mnemonic:** to remember the causes of Respiratory Alkalosis, think of the word **"WASH"**ing out CO2:
*   **W**orking at high temperatures / Fever
*   **A**nxiety / Hysteria / High **A**ltitude (hypoxic stimulation of respiration)
*   **S**alicylate poisoning (early stages directly stimulate the respiratory center)
*   **H**ead injury / CNS diseases (e.g., meningitis, [[Rabies|encephalitis]], or raised intracranial pressure)

#### Clinical Features
*   Similar to metabolic alkalosis, patients experience muscle cramps, tingling, and paresthesia secondary to decreased ionized calcium (alkalotic tetany). 
*   Lightheadedness and confusion due to cerebral vasoconstriction induced by low PaCO2.

#### Compensatory Mechanisms
1.  **Primary (Renal):** This is the major compensatory mechanism since the primary defect is respiratory. The kidneys adapt by:
    *   Decreasing H+ secretion.
    *   Decreasing bicarbonate reabsorption (increased excretion of alkali).
    *   Decreasing ammonia formation and titratable acidity in urine.
    *   Retaining chloride ions in the blood.
2.  **Secondary:** The high pH and low pCO2 eventually attempt to depress the respiratory center, though this is often overridden by the primary pathology causing the hyperventilation.

---

### Tabular Comparison: Metabolic Alkalosis vs. Respiratory Alkalosis

| Feature | Metabolic Alkalosis | Respiratory Alkalosis |
| :--- | :--- | :--- |
| **Primary Defect** | Primary bicarbonate excess | Primary carbonic acid (CO2) deficit |
| **Blood pH** | Increased | Increased |
| **Primary Compensation** | Respiratory (Hypoventilation to retain CO2) | Renal (Increased excretion of HCO3− and reduced acid excretion) |
| **Uncompensated Phase** | HCO3− ↑, pCO2 Normal, pH ↑ | HCO3− Normal, pCO2 ↓, pH ↑ |
| **Compensated Phase** | HCO3− ↑, pCO2 ↑ (proportionate) | HCO3− ↓, pCO2 ↓ (proportionate) |
| **Urine pH** | Alkaline (unless accompanied by severe hypokalemia causing paradoxic aciduria) | Alkaline |
| **Urine Ammonia** | Decreased | Decreased |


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
