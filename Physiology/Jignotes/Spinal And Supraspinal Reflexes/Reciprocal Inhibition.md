---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1238
---

# Reciprocal Inhibition

### Definition and Core Concept
Reciprocal inhibition is a fundamental neurologic mechanism wherein the excitation of one group of muscles (the agonist) is automatically and simultaneously coupled with the inhibition of the opposing group of muscles (the antagonist). The neuronal circuit that dictates this relationship is referred to as reciprocal innervation. This mechanism ensures smooth, coordinated, and conflict-free motor movements by preventing opposing muscle groups from working against each other.

### The Neuroanatomical Circuit (Mechanism of Action)
The pathway of reciprocal inhibition is a classic example of a parallel spinal circuit involving both monosynaptic and disynaptic connections:

1. **Sensory Input:** A stimulus (e.g., muscle stretch) activates a sensory receptor, such as the [[muscle spindle]].
2. **Afferent Transmission:** The signal is transmitted to the spinal cord via fast-conducting Group Ia afferent fibers.
3. **Spinal Divergence:** Upon entering the dorsal horn of the spinal cord, the afferent fiber bifurcates to orchestrate two simultaneous actions:
   * **Monosynaptic Excitation:** One branch directly synapses onto the homonymous motor neuron (the alpha motor neuron supplying the stretched agonist muscle), generating an excitatory postsynaptic potential (EPSP) to cause muscle contraction.
   * **Disynaptic Inhibition:** The other branch synapses onto an inhibitory interneuron (specifically, the Golgi bottle neuron). This interneuron subsequently synapses onto the heteronymous motor neuron (the alpha motor neuron supplying the antagonist muscle). 
4. **Efferent Inhibition:** The inhibitory interneuron releases inhibitory neurotransmitters that generate an inhibitory postsynaptic potential (IPSP) in the antagonist motor neuron, effectively relaxing the opposing muscle.

> [!warning] Diagram Alert
> neural circuit of reciprocal inhibition showing group Ia afferent fiber, its excitatory synapse on the agonist alpha motor neuron, and its connection to an inhibitory interneuron that synapses on the antagonist alpha motor neuron

### Neurotransmitters Involved
* **Excitatory Synapse:** The Group Ia afferent fibers release [[Glutamic acid|Glutamate]], which binds to postsynaptic receptors on the agonist alpha motor neuron and the inhibitory interneuron.
* **Inhibitory Synapse:** The inhibitory interneuron releases [[Glycine]] (primarily in the spinal cord) or [[Gamma-aminobutyric acid]] (GABA), which opens chloride channels on the antagonist alpha motor neuron, causing hyperpolarization (IPSP).

### Classic Clinical Examples
Reciprocal innervation is heavily utilized by the [[central nervous system]] in various spinal reflexes:

* **[[Stretch Reflex]] (e.g., Knee jerk reflex):** Tapping the patellar tendon stretches the quadriceps femoris muscle. The resulting reciprocal inhibition causes the quadriceps to contract (kicking the leg forward) while simultaneously inhibiting the antagonistic hamstring muscles to allow the movement to occur freely.
* **[[Withdrawal Reflex]] (Flexor Reflex):** Touching a painful stimulus causes immediate contraction of the flexor muscles to withdraw the limb. Simultaneously, the extensor muscles of the same limb are inhibited.
* **[[Crossed Extensor Reflex]]:** While the injured limb flexes, the contralateral limb must extend to support the body's weight. Therefore, on the contralateral side, extensors are excited while flexors are subjected to reciprocal inhibition.

### Supraspinal Integration
Reciprocal inhibition is not strictly limited to isolated spinal reflexes; it is a vital feature of voluntary motor control governed by supraspinal centers:
* **Voluntary Movement:** When the cerebral cortex sends a descending motor command via the corticospinal tract to execute a voluntary movement, the brain does *not* need to send a separate inhibitory signal to relax the opposing muscle.
* **Automatic Relaxation:** The descending motor signal utilizes the pre-existing reciprocal innervation circuit within the spinal cord. By simply exciting the agonist muscle, the local spinal interneurons automatically inhibit the antagonist, simplifying the processing load on the motor cortex.

### Comparison: Agonist vs. Antagonist during Reciprocal Inhibition

| Feature | Agonist Muscle (Homonymous Muscle) | Antagonist Muscle (Heteronymous Muscle) |
| :--- | :--- | :--- |
| **Synaptic Pathway** | Monosynaptic | Disynaptic |
| **Interneuron Involvement** | None | Yes (Inhibitory interneuron) |
| **Postsynaptic Potential** | Excitatory postsynaptic potential (EPSP) | Inhibitory postsynaptic potential (IPSP) |
| **Neurotransmitter at Motor Neuron** | Glutamate | Glycine / GABA |
| **End Result** | Contraction | Relaxation |

### Mnemonic
To easily remember the physiological outcome of this reflex, use the mnemonic **RELAX**:
**R**eciprocal **E**ffect **L**eaves **A**ntagonists e**X**cluded.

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
