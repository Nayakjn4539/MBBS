---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1067
---

# Vitamin B12 Deficiency

### Pathogenesis of Neurological Damage in Vitamin B12 Deficiency

The Central Nervous System (CNS) requires [[Vitamin B12]] (cobalamin) for the maintenance of intact myelin sheaths. The neurological manifestations arise due to biochemical derangements in lipid metabolism:

*   **Enzyme Cofactor Failure:** Vitamin B12 acts as an essential cofactor for the enzyme methylmalonyl-CoA mutase, which converts [[One-Carbon Metabolism|methylmalonyl-CoA]] to succinyl-CoA (a crucial step in [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]]).
*   **Accumulation of Toxic Metabolites:** Deficiency leads to the build-up of methylmalonic acid (MMA) and propionate. 
*   **Myelin Breakdown:** These accumulated abnormal [[fatty acids]] are erroneously incorporated into neuronal lipids. This biochemically fragile myelin undergoes progressive demyelination and axonal degeneration.

> [!warning] Diagram Alert
> Flowchart illustrating the biochemical pathway block: Vitamin B12 deficiency leading to increased Methylmalonic acid, resulting in defective myelin synthesis and subsequent demyelination

### Subacute Combined Degeneration of the Spinal Cord

The hallmark neuropathological lesion of Vitamin B12 deficiency is [[Vitamin B12 Deficiency#Subacute Combined Degeneration of the Spinal Cord|subacute combined degeneration of the spinal cord]]. The term "combined" refers to the simultaneous demyelination of two major spinal cord tracts:

1.  **Posterior Columns (Dorsal Columns):**
    *   **Function:** Transmit fine touch, vibration, and conscious proprioception.
    *   **Result of Damage:** Loss of vibration and position sense, leading to sensory ataxia (uncoordinated gait) and a positive Romberg sign.
2.  **Lateral Corticospinal Tracts:**
    *   **Function:** Descending motor pathways (upper motor neurons).
    *   **Result of Damage:** Spastic paraparesis, hyperreflexia, weakness, and a positive Babinski sign (extensor plantar response).

> [!warning] Diagram Alert
> Cross-section drawing of the spinal cord highlighting bilateral symmetrical demyelination (pale areas) in the posterior columns and lateral corticospinal tracts

### Clinical Manifestations 

The neurological deficits usually begin insidiously and can present even in the absence of [[megaloblastic anemia]]. 

*   **Peripheral Neuropathy:** Symmetrical paresthesias ("pins and needles" or numbness) in a glove-and-stocking distribution, usually starting in the lower extremities.
*   **Spinal Cord Symptoms:** Progressive weakness, spasticity, and sensory ataxia.
*   **Cerebral/Cognitive Changes:** Irritability, personality changes, memory loss, psychosis, and [[Vascular Dementia|dementia]] (often referred to clinically as "megaloblastic madness").
*   **Optic Neuropathy:** Occasional visual impairment due to [[optic nerve]] involvement.

> **Mnemonic for B12 CNS Effects:**
> **B12** affects the **B**rain, **1** sensory tract, and **2** motor tracts!
> *   **B**rain = Dementia/Psychosis
> *   **1** sensory tract = Dorsal columns (proprioception/vibration)
> *   **2** motor tracts = Lateral corticospinal tracts (spasticity) -> **Combined Degeneration!**

### Laboratory Diagnosis: Differentiating B12 vs. Folate Deficiency

Because both Vitamin B12 deficiency and [[Folic Acid|Folate deficiency]] cause megaloblastic anemia with hypersegmented [[Leukocyte Classification#Neutrophils|neutrophils]], looking at specific CNS biomarkers is crucial to differentiate the two.

| Diagnostic Marker | Vitamin B12 Deficiency | Folate Deficiency |
| :--- | :--- | :--- |
| **Serum Homocysteine** | Elevated | Elevated |
| **Methylmalonic Acid (MMA)** | **Elevated** (Causes myelin damage) | Normal |
| **Neurological Symptoms** | **Present** (Demyelination) | Absent |

### Clinical Warning: The "Folate Trap" 

*   **The Danger:** Administering high doses of folic acid to a patient with unrecognized Vitamin B12 deficiency will successfully bypass the DNA synthesis block, thereby correcting the megaloblastic anemia. 
*   **The Consequence:** While the blood smear normalizes, the underlying B12-dependent lipid metabolism defect remains uncorrected. The neurological damage will silently and rapidly progress, often becoming irreversible. 
*   **Rule of Thumb:** *Always* rule out Vitamin B12 deficiency before treating a macrocytic anemia with [[Folate|folate]].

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
