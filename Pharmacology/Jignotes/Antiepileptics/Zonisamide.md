---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 425
---

# Zonisamide

### Overview & Chemistry
Zonisamide is a broad-spectrum antiepileptic drug that is chemically classified as a sulfonamide derivative. Due to its chemical structure, it shares specific cross-reactivities and side effect profiles with other sulfa-containing medications.

### Mechanism of Action
Zonisamide exhibits a multifactorial mechanism of action that contributes to its broad-spectrum antiseizure activity:
*   **Sodium Channel Blockade:** It blocks voltage-gated sodium channels by selectively prolonging the inactivated state of the channel, which suppresses sustained, repetitive neuronal firing and prevents neurotransmitter release.
*   **Calcium Channel Blockade:** It inhibits T-type calcium currents (channels), preventing intracellular calcium influx.
*   **Enzyme Inhibition:** The drug possesses weak carbonic anhydrase activity.
*   **Neuroprotection:** It acts as a scavenger for free radicals, a property that may contribute to its overall neuroprotective effects. 

*Experimental models:* Zonisamide successfully modifies maximal electroshock seizures and inhibits kindled seizures, but it does *not* antagonize pentylenetetrazol (PTZ)-induced clonic convulsions.

> [!warning] Diagram Alert
> flowchart illustrating the multiple sites of action of zonisamide on a presynaptic neuron including voltage-gated sodium channels, t-type calcium channels, and the carbonic anhydrase enzyme

### Pharmacokinetics
The pharmacokinetic profile of zonisamide makes it suitable for once-daily dosing in clinical practice:

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Well absorbed following oral administration. |
| **Distribution** | Exhibits a unique distribution pattern by concentrating highly in [[Red Cells\|erythrocytes]] (up to 8-fold higher than in plasma). |
| **Metabolism** | Extensively metabolized in the liver. The primary metabolic route involves the reductive cleavage of the isoxazole ring mediated predominantly by the CYP3A4 isozyme. It is also metabolized to a lesser extent by CYP3A5 and CYP2C19, and undergoes N-acetylation. |
| **Excretion** | Mainly excreted unchanged in the urine, with a smaller fraction eliminated as oxidized and glucuronide-conjugated metabolites. |
| **Half-life** | Exhibits a very long elimination half-life of approximately 60 to 63 hours. |

### Clinical Uses
*   **Focal Seizures:** FDA-approved as adjunctive therapy for the treatment of focal epilepsy (partial-onset seizures) with or without secondary generalization in adults and children aged 12 years or older.
*   **Refractory Seizures:** Utilized as both monotherapy and add-on therapy in refractory complex partial seizures. 
*   **Absence Seizures:** It has also been tried in the management of [[absence seizures]] due to its broad-spectrum profile.

*Dosing note:* The maximum daily dose in adults is typically up to 500 mg daily, often stabilized at around 400 mg once daily at steady state, or administered as 25-100 mg twice daily depending on the regimen.

### Adverse Effects
Zonisamide is generally well tolerated, but it carries a distinct side-effect profile due to its diverse mechanisms:

*   **Central Nervous System (CNS):** Somnolence, dizziness, ataxia, fatigue, confusion, difficulty concentrating, nervousness, and paresthesia.
*   **Gastrointestinal / Metabolic:** Anorexia (leading to weight loss) and nausea.
*   **Thermoregulatory:** Oligohidrosis (decreased sweating) which can lead to increased body temperature and [[hyperthermia]]. Patients, especially pediatric populations, must be closely monitored for these signs.
*   **Renal:** Renal calculi (kidney stones) occur in approximately 1% of patients, partially attributable to its mild carbonic anhydrase inhibition.
*   **Acid-Base Balance:** Risk of developing [[metabolic acidosis]]. Baseline and periodic monitoring of serum bicarbonate is recommended, especially in patients with predisposing conditions (e.g., renal disease, [[ketogenic diet]], respiratory disorders).
*   **Dermatologic:** Potentially serious skin rashes can occur, sometimes requiring prompt drug discontinuation.
*   **Pregnancy:** Carries a risk of teratogenicity. It is associated with spontaneous abortions and congenital abnormalities at a higher rate (7%) when used in polytherapy regimens.

### Contraindications
*   Sulfonamide hypersensitivity.
*   Carbonic anhydrase inhibitor hypersensitivity.

### ðŸ§  Mnemonic for Zonisamide Adverse Effects
Remember the word **ZONIS**:
*   **Z** - **Z**zz (Sedation, Somnolence, fatigue)
*   **O** - **O**ligohidrosis & **O**verheated (Hyperthermia)
*   **N** - **N**ephrolithiasis (Renal calculi)
*   **I** - **I**mpaired cognition & **I**rritability
*   **S** - **S**ulfa allergy (rashes) & **S**erum bicarbonate drop (Metabolic acidosis)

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
