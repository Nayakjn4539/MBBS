---
status: pending
tags: []
subject: Pharmacology
topic: Chronic Obstructive Lung Disease
up: 218
---
# Short-Acting Bronchodilators

### Overview of Short-Acting Bronchodilators in COPD

In the management of Chronic Obstructive Pulmonary Disease (COPD), bronchodilators are the cornerstone of symptom control. Short-acting bronchodilators are primarily utilized as "rescue" medications for the rapid relief of acute symptoms (such as [[Common Respiratory symptoms#Dyspnea|dyspnea]] and [[Common Respiratory symptoms#Wheezing|wheezing]]) or as initial monotherapy in mild, intermittent disease. These medications are predominantly delivered via the inhaled route to provide targeted local effects in the highly vascularized pulmonary tissue while minimizing systemic toxicity. 

There are two primary classes of short-acting bronchodilators:
1.  **Short-Acting Beta-2 Agonists (SABAs)**
2.  **Short-Acting Muscarinic Antagonists (SAMAs)**

> [!warning] Diagram Alert
> flowchart showing the intracellular signaling pathways of SABAs and SAMAs leading to airway smooth muscle relaxation

---

### 1. Short-Acting Beta-2 Agonists (SABAs)

SABAs are the fastest-acting inhaled bronchodilators available and are widely used for the acute reversal of airflow obstruction.

#### Mechanism of Action
*   SABAs bind to and stimulate beta-2 adrenergic receptors on the surface of airway smooth muscle cells.
*   This activation stimulates the enzyme adenylyl cyclase, leading to an increase in intracellular cyclic adenosine monophosphate (cAMP).
*   Elevated [[Adenylyl Cyclase-cAMP System|cAMP]] activates protein kinase A (PKA), which ultimately decreases intracellular calcium levels, resulting in bronchodilation (smooth muscle relaxation).

#### Common Drugs and Dosages
*   **Albuterol** (also known as **Salbutamol**): The most frequently used SABA. 
    *   **Inhaled**: Typically administered via a metered-dose inhaler (MDI) at 180 µg (2 puffs) every 4–6 hours as needed.
    *   **Nebulized**: 2.5 mg administered via oral inhalation every 6–8 hours as needed over 5–15 minutes.
    *   **Oral**: 2–4 mg by mouth every 6–8 hours (rarely used due to systemic side effects).
*   **Levalbuterol**: The active (R)-enantiomer of albuterol. It is effective at half the dose of standard racemic albuterol.
*   **Other Agents**: Terbutaline, Metaproterenol, and Pirbuterol.

#### Pharmacokinetics
*   **Onset and Duration**: Rapid onset (within minutes) with a relatively short duration of action of approximately 3 to 4 hours.
*   **Metabolism**: These synthetic agents are specifically designed to be resistant to enzymatic degradation by catechol-O-methyltransferase (COMT) and [[Monoamine Oxidase Inhibitors|monoamine oxidase]] (MAO), which normally breakdown endogenous catecholamines.

#### Adverse Effects
*Mnemonic to remember SABA side effects:* **"TTHH"**
*   **T**remor (Skeletal muscle tremors - most common side effect).
*   **T**achycardia (and palpitations due to slight beta-1 cross-reactivity and reflex mechanisms).
*   **H**ypokalemia (due to cellular potassium shift).
*   **H**yperglycemia (due to increased glycogenolysis).

*Clinical Note*: SABAs should be used with caution in patients with underlying [[ischemic heart disease]], [[Systemic hypertension|hypertension]], or those receiving [[digitalis]], due to their potential cardiovascular stimulatory effects.

---

### 2. Short-Acting Muscarinic Antagonists (SAMAs)

SAMAs are anticholinergic agents that block the parasympathetic nervous system's bronchoconstrictive influence on the respiratory tract. They are particularly efficacious in COPD.

#### Mechanism of Action
*   SAMAs act as competitive antagonists at [[muscarinic receptors]] (primarily the M3 subtype) located mainly in the larger central airways.
*   By blocking these receptors, they inhibit [[acetylcholine]]-mediated bronchoconstriction and reduce vagal tone.

#### Common Drugs and Dosages
*   **Ipratropium bromide**: The prototype SAMA. 
    *   Administered via inhalation at doses of 40–80 µg per puff.
    *   Due to its duration of action, it is typically dosed four times a day (QID).

#### Pharmacokinetics
*   **Onset and Duration**: Has a more gradual onset and a later peak effect (at 40–60 minutes) compared to SABAs. The duration of action lasts about 4 to 6 hours.
*   **Absorption**: Ipratropium is a quaternary ammonium compound, meaning it is highly polar. It is poorly absorbed from the pulmonary mucosa and the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (if swallowed), which significantly limits its systemic distribution and prevents central nervous system side effects.

#### Unique Advantages in COPD
*   **Targeting Parasympathetic Tone**: Parasympathetic tone is recognized as the major reversible component of airway obstruction in COPD. Therefore, ipratropium bromide is often intrinsically more effective in treating COPD than [[bronchial asthma]].
*   **Secretions**: It selectively relaxes bronchial smooth muscle without altering the overall volume or the viscosity of respiratory secretions.
*   **Ciliary Function**: Unlike systemic [[atropine]], inhaled ipratropium does not depress mucociliary clearance by the bronchial epithelium, allowing patients to continue clearing mucus effectively.

#### Adverse Effects
Because systemic absorption is minimal, adverse effects are primarily localized to the site of drug deposition in the upper airway and mouth:
*   Dry mouth (Xerostomia) - most common.
*   Scratching sensation in the [[trachea]].
*   Cough.
*   Bad taste (dysgeusia).
*   Mild nervousness.

---

### Comparison Summary Table: SABAs vs. SAMAs in COPD

| Feature | Short-Acting Beta-2 Agonists (SABAs) | Short-Acting Muscarinic Antagonists (SAMAs) |
| :--- | :--- | :--- |
| **Prototype Drug** | Albuterol (Salbutamol) | Ipratropium bromide |
| **Primary Target** | Beta-2 adrenergic receptors | Muscarinic receptors (M3) |
| **Primary Site of Action** | Peripheral bronchioles | Larger central airways |
| **Onset of Action** | Rapid (minutes) | Gradual (peaks at 40-60 mins) |
| **Duration** | 3 - 4 hours | 4 - 6 hours |
| **Primary Indication** | Rapid acute symptom relief | Regular prophylactic use or scheduled symptom control |
| **Major Side Effects** | Skeletal muscle tremors, [[Tachycardia]], [[Hypokalemia]] | Dry mouth, Cough, Bad taste |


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
