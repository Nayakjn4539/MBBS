---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 175
---

# Salicylate poisoning and Management

### Salicylate Poisoning

#### Overview

- **Definition:** Toxic exposure to salicylates, most commonly [[Aspirin#Aspirin|Aspirin]] (acetylsalicylic acid) or Methyl salicylate (oil of wintergreen).
- **Vulnerable Populations:** Most often seen as an acute medical emergency in children (due to accidental ingestion) or adults (due to attempted suicides).
- **Toxicity Threshold:** The lethal dose in adults is approximately 10 to 30 grams of Aspirin. Methyl salicylate is highly toxic and concentrated; as little as 4 mL can cause severe systemic toxicity in children.

#### Pathophysiology of Salicylate Toxicity

The toxic mechanism is complex and multiphasic, primarily affecting cellular metabolism and the [[Central Nervous System]] (CNS).

- **Uncoupling of Oxidative Phosphorylation:** This occurs mainly in skeletal muscle. It halts ATP production while dramatically increasing oxygen consumption and carbon dioxide production. This massive metabolic shift leads to [[Hyperthermia]] and contributes to [[Metabolic acidosis]] through the systemic accumulation of [[Lactic Acid Formation|lactic acid]], pyruvic acid, and acetoacetic acid.
- **Direct Respiratory Center Stimulation:** Salicylates directly stimulate the respiratory center in the medulla, causing profound hyperventilation. This leads to an initial [[Respiratory alkalosis]].
- **Complex Acid-Base Disturbance:**
  1.  _Phase 1 (Early):_ Hyperventilation causes Respiratory alkalosis. The kidneys attempt to compensate by excreting bicarbonate.
  2.  _Phase 2 (Intermediate):_ As toxicity progresses, accumulated organic acids (from uncoupled metabolism) cause Metabolic acidosis. The patient enters a state of mixed acid-base disorder.
  3.  _Phase 3 (Late/Severe):_ High doses eventually depress the respiratory center, leading to CO2 retention. Superimposed on the already depleted plasma bicarbonate, this causes a terminal uncompensated [[Respiratory acidosis]].
- **Platelet Dysfunction:** Depressed [[Platelets|platelet aggregation]] occurs due to irreversible cyclooxygenase inhibition, increasing the risk of hemorrhage.

> [!warning] Diagram Alert
> Flowchart demonstrating the multiphasic acid-base disturbances in salicylate poisoning, starting from uncoupling of oxidative phosphorylation and medullary stimulation down to the terminal mixed metabolic and respiratory acidosis

#### Clinical Features

Clinical presentation depends on the chronicity and dose of the exposure.

##### Mild to Moderate Toxicity (Salicylism)

- **[[Tinnitus]]** (ringing in the ears - a classic early hallmark sign)
- High-tone [[Sensorineural Deafness|deafness]]
- Headache and dizziness
- Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] (often due to central chemoreceptor trigger zone stimulation and local gastric mucosal irritation)
- Sweating and intense [[thirst]]
- Hyperpnea (hyperventilation)

##### Severe Acute Toxicity

- **CNS Effects:** Initial stimulation (delirium, psychosis, convulsions) followed by profound depression (stupor, [[coma]]).
- **Systemic Effects:** Severe Hyperpyrexia (hyperthermia), marked dehydration (due to vomiting, sweating, and hyperpnea), and vasomotor depression leading to circulatory collapse.
- **Death:** Usually occurs due to central respiratory failure and cardiovascular collapse.

_Mnemonic for Salicylate Poisoning Symptoms:_ **ASPIRIN**

- **A**ltered mental status (delirium, coma)
- **S**weating and **S**alicylism
- **P**anting (Hyperventilation/Hyperpnea)
- **I**ncreased temperature (Hyperpyrexia)
- **R**inging in ears (Tinnitus)
- **I**ntestinal upset (Nausea/Vomiting)
- **N**et acid-base disturbance

#### Management of Salicylate Poisoning

Treatment is largely supportive, targeted at preventing further gastrointestinal absorption, correcting fluid/electrolyte deficits, and accelerating systemic elimination.

| Management Step                      | Clinical Action / Rationale                                                                                                                                                                                                                                                                                        |
| :----------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Resuscitation & Supportive Care**  | Maintain airway, breathing, and circulation. Administer Intravenous fluids (saline/dextrose) to correct profound dehydration. Implement active cooling (e.g., tepid sponging) for Hyperthermia.                                                                                                        |
| **Gastrointestinal Decontamination** | Perform [[Gastric lavage]] if the patient presents early after a massive ingestion. Administer Multiple-Dose Activated Charcoal (MDAC) to bind unabsorbed drug in the gut and enhance elimination via gut dialysis.                                                                                            |
| **Alkalinization of Urine**      | Administer intravenous [[Sodium bicarbonate]] to alkalinize the urine (target pH > 7.5). This promotes **ion trapping** of the acidic salicylate in the renal tubules, preventing reabsorption and drastically enhancing its renal excretion. It simultaneously helps correct the systemic Metabolic acidosis. |
| **Electrolyte Correction**           | Closely monitor and correct [[hypokalemia]]. Potassium supplementation is necessary because urine alkalinization is completely ineffective if the patient is hypokalemic (the kidneys will preferentially retain H+ in exchange for K+).                                                                           |
| **Extracorporeal Elimination**       | Hemodialysis is highly effective for rapidly clearing the drug. It is indicated for severe poisoning, extremely high serum salicylate levels, [[Acute renal failure\|renal failure]], severe refractory [[acidosis]], [[Hemodynamic Pulmonary Edema\|pulmonary edema]], or worsening neurological symptoms.                                                      |

_Mnemonic for Salicylate Management:_ **ABCD**

- **A**ctivated charcoal (MDAC)
- **B**icarbonate (Urine alkalinization)
- **C**ooling and **C**orrection of fluids/electrolytes
- **D**ialysis (Hemodialysis for severe cases)

---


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
