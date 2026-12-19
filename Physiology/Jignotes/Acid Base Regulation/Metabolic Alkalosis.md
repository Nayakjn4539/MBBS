---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 382
---

# Metabolic Alkalosis

### Definition and Overview
Metabolic Alkalosis is a primary acid-base disorder characterized by an elevation in blood pH (> 7.45) resulting from a primary increase in the concentration of extracellular plasma bicarbonate ($HCO_3^-$) or a primary loss of [[Chemical acid-base buffer systems|hydrogen ions]] ($H^+$). 

### Etiology and Classification
Based on the underlying pathophysiology and the response to saline administration, Metabolic Alkalosis is broadly categorized into three main types:

**1. Saline Responsive Alkalosis**
This is the most common form, characterized by a urinary chloride level of less than 10 mM/L. It occurs due to the loss of $H^+$ and chloride, usually accompanied by ECF contraction and hypovolemia. It can present with normal or raised blood pressure. 
*   **Common Causes**: 
    *   Excessive vomiting or gastric aspiration (leads to major loss of gastric acid/HCl).
    *   Pyloric obstruction or duodenal obstruction.
    *   Prolonged administration of [[Classification and mechanism of action of diuretics|diuretics]] (e.g., loop or thiazide diuretics) leading to diuretic abuse.
    *   [[Cystic fibrosis]].
    *   Post-hypercapnia.
*   **Pathophysiology**: Loss of fluid creates hypovolemia and a loss of sodium, chloride, and $H^+$ ions. This reduction in fluid concentrates the remaining $HCO_3^-$ in the blood, leading to a state known as contraction alkalosis. The hypovolemia stimulates the kidneys to activate the [[renin-angiotensin-aldosterone system]] (RAAS), which aggressively attempts to reabsorb sodium and water at the expense of further $H^+$ and potassium loss in the urine, maintaining the alkalotic state.

**2. Saline Resistant Alkalosis**
This form does not correct with normal saline infusion and is characterized by a high urinary chloride level. 
*   **Common Causes**: Conditions associated with mineralocorticoid excess, such as severe [[Primary Hyperaldosteronism|hyperaldosteronism]] and severe [[hypokalemia]]. 

**3. Exogenous Base-Load Alkalosis**
*   **Common Causes**: Excess administration of bicarbonate therapy (e.g., post-treatment of organic acidosis) or ingestion of exogenous organic bases.

### Compensatory Mechanisms
The body attempts to defend against the rising pH utilizing multiple buffering and physiological systems:

*   **Chemical Buffering**: Intracellular and extracellular buffers immediately combine with excess base to mitigate severe pH shifts.
*   **Respiratory Compensation**: The rise in blood pH depresses the respiratory center, leading to hypoventilation (decreased rate and depth of breathing). This reduces alveolar ventilation, washing out less $CO_2$, and leading to $CO_2$ retention in the blood (increased $pCO_2$). The retained $CO_2$ shifts the carbonic acid-bicarbonate buffer system to generate more $H^+$, lowering the pH back toward the normal range.
*   **Renal Compensation**: In a healthy kidney, the response to metabolic alkalosis involves a decrease in hydrogen ion secretion and a subsequent decrease in bicarbonate reabsorption within the renal tubules. This allows the excess $HCO_3^-$ to be excreted in the urine. However, paradoxically, if the patient is suffering from severe volume depletion or hypokalemia, the kidneys prioritize volume and potassium preservation, which continues to drive $H^+$ secretion and prevents the excretion of the excess bicarbonate.

### Diagnostic Findings

| Parameter | Uncompensated Metabolic Alkalosis | Compensated Metabolic Alkalosis |
| :--- | :--- | :--- |
| **Blood pH** | Elevated (> 7.45) | High-Normal to Slightly Elevated |
| **Plasma $HCO_3^-$** | Elevated (Primary change) | Elevated (Primary change) |
| **Arterial $pCO_2$** | Normal | Elevated (Compensatory change) |

*Note: Arterial blood gas (ABG) analyses are interpreted using an acid-base nomogram, where the intersection of pH, $pCO_2$, and $HCO_3^-$ values indicate the specific primary disorder and the degree of compensation.*

> [!warning] Diagram Alert
> Acid-base nomogram graph plotting pH against pCO2 and Bicarbonate, highlighting the zone for Metabolic Alkalosis with respiratory compensation

### Mnemonic for Causes
To remember the common causes of Metabolic Alkalosis, remember **"VHD" (Very High pH)**:
*   **V**omiting (loss of gastric acid)
*   **H**yperaldosteronism (loss of $H^+$ and $K^+$ in urine)
*   **D**iuretics (loop and thiazides leading to contraction alkalosis)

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
