---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1118
---

# Spatial Summation

### Spatial Summation in the Central Nervous System

**Spatial Summation** is a fundamental mechanism of integration within the [[Central Nervous System]] (CNS) whereby multiple presynaptic neurons simultaneously release neurotransmitters to generate localized graded potentials that algebraically add together in a single postsynaptic neuron. Because an individual Excitatory Postsynaptic Potential (EPSP) in the CNS is typically too weak to reach the spiking threshold on its own, the combined effect of multiple synapses firing at once is required to trigger an [[Action Potential]]. 

#### Mechanism of Synaptic Integration
*   **Multiple Inputs**: Numerous synaptic knobs (terminals) from different presynaptic axons synapse at various locations across the dendrites and soma of a postsynaptic cell.
*   **Algebraic Addition**: When these synapses are activated simultaneously, their individual EPSPs (depolarizations) and [[Inhibitory Postsynaptic Potentials]] (IPSPs) (hyperpolarizations) spread electrotonically toward the axon hillock or trigger zone. 
*   **Threshold Achievement**: If the net summated depolarization reaches or exceeds the threshold voltage (e.g., -55 mV) at the initial segment, voltage-gated sodium channels open to generate an Action Potential.

#### The Role of the Length Constant
The physical ability of a neuron to perform spatial summation depends heavily on its passive electrical properties, primarily its **Length Constant**:
*   **Long Length Constant**: The depolarization induced at distal dendritic points can spread to the trigger zone with minimal voltage decrement (loss of signal). This allows widely spaced potentials to successfully summate and elicit an Action Potential.
*   **Short Length Constant**: The local potentials decay rapidly as they travel along the membrane, meaning distal synapses have a much weaker influence at the axon hillock, making spatial summation less effective.

> [!warning] Diagram Alert
> Illustration showing multiple presynaptic nerve terminals synapsing onto different dendrites of a single postsynaptic neuron, demonstrating the algebraic addition of EPSPs traveling to reach threshold at the axon hillock.

### Spatial Summation in Signal Intensity
In addition to integrating signals at a single neuron, the concept of spatial summation applies to the transmission of varying gradations of signal intensity across whole nerve tracts.
*   **Recruitment of Parallel Fibers**: Increasing signal strength is transmitted by exciting a progressively greater number of parallel nerve fibers. 
*   **Receptor Fields**: A strong stimulus (like a deep pinprick) applied to the skin stimulates free nerve endings from many different overlapping pain fibers simultaneously. The degree of stimulation is greatest in the center of the receptor field and diminishes toward the periphery, effectively communicating stimulus intensity and location to the brain through the sheer volume of recruited fibers. 

### Spatial Summation vs. Temporal Summation
To properly understand neural integration, spatial summation is frequently contrasted with [[temporal summation]]:

| Feature | Spatial Summation | Temporal Summation |
| :--- | :--- | :--- |
| **Number of Synapses** | Multiple synapses at different spatial locations | A single synapse |
| **Timing** | Activated simultaneously | Activated repeatedly in rapid succession |
| **Mechanism** | Currents from different locations converge and add together | Successive potentials add onto the decaying tail of the previous potential |
| **Key Passive Property** | Depends on a long **Length Constant** | Depends on a long **Time Constant** |

> **Mnemonic for Summation Types:**
> *   **S**patial = **S**everal **S**ynapses **S**imultaneously (Adding over Space)
> *   **T**emporal = **T**witching **T**wice (Adding over Time)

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
