---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1402
---

# Long-term Depression

### Long-Term Depression (LTD)

**Overview and Definition**
Long-term depression (LTD) is a fundamental mechanism of synaptic plasticity characterized by a long-lasting, activity-dependent decrease in the efficacy of synaptic transmission. It is the physiologic counterpart to [[long-term potentiation]] (LTP) and represents a state of reduced synaptic strength resulting from the previous activation history of the synapse. 

**Determinants of Synaptic Efficacy**
The strength and efficacy of synaptic transmission are highly dynamic and are dictated by the firing patterns of the presynaptic neuron. 
*   **Timing and Frequency:** The primary determinants of whether a synapse undergoes facilitation or depression are the precise timing and frequency of [[Action Potential|action potentials]] arriving at the presynaptic terminal. 
*   **Activity-Dependent Reduction:** Unlike posttetanic potentiation or long-term potentiation which increase synaptic strength following high-frequency bursts, long-term depression reduces synaptic efficacy following specific patterns of previous activation (typically prolonged, low-frequency stimulation).

> [!warning] Diagram Alert
> Flowchart comparing the stimulus frequency parameters (high vs. low) and the subsequent divergent pathways leading to either Long-Term Potentiation (LTP) or Long-Term Depression (LTD) at the synapse

**Functional Significance in Memory and Learning**
Both LTD and LTP are the primary cellular correlates for learning and memory formation in the [[central nervous system]]. 
*   **Memory Pruning and Flexibility:** Long-term depression is essential for clearing old, unused memory traces and preventing neural networks from reaching a maximum saturation of synaptic strength. 
*   **Motor Learning:** LTD plays a major role in the [[cerebellum]] for training reflexive motor skills and modifying procedural memory (a form of [[implicit memory]] or nondeclarative memory).
*   **Behavioral Adaptation:** By weakening specific neural circuits, LTD allows for [[habituation]], [[sensitization]], and the unlearning of behaviors that are no longer physiologically or environmentally relevant. 

*(Note: The specific molecular steps of LTD, such as the activation of protein phosphatases and the endocytosis of AMPA receptors, are derived from general external medical knowledge beyond the provided texts to ensure a comprehensive clinical understanding).*

**Molecular Mechanisms of LTD (Extended Medical Context)**
1.  **Receptor Activation:** Low-frequency stimulation leads to a slow, modest influx of calcium ions ($Ca^{2+}$) through NMDA receptors or voltage-gated calcium channels.
2.  **Phosphatase Activation:** Unlike the high calcium spikes in LTP that activate protein kinases, the prolonged low-level calcium rise preferentially activates protein phosphatases (e.g., calcineurin and protein phosphatase 1).
3.  **Receptor Internalization:** These phosphatases dephosphorylate AMPA receptors on the postsynaptic membrane, leading to their [[endocytosis]] (removal from the membrane).
4.  **Decreased Efficacy:** With fewer AMPA receptors available to bind glutamate, the postsynaptic response to future action potentials is significantly blunted.

### Comparison of Long-Term Potentiation and Long-Term Depression

| Feature | Long-term Potentiation (LTP) | Long-term Depression (LTD) |
| :--- | :--- | :--- |
| **Definition** | Long-lasting *increase* in synaptic efficacy | Long-lasting *decrease* in synaptic efficacy |
| **Inducing Stimulus** | High-frequency (tetanic) stimulation | Low-frequency, prolonged stimulation |
| **Synaptic Outcome** | Increased amplitude of [[excitatory postsynaptic potentials]] (EPSPs) | Decreased amplitude of excitatory postsynaptic potentials (EPSPs) |
| **Intracellular Calcium** | Rapid, large magnitude increase | Slow, modest, prolonged increase |
| **Primary Enzyme System** | Protein kinases (e.g., CaMKII, PKC) | Protein phosphatases (e.g., Calcineurin) |
| **AMPA Receptor Dynamics** | Insertion (exocytosis) into the postsynaptic membrane | Removal (endocytosis) from the postsynaptic membrane |
| **Memory Role** | Memory consolidation and strengthening | Memory pruning, flexibility, and motor learning |

**Mnemonic for Synaptic Plasticity Outcomes**
**LTP** = **L**ots of **T**etanic **P**otential (High frequency -> Kinases -> Receptors added)
**LTD** = **L**ow, **T**rickling **D**epression (Low frequency -> Phosphatases -> Receptors removed)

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
