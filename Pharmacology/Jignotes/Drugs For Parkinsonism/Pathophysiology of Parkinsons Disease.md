---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 432
---

# Pathophysiology of Parkinsons Disease

[[Parkinson's disease]] (PD) is a progressive neurodegenerative disorder of muscle movement that primarily affects the elderly. The clinical presentation is characterized by a classic tetrad of motor symptoms, which occur as a direct consequence of specific neuronal degeneration in the [[central nervous system]].

**Mnemonic to remember the clinical features of PD:**
**TRAP**
*   **T**remor (resting, often described as a "pill-rolling" tremor).
*   **R**igidity (muscular rigidity where limbs resist extension).
*   **A**kinesia / Bradykinesia (slow execution of movement and speech).
*   **P**ostural and gait abnormalities (resulting in a mask-like face and shuffling gait).

---

### Core Neurochemical Defect: The Dopamine-Acetylcholine Imbalance

The fundamental pathology in Parkinson's disease lies within the [[basal ganglia]], a group of subcortical nuclei responsible for smoothing out motor output and reducing basal muscle tone. 

1.  **Loss of Dopaminergic Neurons:** The primary event is the progressive degeneration of dopamine-containing neurons located in the substantia nigra pars compacta (SNpc).
2.  **Depletion of Dopamine:** This neuronal loss leads to a severe deficiency of the neurotransmitter [[Dopamine Precursor - Levodopa|dopamine]] in the neostriatum (the caudate and [[putamen]]).
3.  **Relative Cholinergic Overactivity:** Normal motor control relies on a delicate balance between inhibitory dopaminergic neurons and excitatory cholinergic neurons within the striatum. When dopamine levels plummet, this balance is lost, resulting in a state of relative cholinergic overactivity. 

| Feature | Dopamine (DA) | [[Acetylcholine]] (ACh) |
| :--- | :--- | :--- |
| **Source Location** | Substantia nigra pars compacta | Striatal interneurons |
| **Normal Role in Striatum** | Primarily inhibitory (modulatory) | Excitatory |
| **Status in Parkinson's** | Severely deficient | Normal levels, but functionally hyperactive (unopposed) |
| **Clinical Consequence** | Hypokinesia and bradykinesia | Tremor and muscular rigidity |

---

### Alterations in Basal Ganglia Motor Circuitry 

The output from the striatum to the substantia nigra pars reticulata (SN-PR) and the internal globus pallidus (GP-I) controls the feedback sent to the motor cortex via the [[thalamus]]. This output is managed by two main pathways, both of which are disrupted in Parkinson's disease:

*   **The Direct Pathway:** 
    *   Normally modulated by excitatory D1 receptors.
    *   It releases the inhibitory transmitter [[gamma-aminobutyric acid]] (GABA).
    *   *In PD:* Lack of dopamine decreases activity in this pathway, reducing the intended facilitation of voluntary movement.
*   **The Indirect Pathway:**
    *   Normally modulated by inhibitory D2 receptors.
    *   It utilizes a chain involving both inhibitory (GABAergic relays) and excitatory (glutamatergic terminals) links.
    *   *In PD:* Lack of dopamine leads to overactivity of the indirect pathway, which acts as a "brake" on motor output, contributing heavily to muscle rigidity and hypokinesia.

> [!warning] Diagram Alert
> flowchart showing the direct and indirect pathways of the basal ganglia and how dopamine depletion affects the motor cortex

---

### Cellular Mechanisms of Degeneration

While the exact underlying etiology for the neuronal death remains fully unsolved, several pathophysiological mechanisms are strongly implicated in the destruction of the [[substantia nigra]]:

*   **Protein Aggregation:** The disease is characterized by the intracellular accumulation of abnormal proteins. Specifically, synuclein is a protein found heavily in the brain inclusions (such as Lewy bodies) that are a pathological hallmark of the disease.
*   **Oxidative Stress and Apoptosis:** The progressive neurodegeneration is associated with high levels of [[oxidative stress]], mitochondrial damage, and programmed cell death ([[apoptosis]]) within the targeted dopaminergic neurons.
*   **Excitotoxicity:** Overstimulation of NMDA-glutamate receptors may also contribute to the excitotoxic actions that damage selected areas of the brain.
*   **Environmental and Genetic Factors:** Toxins such as the excitotoxic amino acid beta-methylamino-alanine or chemicals like MPTP can induce parkinsonian syndromes, highlighting the role of environmental stressors alongside genetic predispositions. 

### Pharmacological Target Implications
Because the disease involves a loss of cells capable of synthesizing dopamine, early therapy with a dopamine precursor like levodopa relies on the remaining 20% of viable dopaminergic neurons to convert it into active dopamine. As the disease progresses and more neurons die, this conversion capacity drops, leading to motor fluctuations (the "wearing off" effect). Secondary strategies focus on inhibiting the breakdown of dopamine using [[COMT inhibitors]] and [[MAO-B inhibitors]], or directly stimulating receptors with dopamine agonists. Furthermore, anticholinergic agents are utilized to block the unopposed cholinergic transmission, helping to alleviate the characteristic tremors.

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
