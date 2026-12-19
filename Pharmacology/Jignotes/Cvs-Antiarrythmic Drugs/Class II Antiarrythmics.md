---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 590
---

# Class II Antiarrythmics

### Overview of Class II Antiarrhythmics

Class II Antiarrhythmic Drugs belong to the Vaughan Williams classification system and consist of Beta-adrenergic receptor antagonists, commonly known as Beta Blockers. They exert their antiarrhythmic effects by antagonizing the arrhythmogenic actions of the Sympathetic nervous system and endogenous [[Catecholamines]] on the heart. They are particularly effective in treating tachyarrhythmias exacerbated by increased sympathetic tone and for controlling the ventricular rate in atrial arrhythmias.

### Mechanism of Action

Class II Antiarrhythmics act primarily by blocking voltage-sensitive calcium channels indirectly via the reduction of sympathetic drive. 

*   **Receptor Blockade:** They competitively block Beta-1 adrenergic receptors in the Myocardium and conducting tissues.
*   **Intracellular Effects:** Blockade prevents the activation of adenylyl cyclase, leading to decreased intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] and a subsequent decrease in intracellular [[Calcium]] levels.
*   **Sinoatrial (SA) Node:** They decrease the rate of spontaneous phase 4 depolarization, suppressing normal and abnormal automaticity, which results in a reduction of the overall Heart rate.
*   **Atrioventricular (AV) Node:** They slow conduction velocity and significantly prolong the effective refractory period of the Atrioventricular node, effectively blocking re-entrant circuits and preventing rapid atrial impulses from reaching the ventricles.

> [!warning] Diagram Alert
> Mechanism of action of Beta Blockers on the cardiac action potential showing phase 4 slope reduction in pacemaker cells and AV node conduction delay

### Key Class II Antiarrhythmic Drugs

| Drug Name | Selectivity | Pharmacokinetics & Administration | Clinical Pearls |
| :--- | :--- | :--- | :--- |
| **Propranolol** | Non-selective (Î²1 and Î²2) | Oral and IV routes; high lipid solubility allowing it to cross the Blood-brain barrier. | Useful in [[Thyrotoxicosis]],[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]], and Essential tremor. High risk of CNS side effects. |
| **Metoprolol** | Cardioselective (Î²1) | Oral (immediate and extended-release) and IV formulations. Extensively metabolized by hepatic Cytochrome P450 2D6. | Preferred for chronic management post-Myocardial infarction and in Congestive heart failure. |
| **Esmolol** | Cardioselective (Î²1) | IV continuous infusion. Ultra-short acting with a half-life of ~9 minutes; rapidly metabolized by Plasma esterases. | Drug of choice for acute intraoperative or emergency control of [[Atrial fibrillation]] or Supraventricular tachycardia. |
| **Atenolol** | Cardioselective (Î²1) | Oral administration. Water-soluble, excreted by the Kidneys. | Less CNS penetration compared to Propranolol, resulting in fewer sleep disturbances. |

### Therapeutic Indications

Class II Antiarrhythmics are versatile and are utilized for both acute termination and chronic prophylaxis of various arrhythmias:

1.  **Supraventricular Tachycardias (SVT):** Highly effective in terminating and preventing Paroxysmal Supraventricular Tachycardia (PSVT), including AV nodal re-entrant tachycardia.
2.  **Atrial Fibrillation and [[Atrial Flutter]]:** Used as first-line agents to control ventricular rate by suppressing AV nodal conduction.
3.  **Post-Infarction Arrhythmias:** Routine prophylactic administration reduces the incidence of Ventricular tachycardia, Ventricular fibrillation, and [[Sudden cardiac death]] following an acute Myocardial infarction.
4.  **Sympathetic-Driven Arrhythmias:** The drugs of choice for arrhythmias triggered by Catecholamines in conditions such as Pheochromocytoma,[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] (thyroid storm), or sensitivity to [[Halothane]] anesthesia.

### Adverse Effects & Toxicity

Because Beta Blockers exert widespread systemic effects, their adverse effect profile is significant and includes:

*   **Cardiovascular:** Severe [[Bradycardia]], [[Atrioventricular block]] (AV block), hypotension, and precipitation or worsening of acute, decompensated [[Heart failure]].
*   **Respiratory:** Blockade of Î²2 receptors can trigger severe Bronchospasm. They must be used with extreme caution or avoided in patients with [[Asthma]] or Chronic Obstructive Pulmonary Disease.
*   **Central Nervous System (CNS):** Highly lipophilic agents (e.g., Propranolol) cross into the brain, causing Insomnia, nightmares, Depression, and hallucinations.
*   **Metabolic:** They can mask the sympathetically driven warning signs of [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]] (such as tremors, anxiety, and palpitations), though sweating remains unaffected. 
*   **Other Effects:** Fatigue, decreased exercise tolerance, and [[Erectile dysfunction]].

### Contraindications

*   Severe sinus Bradycardia or Sick Sinus Syndrome without a pacemaker.
*   Second or third-degree Atrioventricular block.
*   Decompensated acute Heart failure or cardiogenic shock.
*   Active Asthma or severe reactive airway disease.

***

**Mnemonic to Remember Beta Blocker Side Effects: "B-BLOCKER"**
*   **B**radycardia / **B**ronchospasm
*   **L**ipids increased / **L**ibido decreased (Erectile dysfunction)
*   **O**rthostatic hypotension
*   **C**onduction abnormalities (Atrioventricular block)
*   **K**onstriction of peripheral vessels (worsens Raynaud's)
*   **E**xhaustion / Exercise intolerance
*   **R**educed recognition of Hypoglycemia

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
