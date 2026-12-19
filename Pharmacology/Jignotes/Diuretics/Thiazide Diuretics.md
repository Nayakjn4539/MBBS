---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 641
---
# Thiazide Diuretics

### Overview and Classification
Thiazide diuretics are a class of medium-ceiling diuretics primarily used to reduce blood volume and blood pressure. 

Important drugs in this class include:
*   **Thiazide type**: [[Hydrochlorothiazide]], chlorothiazide.
*   **Thiazide-like**: [[Chlorthalidone]], [[indapamide]], [[metolazone]], [[xipamide]]. 
    *   *Specific features*: Chlorthalidone is notable for being the longest-acting thiazide-like agent. Indapamide undergoes hepatic excretion and has minimal metabolic effects at antihypertensive doses.

### Mechanism of Action
Thiazide diuretics exert their primary action in the kidneys.
*   **Site of Action**: They act on the early distal convoluted tubule (DCT).
*   **Target**: They inhibit the Na+-Cl- symporter (cotransporter) on the luminal membrane. 
*   **Result**: By blocking this transporter, they decrease the reabsorption of sodium and chloride, leading to increased excretion of sodium, chloride, and water.
*   **Hemodynamic Effects**: Initially, the increased sodium and water excretion causes a decrease in extracellular volume, resulting in reduced [[cardiac output]] and renal blood flow. With long-term treatment, plasma volume approaches normal levels, but the hypotensive effect persists due to a sustained decrease in peripheral vascular resistance.

> [!warning] Diagram Alert
> Illustration of a nephron highlighting the early distal convoluted tubule as the primary site of action for thiazide diuretics, showing the blocked Na+-Cl- symporter on the luminal membrane.

### Therapeutic Uses
Thiazide diuretics are widely used across multiple cardiovascular and renal conditions:
*   **[[Cardiovascular Diseases|Hypertension]]**: Used as first-line drug therapy for mild to moderate hypertension, unless there are compelling reasons to choose another agent.
*   **Congestive heart failure (CHF)**: Utilized to manage [[edema]] associated with heart failure. In advanced cases, they are often combined with [[loop diuretics]] for a synergistic effect known as sequential blockade.
*   **Calcium nephrolithiasis (Idiopathic hypercalciuria)**: Thiazides are highly beneficial for recurrent calcium kidney stones because they reduce the urinary excretion of calcium.
*   **[[Nephrogenic diabetes insipidus]]**: Used paradoxically to reduce urine volume in this condition.
*   **Other Edematous States**: Used in [[Primary Biliary Cirrhosis|liver cirrhosis]] and [[chronic kidney disease]].

### Adverse Effects
Thiazide diuretics can cause a variety of fluid, electrolyte, and metabolic disturbances.

**Mnemonic to remember Thiazide metabolic/electrolyte side effects:**
> **"Hyper GLUC and Hypo KNaMg"**
> *   **Hyper**glycemia, **Hyper**lipidemia, **Hyper**uricemia, **Hyper**calcemia
> *   **Hypo**kalemia, **Hypo**natremia, **Hypo**magnesemia

| Category | Adverse Effect | Description & Clinical Implication |
| :--- | :--- | :--- |
| **Electrolyte Depletion** | [[Hypokalemia]] | Dose-dependent potassium loss. Can lead to life-threatening [[Ventricular Arrythmias#Ventricular Arrhythmias\|ventricular arrhythmias]] (e.g., torsades de pointes), especially in digitalized patients. |
| | [[Hyponatremia]] | Excessive sodium loss leading to low serum sodium levels. |
| | [[Hypomagnesemia]] | Magnesium depletion, which further increases the risk of [[cardiac arrhythmias]]. |
| **Electrolyte Retention** | [[Hypercalcemia]] | Thiazides decrease calcium excretion, raising serum calcium levels (unlike loop diuretics, which cause hypocalcemia). |
| **Metabolic Issues** | [[Gout and Hyperuricemia\|Hyperuricemia]] | Competes with uric acid for proximal tubular secretion and increases urate reabsorption, potentially precipitating acute gout. |
| | [[Diabetes Mellitus\|Hyperglycemia]] | Glucose intolerance can occur, requiring caution in patients with [[diabetes mellitus]]. |
| | [[Hyperlipidemia\|Dyslipidemia]] | May cause alterations in lipid profiles, though minimal with modern low-dose therapy. |
| **Other Effects** | [[Metabolic alkalosis]] | Occurs secondary to potassium and hydrogen ion loss in the urine. |
| | **Hypersensitivity** | Sulfonamide derivatives; can cause rashes, photosensitivity, and rarely blood dyscrasias. |
| | **Skin Cancers** | Hydrochlorothiazide specifically has been linked to an increased risk of [[squamous cell carcinoma]] and nonmelanoma [[basal cell carcinoma]] due to its photosensitizing effects. |

### Contraindications and Precautions
*   **Renal Impairment**: With the exception of metolazone and xipamide, thiazide diuretics are largely ineffective and not recommended in patients with inadequate kidney function (estimated glomerular filtration rate < 30 mL/min/m2).
*   **Co-morbidities**: Should be used with extreme caution in patients with a history of gout, hyponatremia, or diabetes mellitus due to the metabolic side effects.
*   **Drug Interactions**: 
    *   *[[Lithium]]*: Thiazides cause sodium depletion, which increases the proximal tubular reabsorption of lithium, greatly increasing the risk of lithium toxicity.
    *   *[[Digoxin]]*: Thiazide-induced hypokalemia increases the potential for digitalis toxicity and related arrhythmias.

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
