---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 573
---

# Losartan

### Drug Class and Overview
Losartan belongs to the pharmacological class of medications known as **Angiotensin Receptor Blockers** (ARBs). It primarily acts on the **[[Renin-Angiotensin-Aldosterone System]]** (RAAS) to modulate [[blood pressure]] and fluid balance. 

> [!warning] Diagram Alert
> Flowchart illustrating the Renin-Angiotensin-Aldosterone System (RAAS) and the specific blockade site of AT1 receptors by Losartan

### Mechanism of Action
*   **Target Receptor:** Losartan acts as a selective and competitive antagonist at the **Angiotensin II Type 1 Receptor** (AT1 receptor).
*   **Physiological Effect:** By blocking the binding of **[[Angiotensin|Angiotensin II]]** to the AT1 receptor, it prevents potent vasoconstriction and inhibits the secretion of **[[aldosterone]]** from the adrenal cortex.
*   **Difference from ACE Inhibitors:** Unlike **ACE inhibitors**, Losartan does not inhibit the enzyme **kininase II** (which is responsible for the breakdown of **[[bradykinin]]**). Therefore, it does not cause the accumulation of bradykinin in the lungs, significantly reducing the risk of a dry cough and **[[angioedema]]**.

### Unique Pharmacological Features (High Yield)
Losartan has specific pleiotropic properties that differentiate it from other drugs in the ARB class:
1.  **Uricosuric Effect**: It increases the renal excretion of **[[Uric Acid Synthesis Inhibitors\|uric acid]]**. This makes it an ideal antihypertensive choice for a patient presenting with **[[Cardiovascular Diseases\|Hypertension]]** and co-existing **[[Gout and Hyperuricemia|Gout]]**.
2.  **PPAR-gamma agonist activity**: It acts as a partial agonist at the PPAR-gamma receptor, which helps in decreasing **[[Metabolic Syndrome|insulin resistance]]**. 

### Clinical Indications
| Indication | Clinical Rationale |
| :--- | :--- |
| **Hypertension** | Used as a first-line agent or as an alternative in patients who develop an intolerable cough on ACE inhibitors. |
| **Congestive Heart Failure** (CHF) | Decreases both preload and afterload, reducing cardiac workload and improving survival in HFrEF (Heart Failure with reduced Ejection Fraction). |
| **[[Diabetic Nephropathy]]** | Renoprotective; delays the progression of kidney disease in patients with [[Type 2 Diabetes Mellitus]] and [[proteinuria]]. |
| **Left Ventricular Hypertrophy** | Promotes regression of myocardial hypertrophy independent of its blood-pressure-lowering effects. |

### Adverse Effects
Losartan is generally well-tolerated, but it shares the class-specific side effects of ARBs:
*   **Hypotension**: Especially prominent as a "first-dose effect" in volume-depleted patients or those on concurrent diuretic therapy.
*   **[[Hyperkalemia]]**: By inhibiting aldosterone secretion, it reduces potassium excretion in the distal tubules.
*   *Rare:* Dizziness, fatigue, and mild upper respiratory tract infections.

> **Mnemonic for ARB/ACEi Side Effects: "CAPTOPRIL"** (Adapted for RAAS blockers)
> **C**ough (Rare in ARBs like Losartan, common in ACEi)
> **A**ngioedema (Rare)
> **P**otassium excess (**Hyperkalemia**)
> **T**aste changes / **T**eratogenicity
> **O**rthostatic **Hypotension**
> **P**regnancy contraindication
> **R**enal failure (in bilateral [[Renal Artery Stenosis]])
> **I**ndomethacin (NSAIDs) reduces their efficacy
> **L**eukopenia (Rare)

### Contraindications and Precautions
*   **Pregnancy**: Highly teratogenic. Contraindicated in the 2nd and 3rd trimesters due to the risk of **fetal renal hypoplasia**, [[oligohydramnios]], and fetal death.
*   **Bilateral Renal Artery Stenosis**: May precipitate acute [[Acute renal failure|renal failure]] by removing the Angiotensin II-mediated efferent arteriole constriction that maintains Glomerular Filtration Rate (GFR).
*   **Drug Interactions**: 
    *   Use with **[[potassium-sparing diuretics]]** (e.g., **Spironolactone**) severely increases the risk of dangerous **hyperkalemia** and subsequent **[[cardiac arrhythmias]]**.
    *   Co-administration with **NSAIDs** can blunt the antihypertensive effect and increase the risk of renal impairment.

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
