---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1066
---

# Vitamin B1 Deficiency

### Overview of [[Vitamin B1]] (Thiamine)

Vitamin B1 or thiamine is a water-soluble vitamin that plays a vital role in cellular metabolism, particularly within the Central Nervous System. 

*   **Active Form:** Thiamine is phosphorylated after absorption to form thiamine pyrophosphate, which is the functionally active compound.
*   **Physiological Role:** It acts as an essential coenzyme in decarboxylation reactions (specifically for the enzyme carboxylase) to decarboxylate pyruvic acid during [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]]. It also participates in synthesizing ATP and synthesizing fat from carbohydrates.
*   **Storage:** The reserves of vitamin B1 are stored in the skeletal muscles, [[heart]], liver, kidneys, and bones.

### Pathogenesis of Central Nervous System Injury

A deficiency of thiamine (often seen in chronic alcoholism, poverty, or strict polished rice diets) impairs the complete combustion of carbohydrates, leading to the cellular accumulation of pyruvic acid. Because neural tissues are highly dependent on continuous aerobic metabolism and glucose utilization, the lack of ATP and accumulation of toxic metabolites lead to selective damage to the peripheral nerves and the brain.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of Vitamin B1 deficiency leading to accumulation of pyruvic acid, reduced ATP, and subsequent neuronal necrosis and haemorrhage

### Neurologic Clinical Syndromes

Deficiency of thiamine predominantly affects three target tissues: the peripheral nerves, the heart, and the brain. Within the Central Nervous System and peripheral nerves, the major deficiency syndromes include:

#### 1. Wernicke's Encephalopathy
An acute and potentially life-threatening neurological condition caused by severe thiamine deficiency. 
*   **Clinical Presentation:** Patients present with a classic triad of symptoms. 
    *   *Mnemonic:* **COAT**
        *   **C**onfusion (acute mental status changes)
        *   **O**phthalmoplegia (paralysis of eye muscles, often bilateral)
        *   **A**taxia (unsteady, uncoordinated gait)
        *   **T**hiamine administration (which rapidly reverses the acute symptoms if given early).

#### 2. Korsakoff's Psychosis
This is a chronic, often irreversible neurological condition that results from the persistence of psychotic features following brain haemorrhage in untreated or delayed-treatment Wernicke's encephalopathy.
*   **Clinical Presentation:** Severe memory impairment and psychiatric symptoms.
    *   *Mnemonic:* **RACK**
        *   **R**etrograde amnesia (inability to recall old memories)
        *   **A**nterograde amnesia (inability to form new memories)
        *   **C**onfabulation (inventing memories to fill in the gaps without the intent to deceive)
        *   **K**orsakoff's psychosis

#### 3. Dry Beriberi
While wet beriberi primarily affects the cardiovascular system, dry beriberi represents the peripheral nervous system manifestation of the deficiency.
*   **Clinical Presentation:** Presents with a symmetric [[Inherited Peripheral Neuropathy|peripheral neuropathy]] affecting both motor and sensory systems. Patients exhibit muscle weakness, muscle wasting, and diminished reflexes.

### Morphological Features in the Brain

The structural damage to the brain in Wernicke's encephalopathy and Korsakoff's psychosis is highly characteristic:

*   **Gross (Macroscopic) Features:** 
    *   The lesions are symmetrically distributed.
    *   The most commonly affected areas include the mammillary bodies (hallmark), the [[thalamus]], the floor of the fourth ventricle, and the periaqueductal gray matter.
    *   The tissue shows congestion, petechial haemorrhages, and cystic discoloration in chronic stages.
*   **Microscopic Features:**
    *   Degeneration and [[Tissue Necrosis|necrosis]] of neurons.
    *   Prominent hypertrophy and [[hyperplasia]] of small [[blood vessels]] (capillary proliferation).
    *   Focal haemorrhages accompanied by [[macrophages]] cleaning up the debris.

### Comparison of Wernicke's and Korsakoff's Syndromes

| Feature | Wernicke's Encephalopathy | Korsakoff's Psychosis |
| :--- | :--- | :--- |
| **Onset** | Acute and emergent | Chronic and persistent |
| **Primary Deficit** | Thiamine deficiency causing acute metabolic failure | Structural damage from prior Wernicke's encephalopathy |
| **Key Symptoms** | Confusion, ataxia, ophthalmoplegia | Amnesia (retrograde/anterograde), confabulation |
| **Reversibility** | Reversible with immediate IV thiamine | Largely irreversible (permanent structural damage) |
| **Pathological Lesions** | Acute haemorrhages and vascular hyperplasia | Cystic spaces, gliosis, and macrophages with haemosiderin |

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
