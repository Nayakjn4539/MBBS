---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1123
---
# Postsynaptic Inhibition

### Postsynaptic Inhibition in the Central Nervous System

Postsynaptic inhibition is a fundamental mechanism within the [[central nervous system]] (CNS) designed to stabilize neuronal circuits, prevent excessive spread of electrical impulses, and provide precise control over motor and sensory outputs. It occurs when an inhibitory neurotransmitter is released from a presynaptic nerve terminal onto a postsynaptic neuron, leading to a decrease in the probability that the postsynaptic cell will generate an [[action potential]].

#### Mechanism of Action
The core physiological event in direct postsynaptic inhibition is the generation of an inhibitory postsynaptic potential (IPSP).

*   **Receptor Activation:** Inhibitory neurotransmitters bind to specific ionotropic or metabotropic receptors on the postsynaptic membrane.
*   **Ion Channel Opening:** This binding primarily triggers the opening of ligand-gated chloride channels (allowing Cl⁻ influx) or potassium channels (allowing K⁺ efflux). 
*   **Hyperpolarization:** The net movement of negative charge into the cell or positive charge out of the cell moves the [[membrane potential]] further away from the firing threshold (creating a more negative state than the resting potential).
*   **Shunting Inhibition:** Even if the reversal potential for the ion is near the resting membrane potential, the opening of these channels dramatically decreases the membrane's input resistance. This "shunts" or short-circuits any excitatory currents (like [[excitatory postsynaptic potentials]], EPSPs) arriving at the same time, preventing them from reaching the axon hillock.

> [!warning] Diagram Alert
> A schematic of a synapse showing the release of GABA/Glycine from the presynaptic terminal, binding to postsynaptic receptors, the influx of Cl- ions, and the resulting hyperpolarizing wave of an IPSP on a voltage-time graph

---

#### Major Inhibitory Neurotransmitters

The two primary inhibitory neurotransmitters driving postsynaptic inhibition in the central nervous system are [[Gamma-Aminobutyric Acid|GABA]] (γ-aminobutyric acid) and [[glycine]].

| Neurotransmitter | Primary Location                                             | Mechanism                                                                                         | Clinical Relevance / Antagonist                                                           |
| :--------------- | :----------------------------------------------------------- | :------------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------- |
| **GABA**         | Brain and retina (major inhibitory transmitter of the brain) | Increases Cl⁻ conductance (via GABAA receptors) or increases K⁺ conductance (via GABAB receptors) | Tetanus toxin (blocks release); Barbiturates (agonists)                                   |
| **Glycine**      | Spinal cord and brainstem                                    | Increases Cl⁻ conductance                                                                         | [[Strychnine]] (antagonizes glycine, leading to severe convulsions and spastic paralysis) |

*Mnemonic:* **GABA** keeps the **G**lobe (brain) quiet, while **Glycine** glides down the **S**pine (spinal cord).

---

#### Organization of Inhibitory Systems

In the highly interconnected networks of the CNS, postsynaptic inhibition is organized into several distinct circuit patterns to modulate neural activity.

##### 1. Direct Inhibition (Reciprocal Inhibition)
In direct inhibition, an incoming afferent signal directly excites an inhibitory interneuron, which then releases inhibitory neurotransmitters onto a target postsynaptic neuron. 
*   **Classic Example:** The [[stretch reflex]] (myotatic reflex). When a skeletal muscle is stretched, afferent fibers from muscle spindles enter the spinal cord. They directly excite the [[alpha motor neurons]] of the stretched muscle (causing contraction) while simultaneously exciting an inhibitory interneuron. This interneuron releases an inhibitory transmitter to produce an IPSP in the motor neurons of the **antagonistic muscle**, causing it to relax.

##### 2. Negative Feedback Inhibition (Recurrent Inhibition)
A highly active neuron limits its own firing and the firing of adjacent synergistic neurons through a negative feedback loop.
*   **Classic Example:** Renshaw cell inhibition in the spinal cord. A spinal alpha motor neuron sends a recurrent collateral axon back into the spinal cord gray matter before leaving for the periphery. This collateral excites a Renshaw cell (an inhibitory interneuron). The Renshaw cell then releases glycine back onto the cell body of the very same motor neuron (and its neighbors) to induce an IPSP, thereby preventing over-excitation and excessive muscle contraction.

> [!warning] Diagram Alert
> A circuit diagram of a spinal motor neuron showing its main axon projecting to a muscle and a collateral axon looping back to synapse on a Renshaw cell, which in turn projects back to inhibit the original motor neuron

##### 3. Feed-Forward Inhibition
This type of inhibition limits the duration or lateral spread of an excitatory signal. The same excitatory input that activates a principal neuron simultaneously activates an inhibitory interneuron that projects to the same principal neuron. Because the inhibitory signal has to cross an extra synapse, it arrives slightly later, effectively "turning off" or sharply limiting the duration of the principal neuron's excitation.
*   **Classic Example:** In the cerebellum, [[mossy fibers]] excite granule cells, whose axons ([[parallel fibers]]) simultaneously excite both Purkinje cells (the main output neurons) and cerebellar basket cells (inhibitory interneurons). The basket cells then heavily inhibit the Purkinje cells. This creates a sharp, brief window of Purkinje cell excitation followed by strong feed-forward inhibition.

---

#### Indirect Inhibition vs. Direct Inhibition

While true postsynaptic inhibition (direct inhibition) is mediated by IPSPs from inhibitory neurotransmitters, neurons can also be "inhibited" indirectly due to their own intrinsic electrical properties. 

*   **Refractory Period:** Following an action potential, voltage-gated Na⁺ channels are inactivated, making the cell completely or partially unresponsive to new excitatory stimuli.
*   **After-hyperpolarization:** The prolonged opening of K⁺ channels after an action potential drives the membrane potential below the normal resting baseline. During this phase, it requires a significantly larger excitatory stimulus to reach the threshold, temporarily depressing the cell's excitability without the release of any inhibitory neurotransmitter.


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
