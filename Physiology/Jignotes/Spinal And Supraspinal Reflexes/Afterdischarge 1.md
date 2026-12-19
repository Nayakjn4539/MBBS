---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1241
---

# Afterdischarge 1

### Concept of [[Afterdischarge]]
Afterdischarge is a fundamental property of specific spinal reflexes, defined as the continuation of a reflex motor response even after the eliciting stimulus has been completely withdrawn. It is a hallmark feature of polysynaptic reflexes, most notably the [[withdrawal reflex]]. 

### Mechanism of Afterdischarge
The phenomenon of afterdischarge relies entirely on the complex architecture of the spinal cord, specifically the arrangement of interneurons located between the incoming afferent neurons and the outgoing efferent neurons. 

The two primary anatomical and physiological mechanisms responsible for this prolonged activity are:
1. **Reverberating circuits (Oscillatory Circuits):** The afferent signal activates a chain of interneurons that feed back onto themselves or earlier neurons in the pathway. This creates a continuous loop of re-excitation (positive feedback), causing the motor neurons to discharge repeatedly for a prolonged period. 
2. **Parallel interneuronal pathways:** The incoming sensory signal splits into multiple parallel paths before converging on the final alpha motor neuron. Because each parallel path has a different number of synapses—and each synapse introduces a synaptic delay (about 0.5 ms)—the excitatory impulses arrive at the motor neuron at different times. This staggered arrival of [[excitatory postsynaptic potentials]] sustains the discharge.

> [!warning] Diagram Alert
> mechanism of afterdischarge showing reverberating circuits and parallel interneuronal pathways between afferent and efferent neurons

### Physiological Significance 
The primary role of afterdischarge is protection. It is classically observed in the withdrawal reflex (or flexor reflex) triggered by a noxious stimulus (e.g., stepping on a pin or touching a hot stove). 

* **Sustained Protection:** Because the reflex activity continues after the stimulus is removed, the stimulated body part (e.g., the flexed leg) is held away from the harmful object for an extended duration (often 0.1 to 3 seconds). 
* **Prevention of Re-injury:** This built-in delay prevents the immediate return of the limb to its original position, safeguarding the tissue from repeated or sustained damage while higher cortical centers consciously process the pain and formulate a plan to move the body safely away.

### Comparison: Reflexes With and Without Afterdischarge
Not all spinal reflexes exhibit afterdischarge. It depends heavily on the synaptic complexity of the [[reflex arc]].

| Feature | [[Stretch Reflex]] (e.g., Knee Jerk) | Withdrawal Reflex (e.g., Flexor Reflex) |
| :--- | :--- | :--- |
| **Synapses involved** | Monosynaptic | Polysynaptic |
| **Duration of response** | Reflex stops immediately when the stimulus is withdrawn | Reflex activity continues even after withdrawal of the stimulus |
| **Presence of afterdischarge**| Absent | Present |
| **Function** | Regulates muscle length and [[muscle tone]] | Protects the body from a noxious stimulus |

### Mnemonic
To easily remember the characteristics of **Afterdischarge**, think **P-R-O-L-O-N-G**:
* **P** - **Polysynaptic reflexes** (exclusive to multi-synapse pathways)
* **R** - **Reverberating circuits** (the core anatomical mechanism)
* **O** - **O**utlasts the stimulus
* **L** - **L**ocal protective response
* **O** - **O**verlapping interneuronal pathways cause delays
* **N** - **Noxious stimulus** triggers it
* **G** - **G**uards against further injury (sustained withdrawal)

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
