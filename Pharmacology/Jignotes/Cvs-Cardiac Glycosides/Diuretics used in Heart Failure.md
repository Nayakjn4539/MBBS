---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Cardiac Glycosides
up: 581
---

# Diuretics used in Heart Failure

# Diuretics in [[Heart Failure]]

## Overview and Hemodynamic Effects
Diuretics are a cornerstone in the symptomatic management of congestive heart failure (CHF). Their primary role is to mobilize accumulated fluid, thereby relieving congestive symptoms without directly stimulating the mechanical action of the heart.

*   **Preload Reduction:** By increasing sodium and water excretion, diuretics decrease plasma volume and [[venous return]] to the heart. This reduction in preload moves the patient to lower cardiac filling pressures along the same ventricular function curve, which decreases cardiac workload and myocardial oxygen demand.
*   **Afterload Reduction:** A decrease in plasma volume can also lead to a drop in [[blood pressure]], thereby modestly reducing afterload.
*   **Venodilation:** Intravenous administration of [[loop diuretics]] (like [[furosemide]]) causes a prompt increase in systemic venous capacitance before the onset of diuresis, providing rapid symptomatic relief in acute left ventricular failure and [[Hemodynamic Pulmonary Edema|pulmonary edema]].

> [!warning] Diagram Alert
> Graph illustrating the Frank-Starling ventricular function curve, showing the shift from high congestive filling pressures to lower, optimal filling pressures following diuretic administration

## Clinical Guidelines and Limitations
*   **Symptomatic Relief Only:** Traditional loop diuretics and [[thiazide diuretics]] effectively treat signs of volume overload (e.g., dyspnea on exertion, orthopnea, and peripheral edema) but have **not** been shown to improve survival or alter the underlying disease progression.
*   **Target Population:** Used primarily in patients with clinically evident fluid retention. They are the primary drugs for heart failure with preserved ejection fraction (diastolic dysfunction) due to prominent congestive symptoms.
*   **Caution in Non-congested Patients:** Diuretics should *not* be given to patients without signs of congestion. Excessive diuresis causes hypovolemia, which reflexively activates the [[renin-angiotensin-aldosterone system]] (RAAS) and [[Autonomic Nervous System|sympathetic nervous system]], potentially accelerating the downward spiral of heart failure.

> **Mnemonic:** Remember the goals of diuretic therapy in heart failure with **DRIP**:
> **D**ecrease preload 
> **R**elieve edema and congestion 
> **I**mprove breathing and symptoms 
> **P**revent remodeling (specifically with aldosterone antagonists)

## Classes of Diuretics Used in Heart Failure

### 1. Loop Diuretics (High-Ceiling Diuretics)
*   **Examples:** Furosemide, [[Bumetanide]], Torsemide.
*   **Clinical Use:** The most commonly prescribed diuretics for heart failure. They are highly efficacious and preferred for patients requiring extensive diuresis and those with concurrent renal insufficiency (where glomerular filtration rate is low).
*   **Acute Management:** In acute decompensated heart failure, prompt treatment with an intravenous loop diuretic (e.g., 40–80 mg IV furosemide) is first-line to resolve pulmonary edema.
*   **Adverse Effects:** [[Hypokalemia]] (increases risk of arrhythmias, especially if concurrent [[digoxin]] use), [[hypomagnesemia]], hypochloremic alkalosis, and severe volume depletion.

### 2. Thiazide Diuretics
*   **Examples:** [[Hydrochlorothiazide]], [[Metolazone]], [[Chlorthalidone]].
*   **Clinical Use:** Generally less effective than loop diuretics for mobilizing large volumes of fluid. They may be used alone for maintenance in very mild cases, but often become ineffective as heart failure advances.
*   **Combination Therapy:** Used in small doses alongside loop diuretics to achieve a synergistic effect (known as sequential nephron blockade) in patients with severe, refractory edema.

### 3. Aldosterone Antagonists ([[Potassium-Sparing Diuretics]])
*   **Examples:** Spironolactone, Eplerenone.
*   **Clinical Use:** Used at low, non-diuretic doses in moderate-to-severe heart failure (often added to a loop diuretic and an [[ACE Inhibitors|ACE inhibitor]]). 
*   **Prognostic Benefit:** Unlike loop and thiazide diuretics, aldosterone antagonists counteract the deleterious effects of [[aldosterone]], preventing myocardial remodeling and myocardial fibrosis, ultimately **decreasing mortality**.
*   **Adverse Effects:** Risk of life-threatening [[hyperkalemia]] (requires careful monitoring of serum potassium), and [[gynecomastia]] (primarily with spironolactone).

## Management of Diuretic Resistance
In advanced heart failure, patients may become refractory to standard diuretic doses, leading to clinical deterioration. 

### Causes of Resistance
1.  **Impaired Absorption:** Gut wall edema and reduced splanchnic blood flow decrease the oral bioavailability of drugs like furosemide.
2.  **Decreased Delivery:** Reduced renal blood flow and glomerular filtration rate limit the amount of drug reaching the renal tubules.
3.  **Compensatory Hypertrophy:** Chronic loop diuretic use leads to hypertrophy of distal tubule cells, causing increased downstream sodium reabsorption (the "diuretic braking" phenomenon).
4.  **Drug Interactions:** Concurrent use of NSAIDs inhibits the synthesis of vasodilator [[prostaglandins]], blunting the diuretic response.

### Strategies to Overcome Resistance
*   Switch from oral dosing to **intravenous administration**.
*   Use a continuous **intravenous infusion** rather than intermittent boluses to maintain steady therapeutic drug levels in the tubules.
*   Implement **sequential nephron blockade** by adding a thiazide diuretic (e.g., metolazone) to the loop diuretic regimen to block compensatory sodium reabsorption in the distal tubule.

## Summary of Diuretic Profiles in Heart Failure

| Diuretic Class | Representative Drugs | Primary Role in Heart Failure | Impact on Mortality |
| --- | --- | --- | --- |
| **Loop Diuretics** | Furosemide, Bumetanide, Torsemide | First-line for severe/acute congestion and volume overload; rapid relief of pulmonary edema. | No proven survival benefit |
| **Thiazide Diuretics** | Hydrochlorothiazide, Metolazone | Mild fluid retention; used synergistically as add-on therapy for diuretic resistance. | No proven survival benefit |
| **Aldosterone Antagonists** | Spironolactone, Eplerenone | Reverses myocardial remodeling; limits potassium loss caused by loop diuretics. | **Decreases mortality** |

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
