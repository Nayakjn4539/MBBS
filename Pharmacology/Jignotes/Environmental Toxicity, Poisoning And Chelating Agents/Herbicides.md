---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1372
---

# Herbicides

*Please note: The detailed information regarding specific herbicide classes, their mechanisms, clinical features, and specific treatments includes information from outside of the given sources, which you may want to independently verify. The provided sources primarily establish the basic definition and principles of pesticide poisoning.*

### Overview of Herbicides

*   Herbicides are a category of [[pesticides]] designed to inhibit the growth of or kill weeds and herbs. 
*   Human beings may be exposed to these toxic agents via an occupational hazard, through contaminated food consumption, or directly from the environment.
*   Unlike organophosphates and carbamates, which primarily target the nervous system, herbicides generally cause profound localized tissue damage, disruption of cellular metabolism, or multi-organ failure.

### Major Classes of Herbicides and their Toxicology

#### 1. Bipyridyl Compounds (Paraquat and Diquat)
*   **Mechanism of Toxicity:** Paraquat undergoes redox cycling to generate highly destructive [[reactive oxygen species]] (ROS), leading to severe [[lipid peroxidation]] and cell membrane destruction. It selectively accumulates in the alveolar pneumocytes (Type I and II cells) via the polyamine transport system.
*   **Clinical Features:**
    *   **Phase 1 (GI Phase - 1 to 5 days):** Corrosive mucosal injury causing oropharyngeal ulcerations, [[hematemesis]], and severe [[Chronic abdominal pain|abdominal pain]].
    *   **Phase 2 (Hepatorenal Phase - 2 to 5 days):** [[Acute kidney injury]] and hepatic necrosis.
    *   **Phase 3 (Pulmonary Phase - days to weeks):** Progressive pulmonary fibrosis and [[acute respiratory distress syndrome]] (ARDS), which is the most common cause of death.
*   **Management:**
    *   **GI Decontamination:** Prompt administration of Fuller's earth or activated charcoal to bind the poison.
    *   **Oxygen Therapy Restriction:** Supplemental oxygen should be strictly avoided (unless severe hypoxia is present) because oxygen fuels the generation of ROS and accelerates lung damage.
    *   **Enhanced Elimination:** Hemoperfusion is effective if performed early in the clinical course.

#### 2. Glyphosate (Roundup)
*   **Mechanism of Toxicity:** Inhibits the plant enzyme EPSP synthase. Human toxicity is primarily attributed to the surfactant used in the commercial formulation (e.g., polyoxyethyleneamine or POEA), which causes massive fluid shifts and mitochondrial toxicity.
*   **Clinical Features:**
    *   Severe gastrointestinal irritation, vomiting, and aspiration pneumonitis.
    *   Refractory [[Postural Hypotension|hypotension]], [[cardiac arrhythmias]], and [[cardiogenic shock]].
    *   [[Metabolic acidosis]] and [[Acute renal failure|renal failure]].
*   **Management:**
    *   Aggressive supportive care with intravenous fluids and vasopressors.
    *   Hemodialysis may be indicated for severe metabolic acidosis or renal failure.

#### 3. Chlorophenoxy Herbicides (2,4-D and 2,4,5-T)
*   **Mechanism of Toxicity:** Act as plant growth regulators. In humans, they cause uncoupling of [[Oxidative Phosphorylation|oxidative phosphorylation]] and direct skeletal muscle toxicity.
*   **Clinical Features:**
    *   **Neuromuscular:** Muscle weakness, fasciculations, myotonia, and [[Inherited Peripheral Neuropathy|peripheral neuropathy]].
    *   **Systemic:** Metabolic acidosis, [[hyperthermia]], and [[rhabdomyolysis]].
*   **Management:**
    *   Alkaline diuresis (administration of [[sodium bicarbonate]]) to ionize the weak acid herbicide and enhance its renal excretion.

### Summary of Herbicide Poisoning

| Herbicide Class | Target Organ / Mechanism | Key Clinical Features | Specific Management |
| :--- | :--- | :--- | :--- |
| **Paraquat** | Lungs (ROS generation) | Corrosive GI injury, pulmonary fibrosis | Fuller's earth, restrict oxygen, hemoperfusion |
| **Glyphosate** | Systemic (Surfactant toxicity) | Shock, arrhythmias, metabolic acidosis | Supportive care, IV fluids, hemodialysis |
| **Chlorophenoxy (2,4-D)** | Muscles (Uncoupling oxidative phosphorylation) | Myotonia, muscle weakness, rhabdomyolysis | Alkaline diuresis (Sodium bicarbonate) |

> [!warning] Diagram Alert
> flowchart illustrating the mechanism of paraquat toxicity from ingestion to reactive oxygen species generation, accumulation in alveolar pneumocytes, and eventual pulmonary fibrosis

### General Emergency Management of the Poisoned Patient
A stepwise care approach is critical for the successful management of any poisoning case, including herbicides:
1.  **Diagnosis:** Maintain a high index of suspicion based on sudden onset of symptoms (unexplained nausea, vomiting, diarrhea, altered sensorium) and identify the specific poison if possible.
2.  **Basic Principles:** Focus on immediate stabilization, ensuring airway, breathing, and circulation (ABC).
3.  **Antidotal and Supportive Therapy:** Administer specific [[antidotes]] if available (though rare for herbicides) and initiate aggressive symptomatic treatment.
4.  **Prevent Complications:** Anticipate late-stage sequelae (e.g., waiting for pulmonary signs in Paraquat poisoning) and prevent recurrence.

### Mnemonic
To remember the key features of **PARAQUAT** poisoning:
*   **P** - **P**ulmonary fibrosis (classic late complication)
*   **A** - **A**void Oxygen (fuels ROS)
*   **R** - **R**eactive Oxygen Species (mechanism of toxicity)
*   **A** - **A**cute Kidney Injury
*   **Q** - **Q**uickly give Fuller's Earth
*   **U** - **U**lcerations (Oral/GI mucosal corrosions)
*   **A** - **A**lveolar pneumocyte targeting
*   **T** - **T**oxic to liver (hepatic necrosis)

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
