---
status: pending
tags: []
subject: Pharmacology
topic: Corticosteroids
up: 277
---

# Mineralocorticoids

**Mineralocorticoids** are a class of corticosteroids synthesized and secreted primarily by the [[zona glomerulosa]] of the [[adrenal cortex]]. Their primary physiological role is the regulation of electrolyte and fluid balance in the body. 

> [!warning] Diagram Alert
> cross-section of the adrenal gland showing the cortex layers (zona glomerulosa, zona fasciculata, zona reticularis) and the medulla, highlighting aldosterone secretion from the outermost layer

#### Physiology and Mechanism of Action
*   **Endogenous Hormone:** The principal natural mineralocorticoid in humans is **[[aldosterone]]**. 
*   **Target Receptors:** They act on intracellular **mineralocorticoid receptors** (**MRs**) found predominantly in the [[kidney]] (specifically the [[distal convoluted tubule]] and [[collecting duct]]), as well as in the colon, [[heart]], [[hippocampus]], and sweat glands.
*   **Core Actions:**
    1.  **Sodium retention**: Stimulates the reabsorption of sodium ions (Na+) back into the bloodstream.
    2.  **Water retention**: Because water follows sodium osmotically, it leads to an expansion of the [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]].
    3.  **Potassium excretion**: Increases the secretion and elimination of potassium ions (K+) into the urine.
    4.  **Hydrogen ion excretion**: Promotes the loss of [[Chemical acid-base buffer systems|hydrogen ions]] (H+) in exchange for sodium.

> **Mnemonic for Adrenal Cortex Zones and Secretions:**
> **"GFR corresponds to Salt, Sugar, Sex"**
> *   **G**lomerulosa $\rightarrow$ **Salt** (Mineralocorticoids like aldosterone)
> *   **F**asciculata $\rightarrow$ **Sugar** ([[Glucocorticoids]] like [[cortisol]])
> *   **R**eticularis $\rightarrow$ **Sex** ([[Androgens]])

#### Pathophysiology
Alterations in aldosterone levels lead to distinct clinical syndromes due to the profound effect on electrolyte balance:

*   **Excess Mineralocorticoid Activity (e.g., [[Primary Hyperaldosteronism|Hyperaldosteronism]]):**
    *   Results in excessive [[sodium]] and water retention, leading to **[[hypernatremia]]** and **[[Systemic hypertension|hypertension]]**.
    *   Excessive loss of [[potassium]] and hydrogen ions leads to **[[hypokalemia]]** and **[[metabolic alkalosis]]**.
*   **Mineralocorticoid Deficiency:**
    *   Most commonly seen in **[[adrenocortical hypofunction - Addison's disease|Addison's disease]]** (primary adrenocortical insufficiency), necessitating lifelong replacement therapy.

#### Pharmacological Agents

While natural and synthetic corticosteroids often possess overlapping glucocorticoid and mineralocorticoid properties, specific synthetic preparations are designed for selective action. 

##### 1. Mineralocorticoid Agonists
These drugs are used for replacement therapy in deficiency states.

*   **Aldosterone**: The natural hormone is not used therapeutically because it is not effective orally and has a very short half-life.
*   **Fludrocortisone**: 
    *   A highly potent synthetic corticosteroid with predominantly mineralocorticoid properties (though it possesses some glucocorticoid activity).
    *   **Clinical Use:** It is the drug of choice for replacement therapy in aldosterone deficiency conditions, such as **Addison's disease** and [[congenital adrenal hyperplasia]].
*   **Desoxycorticosterone (DOCA)**: Another agent with sodium- and water-retaining properties, though largely replaced by fludrocortisone in modern clinical practice.

##### 2. Mineralocorticoid Antagonists
These drugs act as competitive antagonists at the mineralocorticoid receptor, blocking the effects of aldosterone. They are primarily used as [[potassium-sparing diuretics]].

*   **Spironolactone**: 
    *   Blocks aldosterone receptors in the collecting duct.
    *   **Clinical Uses:** Used in refractory hypertension, cirrhotic edema, [[heart failure]], and primary aldosteronism. 
    *   **Adverse Effects:** Can cause [[hyperkalemia]], [[metabolic acidosis]], and anti-androgenic effects like [[gynecomastia]].
*   **Eplerenone**: 
    *   A newer, more selective aldosterone antagonist.
    *   Has fewer endocrine side effects (like gynecomastia) compared to spironolactone.

#### Summary Table: Agonists vs. Antagonists

| Drug Class | Examples | Mechanism | Clinical Indications |
| :--- | :--- | :--- | :--- |
| **Mineralocorticoid Agonists** | Fludrocortisone, Desoxycorticosterone | Mimic aldosterone to increase Na+ reabsorption and K+/H+ excretion. | Addison's disease, Congenital adrenal hyperplasia. |
| **Mineralocorticoid Antagonists** | Spironolactone, Eplerenone | Competitively block the mineralocorticoid receptor to promote Na+ excretion and K+ retention. | Heart failure, hyperaldosteronism, hypertension, [[edema]]. |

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
