---
status: pending
tags: []
subject: Physiology
topic: Neuronal Circuits For Information Processing
up: 1149
---

# Reciprocal Inhibition Circuit

#### Definition
A Reciprocal Inhibition Circuit is a specialized type of neuronal circuit wherein an incoming sensory signal or nerve impulse triggers an excitatory output signal going in one direction while simultaneously generating an inhibitory output signal going in another direction. 

#### Mechanism of Action
The mechanism by which this dual action is achieved involves the use of an intermediate inhibitory neuron:
*   **Excitatory Pathway**: The incoming input nerve fiber directly synapses with and excites the primary output pathway.
*   **Inhibitory Pathway**: The same input nerve fiber sends a collateral branch to stimulate an intermediate inhibitory neuron (often simply called an interneuron).
*   This interneuron secretes an inhibitory neurotransmitter (such as [[glycine]] or [[Gamma-Aminobutyric Acid|GABA]]), which hyperpolarizes the secondary output pathway, effectively blocking or inhibiting its transmission.

> [!warning] Diagram Alert
> Neuronal circuit showing an input fiber directly exciting an output pathway while simultaneously exciting an intermediate inhibitory neuron that inhibits a second output pathway

#### Table: Excitatory vs. Inhibitory Components in Reciprocal Inhibition
| Feature | Primary Pathway (Agonist) | Secondary Pathway (Antagonist) |
| :--- | :--- | :--- |
| **Synapse Type** | Direct synapse from input fiber (Monosynaptic) | Polysynaptic (via intermediate inhibitory neuron) |
| **Neurotransmitter Effect** | Excitatory (e.g., glutamate) | Inhibitory (e.g., glycine or GABA) |
| **Postsynaptic Response** | Excitatory postsynaptic potential (EPSP) | Inhibitory postsynaptic potential (IPSP) |
| **Functional Outcome** | Contraction / Activation | Relaxation / Inhibition |

#### Physiological Significance
*   **Control of Antagonistic Muscle Pairs**: It is the characteristic circuit for controlling antagonistic pairs of muscles. For instance, when a signal is transmitted through the spinal cord to cause forward movement of a leg, it excites the agonist muscle (e.g., flexors) and simultaneously inhibits the antagonist muscle (e.g., extensors) so they do not oppose the movement.
*   **Prevention of Neuronal Overactivity**: This type of circuit is crucial in preventing overactivity and regulating signal spread in many parts of the brain and [[central nervous system]].
*   **[[Reflex Arc]] Integration**: It is the foundational mechanism for spinal reflexes, ensuring smooth and coordinated motor responses.

#### Example: The [[Stretch Reflex]] (Myotatic Reflex)
The classic clinical example of reciprocal inhibition is the stretch reflex (such as the knee-jerk reflex):
1.  **Stimulus**: Stretching of muscle spindles (stretch receptors) in a skeletal muscle.
2.  **Afferent input**: Impulses travel via Ia afferent fibers to the spinal cord.
3.  **Excitatory response**: The afferent fibers directly synapse with and excite the motor neurons supplying the same muscle, causing an EPSP and subsequent muscle contraction.
4.  **Inhibitory response**: Simultaneously, the same afferent fibers synapse on an inhibitory interneuron. This interneuron produces an IPSP in the motor neurons supplying the antagonistic muscle, causing it to relax. This highly coordinated physiologic phenomenon is specifically known as reciprocal innervation.

*Mnemonic:*
To remember the sequence of the Reciprocal Inhibition Circuit, think of **EIEIO**:
*   **E**xcitation of the primary pathway (agonist)
*   **I**nput collateral stimulates an
*   **E**xcitatory-to-**I**nhibitory interneuron
*   **O**utput is inhibited (antagonist)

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
