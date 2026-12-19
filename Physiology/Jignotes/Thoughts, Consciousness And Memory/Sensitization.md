---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1404
---

# Sensitization

### Sensitization in Memory and Learning

**Definition and Overview**
*   **Sensitization** is a fundamental form of **nonassociative learning** and a subtype of **[[implicit memory]]** (nondeclarative memory).
*   It is characterized by an *enhanced* or *exaggerated* physiological and behavioral response to a benign stimulus after exposure to a noxious, intense, or painful stimulus.
*   Unlike **[[habituation]]** (which is a "negative memory" that suppresses responses to insignificant events), sensitization acts as a "positive memory" that amplifies the responsiveness of a **neuronal circuit** to ensure heightened awareness and reaction to potential threats.
*   The neural circuits for implicit memory forms like sensitization primarily involve **reflex pathways** and areas like the **[[cerebellum]]**, **[[amygdala]]**, and **striatum**, rather than relying on the **[[hippocampus]]** which is used for explicit memory.

**Physiological Mechanism of Sensitization (The *Aplysia* Model)**
Extensively studied by Eric Kandel in the marine snail *Aplysia*, sensitization relies on chemical changes at the **presynaptic terminal** or **postsynaptic neuronal membrane**. The classic model involves two key terminals:
1.  **Sensory terminal**: The primary afferent nerve ending that transmits the base signal.
2.  **Facilitator terminal**: A presynaptic ending that synapses directly onto the surface of the sensory terminal.

> [!warning] Diagram Alert
> Schematic of a facilitator terminal synapsing onto a sensory terminal showing the serotonin to cyclic AMP to calcium signaling cascade resulting in increased neurotransmitter release

**Step-by-Step Biochemical Cascade:**
1.  **Noxious Stimulus:** An intense or painful stimulus activates the **facilitator terminal**.
2.  **Neurotransmitter Release:** The facilitator terminal releases a neurotransmitter, primarily **[[serotonin]]**, directly onto the membrane of the sensory terminal.
3.  **Second Messenger Activation:** Serotonin binds to its receptors on the sensory terminal, activating the enzyme **adenylyl cyclase**. This drastically increases the intracellular concentration of **[[cyclic AMP]]** (cAMP).
4.  **Kinase Activation & Channel Blockade:** Elevated cAMP activates **protein kinase A** (PKA). PKA phosphorylates specific **potassium channels** (K⁺ channels) in the sensory terminal membrane, causing them to close.
5.  **Prolonged Depolarization:** Normally, K⁺ efflux is required for the rapid repolarization of an **[[action potential]]**. With K⁺ channels blocked, the action potential is significantly prolonged.
6.  **Increased Calcium Influx:** The prolonged action potential keeps voltage-gated **[[Methods of Transport Across cell Membrane|calcium channels]]** (Ca²⁺ channels) open for an extended duration, allowing a massive influx of **calcium ions**.
7.  **Enhanced Transmitter Release:** The elevated intracellular Ca²⁺ triggers a massive exocytosis of **neurotransmitter vesicles** into the **[[synaptic cleft]]**, leading to a greatly amplified response in the postsynaptic neuron.

*Note: Depending on the intensity and repetition of the noxious stimulus, these short-term chemical changes can trigger genetic transcription leading to long-term structural changes, allowing the memory trace to last from a few minutes up to 3 weeks.*

**Mnemonic for Sensitization Mechanism**
To remember the chemical cascade of Sensitization, remember: **S**erotonin **C**auses **P**otassium **C**hannels to **C**lose
*   **S**erotonin release (from the facilitator terminal)
*   **C**AMP increases
*   **P**KA activates
*   **C**hannels (Potassium) get blocked
*   **C**alcium influx increases 

**Comparison: Sensitization vs. Habituation**

| Feature | Habituation | Sensitization |
| :--- | :--- | :--- |
| **Type of Memory** | Negative memory (decreased response) | Positive memory (increased response) |
| **Stimulus Type** | Repetitive, insignificant, or benign | Noxious, intense, or painful |
| **Primary Mechanism** | Progressive closure of **calcium channels** | Blockade of **potassium channels** leading to prolonged **calcium influx** |
| **Transmitter Release** | Decreased | Markedly Increased |
| **Circuitry** | Occurs within the primary **sensory terminal** pathway | Requires input from a secondary **facilitator terminal** |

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
