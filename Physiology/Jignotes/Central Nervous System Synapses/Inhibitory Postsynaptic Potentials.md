---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1117
---

# Inhibitory Postsynaptic Potentials

### **Inhibitory Postsynaptic Potentials (IPSPs)**

An inhibitory postsynaptic potential (IPSP) is a localized, graded, non-propagated change in the [[resting membrane potential]] that makes a postsynaptic neuron less likely to generate an [[action potential]]. 

#### **Mechanism of IPSP Generation**
The generation of an IPSP depends on the binding of an inhibitory neurotransmitter to specific receptor proteins on the postsynaptic membrane. This interaction alters the membrane's permeability to specific ions:
1. **Chloride Influx:** Opening of ligand-gated chloride channels allows negatively charged chloride ions ($Cl^-$) to enter the cell down their concentration gradient.
2. **Potassium Efflux:** Opening of potassium channels allows positively charged potassium ions ($K^+$) to exit the cell.
3. **Hyperpolarization:** The net addition of negative charges inside the cell or the loss of positive charges makes the intracellular environment more negative (e.g., shifting from a resting membrane potential of -70 mV to -75 mV). This moves the [[membrane potential]] further away from the firing threshold, temporarily suppressing neuronal excitability.

*Note:* Even if the reversal potential for chloride is equal to the resting membrane potential (resulting in no measurable hyperpolarization), the opening of chloride channels drastically decreases the input resistance of the neuronal membrane. This creates a **shunting effect** (short-circuiting), which severely diminishes the depolarizing impact of any simultaneous [[excitatory postsynaptic potentials]] (EPSPs).

> [!warning] Diagram Alert
> mechanism of inhibitory postsynaptic potential showing chloride influx and potassium efflux hyperpolarizing the cell membrane

#### **Major Inhibitory Neurotransmitters and Receptors**
The two primary inhibitory neurotransmitters in the [[central nervous system]] (CNS) are [[gamma-aminobutyric acid]] (GABA) and [[glycine]].

| Neurotransmitter | Primary CNS Location | Receptor Type | Mechanism of Action |
| :--- | :--- | :--- | :--- |
| **[[Gamma-Aminobutyric Acid\|GABA]]** | Brain (most abundant) and [[retina]] | GABA_A receptor (Ionotropic) | Directly opens $Cl^-$ channels to mediate fast IPSPs. |
| **GABA** | Brain and spinal cord | GABA_B receptor (Metabotropic) | Couples via [[G Proteins\|G proteins]] to open $K^+$ channels and close $Ca^{2+}$ channels, mediating slow IPSPs. |
| **Glycine** | Spinal cord and brainstem | Glycine receptor (Ionotropic) | Directly opens $Cl^-$ channels to mediate fast IPSPs. |

> **Mnemonic:** 
> To remember the main inhibitory transmitters and their primary ion, use **"Inhibitors 'G'uard the 'C'ell"**: 
> **G**ABA & **G**lycine open **C**hloride channels to prevent firing.

#### **Types of Synaptic Inhibition in the CNS**
Inhibition within the central nervous system is highly structured and manifests in several distinct circuit patterns:

*   **[[Postsynaptic Inhibition]] (Direct Inhibition):** 
    An inhibitory interneuron releases a neurotransmitter directly onto the soma or dendrites of the target cell, generating an IPSP. 
    *   *Example:* Reciprocal innervation in the [[stretch reflex]], where activation of a [[muscle spindle]] excites the motor neuron of the agonist muscle while simultaneously driving an inhibitory interneuron to hyperpolarize the motor neuron of the antagonist muscle.
*   **Presynaptic Inhibition:** 
    An inhibitory synapse occurs directly on the presynaptic terminal of an excitatory neuron (axoaxonic synapse). Activation of this synapse increases $Cl^-$ conductance in the presynaptic terminal, which subtly depolarizes the terminal, inactivates voltage-gated calcium channels, and directly reduces the amount of [[Neurotransmitter Exocytosis|neurotransmitter]] released into the [[synaptic cleft]]. 
    *   *Clinical Correlation:* Acts as a powerful mechanism to gate pain transmission in the dorsal horn of the spinal cord.
*   **Negative Feedback Inhibition (Recurrent Inhibition):** 
    A stimulated neuron sends a collateral axon to excite an inhibitory interneuron, which then turns around and synapses back onto the original firing neuron to inhibit it. This prevents over-excitation.
    *   *Example:* A spinal motor neuron sends a collateral axon to excite a Renshaw cell (an inhibitory interneuron). The Renshaw cell releases glycine back onto the motor neuron to suppress its activity.
*   **[[Feed-forward Inhibition]]:** 
    An afferent excitatory pathway stimulates both a target neuron and an inhibitory interneuron. The interneuron then inhibits the target neuron, creating a brief, strictly timed window of excitation before shutting it down.
    *   *Example:* Cerebellar basket cells producing IPSPs in Purkinje cells to tightly regulate motor coordination.

> [!warning] Diagram Alert
> circuit diagrams comparing postsynaptic presynaptic recurrent and feed forward inhibition

#### **Synaptic Integration of IPSPs**
A single [[neuron]] continually receives thousands of excitatory and inhibitory inputs. The soma acts as an integrator through spatial and temporal summation:
*   **[[Spatial Summation]]:** IPSPs and EPSPs generated simultaneously at different locations on the dendritic tree algebraically summate as they travel toward the axon hillock (initial segment).
*   **[[Temporal Summation]]:** Successive IPSPs generated from the same synapse in rapid succession summate over time, driving the membrane potential deeper into hyperpolarization.
If the integrated inhibitory postsynaptic potentials override or perfectly shunt the excitatory postsynaptic potentials, the membrane potential fails to reach the threshold voltage, and the neuron remains silent.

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
