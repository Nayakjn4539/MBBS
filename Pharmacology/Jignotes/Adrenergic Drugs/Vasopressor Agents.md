---
status: pending
tags: []
subject: Pharmacology
topic: Adrenergic Drugs
up: 94
---

# Vasopressor Agents

### Overview of Vasopressor Agents

Vasopressor Agents are a subclass of Adrenergic Drugs (sympathomimetics) primarily used to elevate [[blood pressure]] in states of severe [[Postural Hypotension|hypotension]] or [[shock]]. They achieve this by inducing vasoconstriction through the stimulation of alpha-1 adrenergic receptors located in vascular smooth muscle, often accompanied by increased [[cardiac output]] via beta-1 adrenergic receptors in the [[heart]].

> [!warning] Diagram Alert
> flowchart showing the management of different types of shock with specific vasopressor agents

---

### Classification of Vasopressor Agents

Vasopressors can be broadly divided into naturally occurring [[Catecholamines]] and synthetic Non-catecholamines. 

#### 1. Endogenous Catecholamines
*   **[[Norepinephrine]] (Noradrenaline)**
*   **[[Epinephrine]] (Adrenaline)**
*   **[[Dopamine Precursor - Levodopa|Dopamine]]**

#### 2. Synthetic Non-catecholamines (Direct & Mixed-Acting)
*   **[[Vasopressor Agents#Phenylephrine|Phenylephrine]]**
*   **Ephedrine**
*   **Mephentermine**
*   **[[Vasopressor Agents#Midodrine|Midodrine]]**
*   **Methoxamine**

---

### Receptor Profile and Clinical Utility

| Drug | Primary Receptor Target | Major Clinical Utility |
| :--- | :--- | :--- |
| **Norepinephrine** | $\alpha_1$, $\alpha_2$, $\beta_1$ | Drug of choice for [[Septic shock]] and [[Cardiogenic shock]] |
| **Epinephrine** | $\alpha_1$, $\alpha_2$, $\beta_1$, $\beta_2$ | Drug of choice for Anaphylactic shock and [[Cardiac arrest]] |
| **Dopamine** | $D_1$, $\beta_1$, $\alpha_1$ (Dose-dependent) | Cardiogenic shock with renal impairment |
| **Phenylephrine** | Selective $\alpha_1$ | Hypotension induced by [[spinal anaesthesia]] |
| **Ephedrine** | Mixed ($\alpha$, $\beta$, + Norepinephrine release) | Hypotension during spinal anaesthesia |
| **Midodrine** | Selective $\alpha_1$ | Drug of choice for Postural hypotension |

---

### Detailed Pharmacology of Key Vasopressors

#### Norepinephrine (Noradrenaline)
*   **Mechanism of Action:** Potent agonist at $\alpha_1$, $\alpha_2$, and $\beta_1$ receptors. Lacks significant $\beta_2$ action (no vasodilation).
*   **Haemodynamic Effects:** Causes intense vasoconstriction, leading to a marked rise in both systolic blood pressure and diastolic blood pressure. The elevated blood pressure often induces reflex bradycardia via vagal stimulation, which may mask its direct $\beta_1$ chronotropic effect.
*   **Administration:** Given solely via continuous intravenous infusion through a central line to prevent [[tissue necrosis]] from extravasation.
*   **Therapeutic Use:** It is the primary vasopressor for maintaining cerebral and coronary perfusion in Septic shock and severe vasodilatory shock.

#### Epinephrine (Adrenaline)
*   **Mechanism of Action:** Potent agonist at all $\alpha$ and $\beta$ receptors. 
*   **Haemodynamic Effects:** At low doses, $\beta_2$ vasodilation predominates (decreased diastolic blood pressure). At high doses (as used in resuscitation), $\alpha_1$ vasoconstriction overrides, causing a sharp rise in both systolic and diastolic pressures.
*   **Therapeutic Use:** Highly effective in reversing airway compromise and severe hypotension in [[Anaphylaxis]]. Also acts as a critical pharmacological adjunct in [[cardiopulmonary resuscitation]] (CPR).

#### Dopamine
*   **Mechanism of Action:** Possesses unique dose-dependent receptor specificities.
    *   *Low Dose* (< 2 mcg/kg/min): Stimulates D1 receptors causing renal vasodilation and splanchnic vasodilation (increases urine output).
    *   *Medium Dose* (2 - 10 mcg/kg/min): Stimulates beta-1 receptors exerting a positive inotropic effect (increases cardiac contractility).
    *   *High Dose* (> 10 mcg/kg/min): Stimulates alpha-1 receptors causing generalized vasoconstriction.
*   **Therapeutic Use:** Used in acute heart failure or Cardiogenic shock presenting with severe oliguria.

> **Mnemonic for Dopamine Dosing:**
> **D**opamine **D**oses:
> *   **D**ilates (Low dose $\rightarrow$ $D_1$)
> *   **B**eats (Medium dose $\rightarrow$ $\beta_1$)
> *   **C**onstricts (High dose $\rightarrow$ $\alpha_1$)

#### Phenylephrine
*   **Mechanism of Action:** Direct-acting, highly selective alpha-1 receptor agonist.
*   **Haemodynamic Effects:** Causes prominent vasoconstriction with a rise in peripheral vascular resistance and blood pressure, invariably resulting in reflex bradycardia.
*   **Therapeutic Use:** Effectively manages sudden hypotensive states intraoperatively (especially post-spinal anaesthesia) and acts as a localized nasal decongestant.

#### Ephedrine and Mephentermine
*   **Mechanism of Action:** Mixed-acting sympathomimetics; they directly stimulate $\alpha$ and $\beta$ receptors while also prompting the presynaptic release of endogenous Norepinephrine.
*   **Therapeutic Use:** Orally and parenterally active. Preferred for maintaining blood pressure during spinal anaesthesia and in selected hypotensive states. *Note:* Chronic use leads to tachyphylaxis (depletion of norepinephrine stores).

#### Midodrine
*   **Mechanism of Action:** A prodrug converted to *desglymidodrine*, which is a selective alpha-1 receptor agonist.
*   **Therapeutic Use:** Does not cross the Blood-Brain Barrier. It is the drug of choice for chronic orthostatic hypotension (or Postural hypotension) associated with autonomic dysfunction. 

---

### Adverse Effects of Vasopressors

*   **Tissue Necrosis and Sloughing:** Extravasation of potent vasoconstrictors (like Norepinephrine and Dopamine) can cause severe local [[Acute Limb ischemia|ischemia]]. 
    *   *Management:* Local infiltration of [[Phentolamine]] (an alpha-blocker) to reverse ischemia.
*   **Organ Ischemia:** Excessive vasoconstriction may critically compromise blood flow to the kidneys and [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], precipitating [[acute renal failure]] or mesenteric ischemia.
*   **Cardiac Complications:** Increased myocardial workload and $\beta_1$ stimulation can trigger [[tachycardia]], [[angina pectoris]], and fatal [[cardiac arrhythmias]].
*   **Rebound Hypertension & Reflex Bradycardia:** Overcorrection of blood pressure can lead to dangerous hypertensive spikes and reflex slowing of the heart rate.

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
