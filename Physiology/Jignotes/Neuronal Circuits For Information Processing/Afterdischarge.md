---
status: pending
tags: []
subject: Physiology
topic: Neuronal Circuits For Information Processing
up: 1150
---


# Afterdischarge in Neuronal Circuits

### Definition
Afterdischarge is a neurophysiological phenomenon occurring within a neuronal pool where a signal entering the pool elicits a prolonged output discharge that continues even after the incoming (input) signal has ceased. This sustained output can last from a few milliseconds to several minutes, allowing a brief stimulus to produce a lasting response.

### Mechanisms of Afterdischarge
The [[central nervous system]] utilizes specific functional and structural mechanisms within the neuronal pool to prolong signals:

#### 1. Synaptic Afterdischarge
*   **Pathophysiology:** When an excitatory synapse discharges on the surface of the dendrites or soma of a [[neuron]], a postsynaptic electrical potential develops. 
*   **Duration:** This potential lasts for many milliseconds, especially when long-acting neurotransmitters are involved.
*   **Result:** As long as this postsynaptic electrical potential remains above the excitation threshold, it continues to excite the neuron, causing it to transmit a continuous train of output impulses. Through this mechanism alone, a single instantaneous input signal is converted into a sustained signal output (a series of repetitive discharges).

#### 2. Reverberating Circuits (Oscillatory Circuits)
*   **Pathophysiology:** This is a structural arrangement where neurons within a pool feed back to re-excite the same neurons or earlier neurons in the pathway. 
*   **Duration:** This self-stimulating loop acts as a source of continuous impulses and can prolong the signal for much longer periods than synaptic afterdischarge alone. 
*   **Regulation:** The continuous output from a reverberating circuit is eventually stopped by [[synaptic fatigue]] or actively suppressed by inhibitory circuits.

> [!warning] Diagram Alert
> A schematic showing the two mechanisms of afterdischarge: 1. A single neuron maintaining a prolonged postsynaptic potential, and 2. A reverberating circuit where neuron A stimulates neuron B, which sends a collateral branch back to restimulate neuron A.

### Application in Spinal Reflexes
Afterdischarge plays a crucial role in differentiating the behavior of various spinal reflexes, dictating how long a motor response lasts after the sensory trigger is removed.

| Feature | [[Stretch Reflex]] | [[Withdrawal Reflex]] (Flexor Reflex) |
| :--- | :--- | :--- |
| **Duration of Response** | Reflex stops immediately when the stimulus is withdrawn. | Reflex activity continues even after the withdrawal of the stimulus. |
| **Presence of Afterdischarge** | Absent | Present |
| **Circuitry** | Monosynaptic (mostly) | Polysynaptic (involving reverberating circuits) |
| **Physiological Importance** | Prevents overstretching while maintaining posture and [[muscle tone]]. | Keeps the body part safely away from the noxious stimulus for a prolonged period. |

### Physiological and Clinical Significance
*   **Protective Function:** In the withdrawal reflex, afterdischarge ensures that a limb pulling away from a painful or noxious stimulus (like touching a hot stove) remains retracted long enough for the conscious brain to process the pain and move the entire body to safety.
*   **Signal Amplification:** It allows the central nervous system to take a very brief, instantaneous sensory input and transform it into a prolonged, sustained motor or cognitive response.
*   **Information Transmission:** A reverberating circuit that does not fatigue rapidly can emit continuous signals, which is vital for maintaining baseline physiological states like wakefulness or temporarily holding information in short-term memory.

### Mnemonic
To easily remember the two main mechanisms that keep the neural signal going after the initial trigger stops, think:
**"After the DJ leaves, the S-ound R-everberates!"**
*   **S**ound = **Synaptic Afterdischarge** (long-lasting postsynaptic potentials)
*   **R**everberates = **Reverberating Circuits** (oscillatory feedback loops)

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
