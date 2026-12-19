---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 645
---

# Thiazide-Like Diuretics

Thiazide-like diuretics are a class of medications that lack the defining benzothiadiazine chemical structure of true [[thiazide diuretics]] but possess an identical pharmacodynamic profile. They are frequently utilized for cardiovascular and renal conditions.

#### Mechanism of Action
*   **Site of Action**: They primarily act on the early distal convoluted tubule (DCT) of the [[nephron]].
*   **Target**: They competitively inhibit the luminal **Na+-Cl- symporter** (NCC).
*   **Action**: By blocking this transporter, they prevent the reabsorption of [[sodium]] and chloride, leading to increased urinary excretion of these ions along with water.
*   **Calcium Handling**: They enhance the reabsorption of [[calcium]] in the DCT, which decreases urinary calcium excretion (differentiating them from [[loop diuretics]]).

#### Key Drugs in the Class
1. **[[Chlorthalidone]]**
   *   **Pharmacokinetics**: It is the longest-acting drug in this class, with a duration of action ranging from 24 to 72 hours.
   *   **Clinical Pearl**: It is widely considered the preferred thiazide-type diuretic for the management of [[Systemic hypertension|hypertension]] due to its proven efficacy in reducing cardiovascular events.

2. **[[Metolazone]]**
   *   **Pharmacokinetics**: Highly potent compared to other thiazides.
   *   **Clinical Pearl**: Unlike most thiazides, metolazone remains effective even in patients with a low glomerular filtration rate (GFR < 30–40 mL/min). 
   *   **Combination Therapy**: It is frequently used in combination with loop diuretics (like [[furosemide]]) to provide "sequential nephron blockade" in patients with refractory edema or [[Heart failure|congestive heart failure]].

3. **[[Indapamide]]**
   *   **Pharmacokinetics**: Primarily undergoes hepatic excretion and has minimal renal excretion.
   *   **Clinical Pearl**: It is an effective antihypertensive agent at doses that cause very little diuresis. It is notable for having a minimal adverse metabolic profile (less risk of hypokalemia or lipid disturbances) compared to other thiazides.

4. **Other Agents**
   *   [[Xipamide]]
   *   Quinethazone

#### Therapeutic Uses
*   **Hypertension**: Used as first-line monotherapy or in combination with other agents (like ACE inhibitors or [[calcium channel blockers]]) for essential hypertension.
*   **[[Edema]]**: Management of fluid retention associated with congestive heart failure, [[Primary Biliary Cirrhosis|liver cirrhosis]], and [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]].
*   **Calcium Nephrolithiasis** (Kidney Stones): Because they decrease urinary calcium excretion, they are used to prevent recurrent calcium-containing renal stones in patients with idiopathic hypercalciuria.
*   **[[Nephrogenic Diabetes Insipidus]]**: Paradoxically used to reduce urine volume in patients unresponsive to [[antidiuretic hormone]].

#### Adverse Effects
The adverse effect profile of thiazide-like diuretics is identical to that of classical thiazide diuretics. 

*Mnemonic for adverse effects: Remember they cause **"Hyper GLUC"** and **"Hypo"** for the rest of the electrolytes.*

**Hypo- states (Depletion):**
*   **[[Hypokalemia]]**: Increased sodium delivery to the collecting duct stimulates potassium excretion. This can increase the risk of [[cardiac arrhythmias]] and digoxin toxicity.
*   **[[Hyponatremia]]**: Due to sodium loss and intact urinary concentrating mechanisms.
*   **[[Hypomagnesemia]]**: Increased renal excretion of magnesium.

**Hyper- states (Retention/Elevation):**
*   **HyperGlycemia**: Due to reduced insulin release and decreased tissue sensitivity to insulin.
*   **HyperLipidemia**: Modest increases in serum [[cholesterol]] and [[triglycerides]].
*   **HyperUricemia**: They compete with uric acid for secretion in the proximal tubule, which can precipitate attacks of gout.
*   **HyperCalcemia**: Decreased calcium excretion (useful therapeutically, but an adverse effect if levels become too high).

**Other Effects:**
*   **[[Metabolic alkalosis]]**: Often accompanies hypokalemia due to increased hydrogen ion excretion.
*   **Allergic reactions**: Cross-reactivity in patients with severe sulfonamide hypersensitivity is a theoretical risk, as they contain a sulfonamide moiety.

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
