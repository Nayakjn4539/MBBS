---
status: pending
tags: []
subject: Physiology
topic: Diuretics
up: 386
---

### Loop Diuretics

**Overview & Examples**
*   **Definition:** Loop diuretics are a class of potent diuretic medications primarily utilized to rapidly and significantly reduce [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]].
*   **Example:** [[Furosemide]] is the most commonly prescribed medication in this class.

**Mechanism of Action**
*   **Target Site:** These drugs exert their primary effect on the thick ascending limb of the [[loop of Henle]] in the [[kidney]].
*   **Transporter Inhibition:** Loop diuretics actively inhibit the Na+/K+/2Cl- cotransporter (encoded by the *SLC12A1* gene) located on the apical membrane of the tubular epithelial cells. 
*   **Osmotic Effect:** Under physiological conditions, the thick ascending limb reabsorbs solutes in excess of water, a process absolutely critical for generating and maintaining the hyperosmolality of the [[medullary interstitium]]. By blocking this transporter, loop diuretics disrupt the countercurrent multiplier system, preventing the concentration of urine and trapping solutes in the tubular lumen, which pulls water with it via osmosis.

> [!warning] Diagram Alert
> Cellular mechanism of action of loop diuretics in the thick ascending limb showing the Na+/K+/2Cl- cotransporter blocked by furosemide on the apical membrane

**Physiological Effects**
*   **Profound Diuresis:** They are extremely efficacious; administration can increase urine output by more than 20-fold within just a few minutes of action.
*   **Calciuria:** Because the reabsorption of sodium, potassium, and chloride is halted, the normal positive lumen potential (which normally drives the paracellular reabsorption of calcium and magnesium) is dissipated. This results in the loss of calcium in the urine, clinically referred to as calciuria.

**Clinical Indications**

| Indication | Pathophysiological Rationale |
| :--- | :--- |
| **[[Edema]]** | Highly effective in mobilizing excess fluid in edematous states (such as [[Heart failure\|congestive heart failure]]) by promoting rapid renal excretion of water and reducing extracellular fluid volume. |
| **[[Cardiovascular Diseases\|Hypertension]]** | Assists in lowering elevated [[blood pressure]] by decreasing overall fluid volume and vascular resistance. |

**Compensatory Responses & Side Effects**
*   The massive fluid loss induced by loop diuretics causes a rapid decline in extracellular fluid volume. 
*   Within a few days of starting therapy, the body initiates strong compensatory mechanisms to prevent fatal volume depletion. The drop in volume naturally reduces arterial pressure and the glomerular filtration rate.
*   This state of relative hypovolemia triggers a compensatory increase in renin secretion, subsequently increasing angiotensin II formation.
*   These compensatory pathways eventually override the chronic effects of the loop diuretic on urine output, creating a new steady-state where fluid intake matches fluid output, but at a safely reduced extracellular fluid volume and blood pressure.

**Mnemonic**
To remember the ions lost when using Loop Diuretics, remember: **L-O-O-P**
*   **L**oses
*   **O**utput
*   **O**f
*   **P**otassium (as well as Sodium, Chloride, and Calcium!)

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
