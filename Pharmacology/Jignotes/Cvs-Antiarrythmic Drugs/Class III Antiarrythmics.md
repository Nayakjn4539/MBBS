---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 591
---

# Class III Antiarrythmics

### Class III Antiarrhythmic Drugs

**Mechanism of Action**
*   Class III antiarrhythmic drugs act primarily by blocking voltage-sensitive potassium channels ($K^+$ channels) in the cardiac cell membrane.
*   By blocking the outward flow of potassium during phase 3 of the cardiac action potential, they cause a significant delay in repolarization.
*   This mechanism results in a prolonged action potential duration (APD) and an increased effective refractory period (ERP) in the myocardial cells, preventing the propagation of abnormal electrical impulses. 
*   **ECG changes:** The delay in ventricular repolarization directly manifests as a prolonged [[QT interval]] on the electrocardiogram (ECG).

### Specific Drugs in Class III

#### 1. Amiodarone
Amiodarone is the most widely used and most efficacious antiarrhythmic drug with a very broad spectrum of action.

*   **Mechanism of Action:** 
    *   Though primarily classified as a Class III drug (blocks potassium channels), it exhibits actions of all four antiarrhythmic classes.
    *   It blocks [[Ion channels and pores|sodium channels]] (Class I effect).
    *   It blocks beta-adrenergic receptors (Class II effect).
    *   It blocks [[Methods of Transport Across cell Membrane|calcium channels]] (Class IV effect).
*   **Pharmacokinetics:**
    *   Highly lipid-soluble with a very large [[volume of distribution]].
    *   Extremely long elimination half-life (10 to 100 days). It accumulates extensively in tissues.
    *   Requires a large loading dose to achieve therapeutic levels quickly. For life-threatening arrhythmias, it is given intravenously via a central vein (it causes phlebitis if given into a peripheral vessel).
    *   Contains [[iodine]] in its chemical structure.
    *   It is a potent inhibitor of cytochrome P450 enzymes (like CYP3A4, CYP2C9) and P-glycoprotein, leading to multiple drug-drug interactions. It increases the plasma concentrations and toxicity of drugs like [[digoxin]], [[Warfarin Sodium|warfarin]], [[flecainide]], and [[phenytoin]].
*   **Therapeutic Uses:**
    *   Drug of choice for the treatment and prophylaxis of ventricular fibrillation (VF) and ventricular tachycardia (VT).
    *   Used in acute attacks and for rate and rhythm control in [[atrial fibrillation]] and [[atrial flutter]].
*   **Adverse Effects:** (Very high toxicity profile due to widespread tissue accumulation)
    *   **Pulmonary:** Pulmonary fibrosis is the most severe, late-onset, and potentially irreversible side effect. Baseline chest X-ray is required.
    *   **Ocular:** Corneal microdeposits (whorl-like pattern, usually asymptomatic but present in almost all patients) and occasionally [[optic neuritis]].
    *   **Thyroid:** Can cause either[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]] or[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] due to its high iodine content.
    *   **Dermatologic:** Photosensitivity and a characteristic slate-grey or blue colored skin discoloration (ceruloderma). Sunscreen is advised.
    *   **Hepatic:** Hepatotoxicity (baseline and periodic [[liver function tests]] are required).
    *   **Neurologic:** Peripheral neuropathy, ataxia, and tremor.
    *   **Cardiac:** [[Bradycardia]] and AV block. Surprisingly, despite significantly prolonging the QT interval, it has a very low risk of inducing torsades de pointes compared to other Class III agents.

*Mnemonic to remember Amiodarone Side Effects:*
**BITCH** 
**B** - Blue-grey skin discoloration / Bradycardia
**I** - Interstitial lung disease (Pulmonary fibrosis)
**T** - Thyroid abnormalities
**C** - Corneal microdeposits
**H** - Hepatotoxicity

#### 2. Dronedarone
Dronedarone is a structural analogue of amiodarone developed in an attempt to overcome its toxicities.
*   **Key Differences from Amiodarone:**
    *   Lacks the iodine moiety, so it does not cause thyroid abnormalities.
    *   Less lipophilic, resulting in a much shorter half-life (around 24 hours) and less tissue accumulation.
    *   Does not cause pulmonary fibrosis or corneal microdeposits.
*   **Therapeutic Uses:** Used to maintain sinus rhythm after cardioversion of atrial fibrillation.
*   **Contraindications:** It increases the rates of stroke, [[heart failure]], and cardiovascular death in patients with severe uncompensated heart failure or permanent atrial fibrillation, and is therefore contraindicated in these populations. It also carries a risk of severe hepatotoxicity.

#### 3. Sotalol
*   **Mechanism of Action:** It is a non-selective beta-blocker (Class II) that also possesses potent potassium channel blocking activity (Class III).
*   **Therapeutic Uses:** Used for the chronic treatment and maintenance of sinus rhythm in atrial fibrillation and the prevention of [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]].
*   **Adverse Effects:** It produces typical beta-blocker side effects (e.g., fatigue, bradycardia, bronchospasm) plus a significant dose-dependent risk of QT prolongation leading to torsades de pointes.

#### 4. Ibutilide and Dofetilide
These are pure potassium channel blockers with no other significant electrophysiological actions.
*   **Ibutilide:** 
    *   Administered intravenously (IV).
    *   Used for the rapid acute termination (chemical cardioversion) of atrial fibrillation or atrial flutter to normal sinus rhythm.
*   **Dofetilide:** 
    *   Administered orally.
    *   Used for the long-term maintenance of sinus rhythm in patients with atrial fibrillation.
*   **Adverse Effects:** Both carry a high risk of inducing excessive QT prolongation and potentially fatal torsades de pointes. Initiation of therapy requires continuous ECG monitoring in a hospital setting.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Class III Antiarrhythmic drugs on the cardiac action potential, showing the specific blockade of K+ channels during Phase 3, leading to delayed repolarization and prolonged action potential duration

### Summary of Complications associated with Class III Agents
| Drug | Main Adverse Effects / Risks |
| :--- | :--- |
| **Amiodarone** | Pulmonary fibrosis, corneal microdeposits, thyroid dysfunction, blue-grey skin discoloration, hepatotoxicity |
| **Dronedarone** | Hepatotoxicity, increased mortality in severe heart failure |
| **Sotalol** | Bronchospasm, bradycardia, torsades de pointes |
| **Ibutilide / Dofetilide**| High risk of torsades de pointes |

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
