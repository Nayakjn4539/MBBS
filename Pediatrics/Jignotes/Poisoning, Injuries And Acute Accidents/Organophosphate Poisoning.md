---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 552
---

# Organophosphate Poisoning

### Etiology and Pathogenesis
Organophosphates and carbamates are commonly used pesticide agents and represent a frequent cause of severe poisoning, particularly in developing nations. 
*   These agents induce toxicity by inactivating the enzyme acetylcholinesterase, leading to an overwhelming excess of nicotinic activity and muscarinic activity in the peripheral and central nervous systems.
*   Organophosphates form an irreversible bond with the enzyme, causing permanent inactivation.
*   In contrast, carbamates bind reversibly to the enzyme, usually allowing for spontaneous recovery.

### Clinical Features
The clinical presentation and severity of organophosphate toxicity depend on the route of exposure, the duration of exposure, and the total absorbed dose. 

Acute poisoning is characterized by three distinct sequential phases:
1.  **Cholinergic crisis**: The acute initial phase of profound parasympathetic and sympathetic overstimulation.
2.  **Intermediate syndrome**: Characterized by progressive respiratory failure that develops as the patient is recovering from the acute cholinergic crisis.
3.  **Delayed neuropathy**: A late-onset complication involving peripheral nerve damage.

#### The Cholinergic Toxidrome
To easily remember the hallmark muscarinic effects of organophosphate poisoning, use the mnemonic **DUMBBELS**:
*   **D** - [[Acute Diarrhoeal Diseases|Diarrhea]]
*   **U** - [[Urinary incontinence]] / Urination
*   **M** - Miosis (pinpoint pupils)
*   **B** - [[Bradycardia]]
*   **B** - Bronchorrhea / Bronchospasm
*   **E** - Emesis (vomiting)
*   **L** - Lacrimation
*   **S** - Salivation / Sweating

Other findings can be categorized based on the specific receptor type involved:

| Receptor Type | Clinical Manifestations |
| :--- | :--- |
| **Muscarinic Effects** | Diarrhea, urinary incontinence, miosis, bradycardia, bronchorrhea, emesis, lacrimation, salivation. |
| **Nicotinic Effects** | Muscle fasciculations, muscle weakness, [[paralysis]], [[tachycardia]], [[Systemic hypertension\|hypertension]], hypoventilation. |
| **Central Nervous System Effects** | Lethargy, coma, agitation, [[seizures]], respiratory failure. |

### Diagnosis
*   Diagnosis is primarily clinical and relies on recognizing the characteristic toxidrome (e.g., moist skin, increased salivation, pinpoint pupils) and establishing a history of exposure.
*   Because organophosphate poisoning and [[Insecticides#Carbamate Poisoning|carbamate poisoning]] are clinically indistinguishable at presentation, initial therapy should always be directed toward treating organophosphate toxicity.

> [!warning] Diagram Alert
> step-by-step flowchart for the acute stabilization and management of organophosphate poisoning detailing sequential airway support, decontamination, and antidote administration

### Management and Treatment
Management involves immediate life support, thorough decontamination, and the expeditious administration of specific antidotes. 

#### 1. Basic Life Support & Supportive Care
*   Assess and secure a patent airway, ensure adequate breathing, and maintain circulation.
*   Administer 100% oxygen and initiate mechanical ventilation if indicated.
*   *Caution*: The paralytic agent succinylcholine must be completely avoided during rapid sequence intubation because it is metabolized by the same class of cholinesterase enzymes that are inhibited by the poison.
*   Establish reliable intravenous (IV) access and begin fluid resuscitation with intravenous crystalloids.

#### 2. Decontamination
*   **Dermal and Ocular Decontamination**: Remove all contaminated clothing immediately. Flush affected areas (including eyes) with tepid water or saline for a minimum of 10-20 minutes. Wash the skin meticulously with soap and water to remove residual pesticide.
*   **Gastrointestinal Decontamination**: Induction of emesis (using syrup of ipecac) is absolutely contraindicated due to the high risk of pulmonary aspiration. Cautious gastric evacuation may be considered if the substance is highly toxic, but routine gastric lavage is not recommended unless the airway is strictly protected.

#### 3. Specific Antidotes
Pharmacologic therapy relies on two primary antidotes: [[atropine]] (to reverse life-threatening muscarinic effects) and pralidoxime (PAM) (to reactivate the inactivated enzyme).

| Antidote | Dosage and Administration | Key Management Considerations |
| :--- | :--- | :--- |
| **Atropine** | Initial bolus: 0.02 mg/kg/dose IV. If there is no improvement after 5 minutes, administer repeat boluses at 0.05 mg/kg/dose. | Repeat boluses until the heart rate is appropriate for age, systolic blood pressure is >5th centile, and the chest is clear of secretions. Once the patient is stable, start a continuous infusion at 10-20% of the cumulative bolus dose. If atropine toxicity occurs, stop the infusion, wait 30 minutes, and restart at a lower dose. |
| **Pralidoxime (PAM)** | 25 mg/kg IV over 20-30 minutes, followed by a continuous infusion of 10-20 mg/kg/hr in normal saline. | Continue the PAM infusion until atropine is no longer required for 12-24 hours and the patient has been extubated. Note: Pralidoxime is not administered for confirmed carbamate toxicity, as those patients typically recover within 24 hours without it. |

#### 4. Adjunctive Therapies & Monitoring
*   Carefully record pupil size, degree of sweating, pulse rate, and blood pressure immediately following the first dose of atropine.
*   Treat atropine-induced agitation by providing appropriate sedation using [[benzodiazepines]].
*   If weaning from mechanical ventilation on a pressure support mode, continue mechanical respiratory support if the tidal volume remains <6 mL/kg.
*   If the clinical features of the cholinergic crisis recur at any point, promptly resume treatment with both atropine and pralidoxime.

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
