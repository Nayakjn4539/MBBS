---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 592
---

# Class IV Antiarrythmics

### Class IV Antiarrhythmics

Class IV antiarrhythmic drugs primarily consist of non-dihydropyridine [[calcium channel blockers]] (CCBs). They are highly effective in managing arrhythmias that depend on calcium-driven action potentials, primarily those involving the sinoatrial node (SA node) and the atrioventricular node (AV node).

#### Primary Drugs in this Class
*   **Verapamil** (Phenylalkylamine class)
*   **Diltiazem** (Benzothiazepine class)
*(Note: Dihydropyridine CCBs like nifedipine or amlodipine are vascular-selective and do not possess significant antiarrhythmic properties).*

#### Mechanism of Action
*   **Target Blockade**: These agents block voltage-sensitive L-type calcium channels in the myocardium. 
*   **State Dependence**: They bind more effectively to open or inactivated [[Methods of Transport Across cell Membrane|calcium channels]], showing use-dependence (or frequency-dependence). This means they preferentially block cells that are discharging at an abnormally high frequency.
*   **Electrophysiological Effects**:
    *   Decrease the rate of phase 4 depolarization in the SA node and Purkinje fibres, resulting in a slowed heart rate ([[bradycardia]]).
    *   Markedly depress conduction velocity through the AV node.
    *   Abolish afterdepolarizations and extrasystoles.

> [!warning] Diagram Alert
> Action potential graph comparing normal pacemaker cells versus those treated with Class IV antiarrhythmics, highlighting the decreased slope of phase 4 depolarization and slowed AV conduction

#### Electrocardiogram (ECG) Changes
*   **[[PR interval]]**: Prolonged (due to delayed AV nodal conduction).
*   **QRS complex**: Unchanged.
*   **QT interval**: Unchanged.

#### Clinical Indications
| Arrhythmia Type | Clinical Application of Class IV Agents |
| :--- | :--- |
| **Paroxysmal Supraventricular Tachycardia (PSVT)** | Used for prophylaxis to prevent recurrence of SVT. *(Note: Intravenous [[adenosine]] has largely replaced CCBs for the acute termination of PSVT).* |
| **[[Atrial Fibrillation]] and [[Atrial Flutter]]** | Used to slow the ventricular response rate by increasing the refractory period of the AV node. |
| **[[Hypertrophic Cardiomyopathy]] (HCM)** | Verapamil improves left ventricular outflow obstruction and symptoms in these patients. |

> **Mnemonic:** Use the **"A-B-C-D-V"** of Non-Dihydropyridine CCBs to remember their traits:
> **A** - **A**V node block (main mechanism)
> **B** - **B**radycardia (main side effect)
> **C** - **C**onstipation (classic side effect of Verapamil)
> **D** - **D**iltiazem
> **V** - **V**erapamil

#### Adverse Effects
*   **Cardiovascular Toxicity**: 
    *   Excessive depression of cardiac contractility (negative inotropy) leading to precipitation or exacerbation of [[heart failure]].
    *   Severe bradycardia and AV block.
    *   Hypotension due to peripheral vasodilation.
*   **Extracardiac Toxicity**:
    *   **[[Constipation]]** (especially common with Verapamil).
    *   Headache, dizziness, and flushing.
    *   Aggravation of gastroesophageal reflux.
    *   Gingival hyperplasia (associated with chronic CCB use).

#### Contraindications and Drug Interactions
*   **Beta-Adrenergic Blockers**: The concurrent use of Verapamil or Diltiazem with beta-blockers is strictly contraindicated. Both classes suppress AV conduction and cardiac contractility; combining them can lead to catastrophic AV block, severe bradycardia, and cardiovascular collapse.
*   **Heart Failure**: Contraindicated in patients with heart failure with reduced ejection fraction (HFrEF) due to their negative inotropic effects.
*   **[[Digoxin]] Interaction**: Verapamil is a potent inhibitor of the P-glycoprotein efflux transporter. Co-administration significantly increases plasma levels of digoxin, increasing the risk of digoxin toxicity. Doses of digoxin must be reduced if used concurrently.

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
