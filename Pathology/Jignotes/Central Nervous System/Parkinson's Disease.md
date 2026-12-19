---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1055
---

# Parkinson's Disease

### Definition and Overview

Parkinsonism is a clinical syndrome characterized by a chronic, progressive disorder of motor function. [[Parkinson's Disease|Parkinson disease]] (idiopathic parkinsonism) is the most common degenerative disease underlying this syndrome. The fundamental pathology involves the degenerative loss of dopaminergic neurons localized in the [[substantia nigra]] of the [[basal ganglia]]. 

### Etiology and Classification

**1. Primary / Idiopathic**
*   **Parkinson disease**: Accounts for the vast majority of cases. It is strongly related to aging, seen in approximately 2% of older adults. While mostly sporadic with an unknown etiology, rare familial forms exist. Emerging research also highlights a complex relationship between Parkinson disease and [[Gaucher disease]] (a lysosomal storage disorder).

**2. Secondary Parkinsonism**
*   **Toxic Agents**: Exposure to specific neurotoxins, classically **MPTP** (a synthetic opioid contaminant).
*   **Drugs**: Use of dopamine antagonists, such as certain antipsychotics and anti-emetics, which block dopamine receptors.
*   **Infections**: Seen historically as a post-encephalitic syndrome following episodes of viral encephalitis.
*   **Trauma**: Repeated head trauma (e.g., in boxers) can induce structural damage leading to parkinsonian features.

### Pathogenesis

The basal ganglia rely heavily on the [[nigrostriatal pathway]] to initiate and smoothly regulate voluntary movement. This pathway uses [[Dopamine Precursor - Levodopa|dopamine]] as its primary neurotransmitter. 
1. Progressive degeneration of dopaminergic neurons occurs in the pars compacta region of the substantia nigra.
2. This destruction leads to a profound depletion of dopamine within the striatum.
3. Depletion of dopamine disrupts the normal neurochemical balance between the direct (excitatory) and indirect (inhibitory) motor pathways.
4. The net physiological result is an overall inhibition of the motor cortex, leading to the characteristic hypokinetic movement disorder.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of parkinsons disease from dopaminergic neuron loss to motor dysfunction

### Clinical Features

The clinical manifestations of Parkinson disease are predominantly motor-related and progressively worsen over time. 

*   **Resting Tremor**: Often the first symptom; classically described as a "pill-rolling" tremor that is most conspicuous at rest and markedly worsens with emotional stress.
*   **Rigidity**: Increased muscle tone felt throughout the range of motion, typically presenting as "cogwheel" rigidity.
*   **Akinesia/Bradykinesia**: Generalized slowness in the initiation and execution of voluntary movements. 
*   **Postural Instability**: Disordered gait and posture, classically manifesting as a stooped posture with a shuffling, festinating gait and a high risk of falls.

> **Mnemonic for Clinical Features:**
> Remember the word **TRAP**!
> **T** - **T**remor (resting, pill-rolling)
> **R** - **R**igidity (cogwheel)
> **A** - **A**kinesia / Bradykinesia
> **P** - **P**ostural instability 

### Morphologic Features

The diagnostic hallmarks of Parkinson disease are identifiable upon both macroscopic (gross) examination and microscopic evaluation of the brain tissue.

#### Gross Morphology
*   The external surface of the cerebral cortex may appear entirely normal or show mild, non-specific atrophy.
*   Sectioning of the midbrain reveals striking **depigmentation (pallor)** of the substantia nigra and the locus ceruleus.

#### Microscopic Features
*   **Neuronal Loss**: Marked loss of the pigmented dopaminergic neurons in the affected brainstem regions.
*   **Pigment Changes**: Depletion of neuromelanin pigment from the degenerating neurons. This is accompanied by the accumulation of free neuromelanin within surrounding glial cells due to the phagocytosis of necrotic cellular debris.
*   **Lewy bodies**: The pathognomonic diagnostic feature of the disease. These are intracytoplasmic, intensely eosinophilic, elongated or spherical inclusions found within the cytoplasm of the residual intact neurons. 

> [!warning] Diagram Alert
> microscopic drawing of a neuron containing a lewy body next to neuromelanin pigment

### Summary: Primary vs. Secondary Parkinsonism

| Feature | Primary Parkinson disease | Secondary Parkinsonism |
| :--- | :--- | :--- |
| **Etiology** | Idiopathic, aging-related, rare genetic mutations | Drugs (dopamine antagonists), Toxins (MPTP), Trauma, viral encephalitis |
| **Onset** | Insidious, progressive | Can be acute or subacute depending on the underlying cause |
| **Pathologic Hallmark** | Depigmentation of substantia nigra + presence of Lewy bodies | Variable; Lewy bodies are typically absent in drug-induced forms |
| **Reversibility** | Irreversible, progressive neurodegeneration | Potentially reversible if the offending agent (e.g., drug) is discontinued |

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
