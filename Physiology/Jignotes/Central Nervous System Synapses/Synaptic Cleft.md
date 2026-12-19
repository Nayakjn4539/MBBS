---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1113
---

# Synaptic Cleft

### Overview and Definition

The synaptic cleft is the microscopic extracellular gap that structurally separates the presynaptic terminal of a transmitting neuron from the postsynaptic membrane of a receiving neuron or effector cell (such as a muscle fiber). Along with the presynaptic axon terminal and the postsynaptic membrane, it forms the fundamental anatomy of a chemical synapse. 

> [!warning] Diagram Alert
> Structure of a chemical synapse focusing on the synaptic cleft, showing the presynaptic terminal with synaptic vesicles, the fluid-filled cleft space, and the postsynaptic membrane with receptors

### Structural Characteristics and Dimensions

The synaptic cleft serves as a distinct physical barrier between cells, necessitating the conversion of an electrical signal (action potential) into a chemical signal for transmission. 

*   **Width in the Central Nervous System (CNS):** Typically measures **20 to 40 nanometers (nm)** wide, which is equivalent to **200 to 300 angstroms (Å)**.
*   **Width at the Neuromuscular Junction (NMJ):** The space between the motor nerve terminal and the motor end plate is slightly larger, ranging from **20 to 100 nm** wide.
*   **Contents:** The cleft is entirely filled with [[extracellular fluid]] (ECF), which provides the medium through which chemical messengers diffuse.

| Feature | Central Nervous System Synapse | Neuromuscular Junction (NMJ) |
| :--- | :--- | :--- |
| **Typical Width** | 20–40 nm (200–300 Å) | 20–100 nm |
| **Boundaries** | presynaptic membrane and postsynaptic density | Nerve terminal and subneural clefts of the muscle |
| **Primary Fluid** | extracellular fluid | extracellular fluid |

### Functional Role in Synaptic Transmission

The synaptic cleft is the critical transition zone where nerve impulses are chemically relayed. The sequence of events occurring within and across this space includes:

1.  **Release of Transmitters:** Following an influx of calcium ions into the presynaptic terminal, synaptic vesicles dock and fuse at specialized active zones. They release their [[Neurotransmitter Exocytosis|neurotransmitter]] molecules directly into the synaptic cleft via exocytosis.
2.  **Diffusion:** The released neurotransmitter molecules rapidly diffuse across the ECF-filled synaptic cleft. 
3.  **Receptor Binding:** The transmitters reach the postsynaptic membrane and bind to specific neurotransmitter receptors (either ionotropic receptors or metabotropic receptors), initiating [[excitatory postsynaptic potentials]] (EPSPs) or [[inhibitory postsynaptic potentials]] (IPSPs).
4.  **Signal Termination:** To prevent continuous, unregulated stimulation, the synaptic cleft contains mechanisms for the rapid clearance of transmitters. For example, at cholinergic synapses, the enzyme acetylcholinesterase is highly concentrated in the cleft to rapidly destroy [[acetylcholine]] (converting it into acetate and choline). 

### Mnemonic for Synaptic Cleft Function

To remember the sequence of events that happen around the cleft, use the mnemonic **CLEFT**:
*   **C**alcium enters the presynaptic terminal.
*   **L**iberation of the neurotransmitter via exocytosis.
*   **E**xtracellular fluid allows diffusion across the gap.
*   **F**ast binding to postsynaptic neurotransmitter receptors.
*   **T**ermination of the signal by enzymes (like acetylcholinesterase) or reuptake.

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
