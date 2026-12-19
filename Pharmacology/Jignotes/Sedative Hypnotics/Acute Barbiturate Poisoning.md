---
status: pending
tags: []
subject: Pharmacology
topic: Sedative Hypnotics
up: 401
---

# Acute Barbiturate Poisoning

#### Pathophysiology and Mechanism of Toxicity
[[Barbiturates]] are potent central nervous system depressants that interact with the GABAA receptor-chloride ion channel complex. 
* **Therapeutic Doses:** They potentiate [[gamma-aminobutyric acid]] (GABA) by increasing the duration of chloride channel openings, leading to hyperpolarization of the [[neuron]].
* **Toxic Doses:** At supratherapeutic doses, barbiturates exhibit direct GABA-mimetic action, directly increasing chloride conductance independent of GABA. They also block excitatory glutamate receptors.
* **Consequence:** This produces a profound, non-selective depression of all excitable tissues, primarily affecting the [[central nervous system]] and the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]].

#### Clinical Manifestations
The clinical presentation of acute barbiturate intoxication represents an extension of its pharmacological effects, progressing from [[sedation]] to general anesthesia, and ultimately [[coma]]. 

* **Central Nervous System:** Stupor, coma, flabby musculature (flaccidity), ataxia, and hyporeflexia.
* **Respiratory System:** Shallow and failing respiration. Respiratory depression is the primary cause of death.
* **Cardiovascular System:** Profound fall in [[blood pressure]], venous pooling, cardiovascular collapse, and [[shock]] due to vasomotor center depression and direct decreased cardiac contractility.
* **Renal System:** Renal shutdown or oliguria secondary to prolonged [[Postural Hypotension|hypotension]] and hypoperfusion.
* **Dermatological:** Characteristic bullous eruptions (blisters) may appear on the skin.
* **General Toxidrome:** [[Hypothermia]], decreased bowel sounds, and normal or variable pupillary size.

**Mnemonic for Clinical Features of Barbiturate Poisoning: BARBS**
> **B** - Blood pressure drop (Hypotension)
> **A** - Apnea / Respiratory depression
> **R** - Reflexes decreased (Hyporeflexia and Flaccidity)
> **B** - Bullous eruptions
> **S** - Shock / Stupor

> [!warning] Diagram Alert
> flowchart showing the progressive stages of barbiturate intoxication from sedation to respiratory failure and cardiovascular collapse

#### Diagnosis
*   Diagnosis is primarily clinical, supported by a history of ingestion or access to sedative-hypnotics.
*   Urine toxicology screens can rapidly detect barbiturates via immunoassays.
*   Arterial blood gases ([[Etiology and management of respiratory acidosis|ABG]]) are evaluated to monitor [[respiratory acidosis]] or [[hypoxia]].

#### Management and Treatment
Unlike [[benzodiazepines]], there is **no specific antidote** for barbiturate poisoning. Flumazenil is entirely ineffective and should not be used. Management relies on aggressive [[Missed Miscarriage#Supportive Care|supportive care]], gastrointestinal decontamination, and techniques for enhanced elimination.

##### 1. Supportive Measures (ABC)
*   **Airway & Breathing:** Maintenance of a patent airway is the highest priority. [[Endotracheal intubation]] and positive-pressure artificial respiration with oxygen are required for patients with severe respiratory depression or coma.
*   **Circulation:** Correct hypotension and maintain [[Blood Volume Measurement\|blood volume]] with intravenous fluids. If fluid resuscitation is inadequate, vasopressors are indicated. [[Dopamine Precursor - Levodopa|Dopamine]] is often preferred due to its dual action of raising blood pressure and promoting renal vasodilation to maintain urine output.

##### 2. Gastrointestinal Decontamination
*   **[[Gastric Lavage]]:** Considered if the patient presents shortly after acute ingestion, taking precautions to protect the airway against aspiration.
*   **Activated Charcoal:** Administration of a suspension of activated charcoal prevents further absorption of the drug from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Multiple Dose-Activated Charcoal (MDAC):** Highly effective for barbiturate overdose (specifically phenobarbital). It creates a concentration gradient across the gut lumen, drawing absorbed drug back into the intestines (intestinal dialysis) and interrupts [[Excretion of Drugs#Enterohepatic Recirculation|enterohepatic recirculation]].

##### 3. Enhanced Elimination
*   **Alkaline Diuresis / Urinary Alkalinization:** Highly effective for long-acting barbiturates like phenobarbital (which are primarily eliminated via renal excretion). 
    *   **Mechanism:** Administer intravenous sodium bicarbonate (1 mEq/kg) to raise the urine pH to 7.5-8.0. Because phenobarbital is a weak acid, an alkaline pH transforms the drug into an ionized state in the renal tubules, preventing reabsorption (ion trapping) and enhancing its urinary excretion.
    *   *Note:* Ensure the serum pH does not exceed 7.55 to avoid alkalemia complications.
*   **Hemodialysis / Hemoperfusion:** Indicated in severe intoxication, cardiovascular collapse, or in patients who develop [[acute renal failure]] where diuresis cannot be performed. 

#### Differential Diagnosis: Barbiturate vs. Benzodiazepine Overdose

| Feature | Barbiturate Overdose | Benzodiazepine Overdose |
| :--- | :--- | :--- |
| **Primary Toxicity** | Profound respiratory depression, cardiovascular collapse | Mild CNS depression, ataxia, rarely fatal alone |
| **Mechanism at High Doses** | Direct GABA-mimetic action, increased Cl- conductance | Increases frequency of Cl- channel openings, plateaus |
| **Specific Antidote** | None (Supportive care only) | Flumazenil |
| **Enhanced Elimination** | Alkaline diuresis, MDAC, Hemodialysis | Not generally required or effective |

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
