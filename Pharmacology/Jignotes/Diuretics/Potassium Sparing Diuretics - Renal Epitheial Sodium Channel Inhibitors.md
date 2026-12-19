---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 653
---
# Potassium Sparing Diuretics - Renal Epitheial Sodium Channel Inhibitors

### Renal Epithelial Sodium Channel Inhibitors (ENaC Inhibitors)

[[Potassium-sparing diuretics]] are a class of diuretics that act primarily in the collecting tubule to inhibit sodium reabsorption and reduce potassium excretion. This class is broadly subdivided into two distinct mechanisms of action: aldosterone antagonists and epithelial sodium channel blockers. 

#### Primary Drugs in this Class
1. **Amiloride** (Usual daily dose: 5–10 mg)
2. **Triamterene** (Usual daily dose: 100–300 mg)

#### Mechanism of Action
*   **Direct Channel Blockade:** These agents directly inhibit the apical epithelial sodium channels (**ENaC**) located in the distal segments of the renal tubule, specifically the [[distal convoluted tubule]] and the [[collecting duct]].
*   **Loss of Electrical Gradient:** Normally, the reabsorption of [[sodium]] via ENaC creates a lumen-negative electrical potential that drives the secretion of [[potassium]] and [[Chemical acid-base buffer systems|hydrogen ions]] into the urine. By blocking sodium reabsorption, these drugs abolish this electrical gradient.
*   **Potassium Sparing Effect:** As a result of the reduced electrical driving force, the excretion of potassium and [[magnesium]] is significantly decreased.
*   *Note:* These agents are considered weak diuretics on their own since the vast majority of sodium is already reabsorbed proximal to their site of action.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of epithelial sodium channel inhibitors in the collecting duct, illustrating the blockade of apical sodium channels leading to decreased potassium and hydrogen ion secretion

#### Therapeutic Indications
*   **Prevention of [[Hypokalemia]]:** They are most frequently prescribed in combination with [[thiazide diuretics]] or [[loop diuretics]] (which are known to cause potassium wasting and magnesium wasting) to maintain normal serum potassium levels during the treatment of [[Systemic hypertension|hypertension]] and [[edema]].
*   **[[Regulation of ECF volume#Liddle Syndrome|Liddle Syndrome]]:** Amiloride is the specific treatment for this rare genetic disorder, which is characterized by hyperactive ENaC channels.
*   **Lithium-Induced Nephrogenic Diabetes Insipidus:** Amiloride is uniquely beneficial in safely managing polyuria and [[nephrogenic diabetes insipidus]] associated with chronic lithium therapy. It works by blocking the entry of [[lithium]] into the distal tubule cells through ENaC.

> **Mnemonic for Potassium-Sparing Diuretics (ENaC inhibitors):**
> **"T-A-K"**
> **T**riamterene
> **A**miloride
> Keep (**K** = Potassium) inside the body!

#### Adverse Effects and Contraindications
*   **[[Hyperkalemia]]:** The most prominent and dangerous adverse effect is elevated serum potassium, which can lead to life-threatening [[cardiac arrhythmias]]. 
    *   They must be avoided or used with extreme caution in patients with severe renal dysfunction.
    *   They should not be combined with other potassium-sparing diuretics, potassium supplements, or drugs that increase potassium levels like [[ACE Inhibitors|angiotensin-converting enzyme inhibitors]] (ACE inhibitors).
*   **[[Metabolic Acidosis]]:** Due to the concurrent reduction in hydrogen ion secretion, these drugs can induce a mild metabolic acidosis.
*   **Muscle Cramps:** Triamterene therapy has been specifically associated with the development of muscle cramps.

#### Summary Comparison of ENaC Inhibitors

| Drug | Usual Daily Dose | Notable Specific Side Effects / Uses |
| :--- | :--- | :--- |
| **Amiloride** | 5–10 mg | Drug of choice for Liddle syndrome and lithium-induced nephrogenic diabetes insipidus |
| **Triamterene** | 100–300 mg | Specifically associated with muscle cramps |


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
