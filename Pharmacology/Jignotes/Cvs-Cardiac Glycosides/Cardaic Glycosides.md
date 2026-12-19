---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Cardiac Glycosides
up: 577
---

# Cardaic Glycosides

### Cardiac Glycosides

[[Digoxin]] is the prototype cardiac glycoside, a class of drugs primarily derived from the white foxglove plant (Digitalis lanata). These agents are known for their ability to alter cardiovascular hemodynamics by directly influencing ion transport in the myocardium.

#### Mechanism of Action

The therapeutic and toxic effects of Digoxin are primarily attributed to its action at the cellular level.

- **Direct Action:** Digoxin binds to and inhibits the Na+/K+-ATPase pump located on the myocardial cell membrane.
- **Ion Flux Alteration:** Inhibition of this pump prevents [[sodium]] from leaving the cell, leading to a rise in intracellular $Na^+$.
- **Calcium Accumulation:** The elevated intracellular sodium reduces the activity of the Na+/Ca2+ exchanger (NCX), which normally extrudes calcium from the cell.
- **Increased Contractility:** This leads to an accumulation of intracellular [[calcium]] ($Ca^{2+}$), which is stored in the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]]. During depolarization, more calcium is released, leading to increased myocardial contractility (a **positive inotropic effect**).
- **Indirect Action:** Digoxin also stimulates the vagus nerve (vagomimetic effect). This increased parasympathetic tone decreases the heart rate (**negative chronotropic effect**) and slows atrioventricular conduction (**negative dromotropic effect**).

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Digoxin on the myocardial cell membrane Na+/K+-ATPase pump and the subsequent rise in intracellular calcium

#### Pharmacological Effects on the Heart

| Cardiac Parameter              | Effect of Digoxin | Clinical Implication                                                                             |
| :----------------------------- | :---------------- | :----------------------------------------------------------------------------------------------- |
| **Contractility (Inotropy)**   | Increased         | Improves cardiac output in Congestive heart failure.                                  |
| **Heart Rate (Chronotropy)**   | Decreased         | Useful for rate control in tachyarrhythmias.                                                 |
| **AV Conduction (Dromotropy)** | Decreased         | Prolongs the [[PR interval]] and limits ventricular response in [[Atrial fibrillation]]. |

#### Pharmacokinetics

- **Absorption:** Good oral absorption. It has a narrow therapeutic index.
- **Volume of Distribution (Vd):** Possesses a very large [[volume of distribution]] (approx. 15 times total body volume) because it distributes extensively to skeletal muscle and adipose tissue.
- **Half-life ($t_{1/2}$):** Approximately 36 to 48 hours (averaging 40 hours). Because of this long half-life, a loading dose (digitalization) is often required to achieve an immediate therapeutic effect.
- **Elimination:** Excreted largely intact by the kidneys. Dose adjustment is mandatory in patients with renal dysfunction.
- **Target Levels:** Therapeutic steady-state plasma concentrations range from **0.5 to 0.9 ng/mL**. Toxicity typically manifests at concentrations $\geq$ 2.0 ng/mL.

#### Clinical Uses

1. **Congestive heart failure (HFrEF):** Used primarily for symptomatic relief and to reduce hospitalizations in patients with reduced ejection fraction. It does not improve overall survival.
2. **Supraventricular arrhythmias:** Highly effective in controlling the ventricular rate in Atrial fibrillation and [[Atrial flutter]]. It is also occasionally utilized for Paroxysmal supraventricular tachycardia (PSVT).

#### Adverse Effects and Toxicity

Because Digoxin has a narrow therapeutic index (1.5-3), approximately 25% of patients may develop toxicity.

**Mnemonic to remember Digoxin Toxicity & Features: DIGOXIN**

- **D** - [[Dialysis]] is ineffective (due to large Vd) / Digibind is the antidote.
- **I** - Increases [[potassium]] (Severe acute toxicity inhibits systemic Na+/K+ pumps, causing hyperkalemia).
- **G** - [[Gynecomastia]] (due to estrogen-like steroidal structure).
- **O** - Ocular side effects (Blurred vision, green/yellow halos).
- **X** - Xanthopsia (Yellowish vision).
- **I** - Increases [[cardiac arrhythmias]].
- **N** - Nausea and [[Vomiting]] (Usually the earliest indicators of toxicity).

- **Extracardiac Manifestations:** Anorexia, nausea, vomiting, and [[Chronic abdominal pain|abdominal pain]] are frequently the first reported symptoms. Patients may also experience fatigue, mental confusion, and disorientation.
- **Cardiac Manifestations:** Capable of inducing almost any arrhythmia. Ventricular bigeminy is the most common classic finding. Non-paroxysmal atrial tachycardia with block is highly specific for digitalis toxicity. Severe toxicity can terminally lead to ventricular fibrillation.

#### Factors Predisposing to Toxicity

- **[[Hypokalemia]]:** Potassium and Digoxin competitively bind to the same site on the Na+/K+-ATPase pump. Low serum potassium increases digoxin binding, significantly increasing the risk of toxicity.
- **Other Electrolytes:** [[Hypercalcemia]] and [[Hypomagnesemia]] also predispose to toxicity.
- **Drug Interactions:**
  - Digoxin is a substrate of P-glycoprotein (P-gp). Inhibitors of P-gp (e.g., [[clarithromycin]], verapamil, amiodarone) increase systemic digoxin levels, necessitating a dose reduction.
  - [[Loop diuretics]] (e.g., [[furosemide]]) and [[thiazide diuretics]] can induce hypokalemia, indirectly predisposing the patient to digoxin toxicity.

#### Management of Digoxin Toxicity

1. **Discontinue the drug:** Stop further administration of Digoxin immediately.
2. **Correct Electrolytes:** Administer potassium chloride (KCl) infusion to correct hypokalemia, but this is contraindicated if severe [[atrioventricular block]] or hyperkalemia is present.
3. **Manage Arrhythmias:**
   - For ventricular tachyarrhythmias: Intravenous [[Lidocaine]] or [[Phenytoin]] are the drugs of choice.
   - For severe bradycardia or heart block: Administer [[Atropine]].
   - _Caution:_ Avoid [[electrical defibrillation]] or cardioversion if possible, as it can precipitate fatal ventricular fibrillation in the setting of digoxin toxicity.
4. **Specific Antidote:** For life-threatening toxicity, administer Digoxin immune Fab (Digibind), which binds free digoxin in the plasma.

---


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
