---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1121
---

# Synaptic Fatigue

**Definition**
Synaptic fatigue is a phenomenon observed within the [[central nervous system]] where the rapid, repetitive stimulation of excitatory synapses leads to a progressive decline in the firing rate of the postsynaptic neuron. While the initial response features a very high volume of discharges, the transmission becomes progressively weaker in succeeding milliseconds or seconds as the intense period of excitation continues.

**Mechanism of Action**
*   **Depletion of Stores:** The primary underlying cause of synaptic fatigue is the exhaustion or depletion of neurotransmitter vesicles stored within the presynaptic terminals.
*   **Demand Exceeds Supply:** During high-frequency stimulation, the rapid rate of neurotransmitter release exceeds the rate at which new vesicles can be synthesized, recycled, or mobilized to the active zones of the presynaptic membrane.
*   **Decreased Postsynaptic Response:** As fewer vesicles are released with each arriving [[action potential]], the magnitude of the resulting [[excitatory postsynaptic potentials]] (EPSPs) decreases. Eventually, these potentials fail to reach the threshold for excitation in the postsynaptic neuron, leading to a drop in the firing rate.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from rapid repetitive presynaptic stimulation to the depletion of neurotransmitter vesicles and the eventual decrease in postsynaptic firing rate

**Physiological Significance**
Synaptic fatigue is not a pathological failure, but rather an exceedingly important protective mechanism for the [[Examination of the Newborn#Nervous System|nervous system]]. 
1. **Stabilization of Neural Circuits:** It prevents the runaway re-excitation of interconnected neuronal circuits (such as reverberating circuits). Without fatigue, an excitatory signal could set off a continuous cycle of uncontrolled signals, consuming the circuits of the brain and preventing the processing of new information.
2. **Termination of Seizures:** It is considered the most important mechanism by which the severe excess excitability of the brain during an epileptic seizure is finally subdued, allowing the seizure to naturally cease.
3. **Reflex Decrement:** Fatigue is responsible for the progressive weakening (decrement) of certain reflex responses upon repeated stimulation, such as the flexor reflex (a type of [[withdrawal reflex]]). The shorter the time interval between successive nociceptive stimuli, the less intense the subsequent reflex response will be.

**Comparison with Neuromuscular Junction (NMJ) Fatigue**
While central synapses fatigue readily to protect the brain, the neuromuscular junction generally possesses a very high safety factor (each impulse produces about three times the [[end plate potential]] needed to stimulate the muscle fiber). However, if a motor nerve fiber is stimulated at extreme rates (e.g., >100 times per second for several minutes), the number of acetylcholine vesicles diminishes so much that impulses fail to pass into the skeletal muscle fiber. This peripheral equivalent is known as [[fatigue of the neuromuscular junction]].

**Comparison: Normal vs. Fatigued Synapse**

| Feature | Normal Synaptic Transmission | Fatigued Synaptic Transmission |
| :--- | :--- | :--- |
| **Stimulation Frequency** | Low to moderate | Rapid, repetitive, and intense |
| **Vesicle Availability** | Sufficient (Synthesis matches demand) | Depleted (Release exceeds replenishment) |
| **Postsynaptic Firing** | Consistently follows presynaptic input | Progressively decreases to eventual cessation |
| **Physiological Role** | Standard signal transmission | Protects against neuronal overexcitation |

**Mnemonic**
To remember the key features and purpose of Synaptic Fatigue, remember that it makes overexcited circuits **S-T-O-P**:
*   **S**ubdues epileptic seizures
*   **T**ransmitter vesicle depletion is the main cause
*   **O**verexcitation is prevented
*   **P**rotective mechanism for the central nervous system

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
