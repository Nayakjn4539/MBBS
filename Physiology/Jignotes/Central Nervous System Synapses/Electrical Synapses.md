---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1112
---

# Electrical Synapses

### Structure and Components of Electrical Synapses

An electrical synapse is a specialized, low-resistance connection between two cells that allows for the direct flow of electrical current and the exchange of small intracellular molecules. The morphological and structural correlate of an electrical synapse is the gap junction. 

*   **Synaptic Cleft:** The intercellular space at an electrical synapse is significantly narrowed, measuring only about **3 to 4 nm** (compared to 20-40 nm in a chemical synapse).
*   **Channel Architecture:** The connection is formed by an array of direct, physical channels bridging the two cells. 
    *   **Connexin subunits:** Six integral membrane proteins called connexins assemble in a ring.
    *   **Connexon (Hemichannel):** The ring of six connexins forms a single connexon hemichannel on the plasma membrane of one cell.
    *   **Complete Channel:** Two matching connexons (one from the presynaptic cell and one from the postsynaptic cell) align and fuse end-to-end to create a continuous, highly permeable aqueous pore between the two cytoplasms.

> [!warning] Diagram Alert
> structural diagram of a gap junction showing two cell membranes separated by a 3.5 nm cleft with a complete channel formed by the alignment of two connexon hemichannels each made of six connexin subunits

### Key Physiological Properties 

Unlike their chemical counterparts, electrical synapses possess distinct functional characteristics that govern how electrical signals travel through the [[central nervous system]] (CNS):

*   **Absence of Synaptic Delay:** Because the current flows directly through the continuous aqueous pore, transmission is nearly instantaneous. There is essentially zero synaptic delay, allowing for extremely rapid communication.
*   **Bidirectional Transmission:** While chemical synapses are strictly unidirectional, electrical synapses typically allow electrical current to flow with equal ease in *both directions*, depending on the electrochemical gradients.
*   **Low-Pass Filter Effect:** Electrical synapses act as low-pass filters. They are much more effective at transmitting slow electrical events (like subthreshold graded potentials or slow oscillations) than fast, high-frequency signals like [[Action Potential|action potentials]].

*Mnemonic:* 
To remember the core features of electrical synapses, think of **FAST BI-SYNC**:
*   **FAST**: No synaptic delay.
*   **BI**: Bidirectional current flow.
*   **SYNC**: Synchronizes electrical activity across cell networks.

### Functions in the Central Nervous System

Although [[chemical synapses]] are the predominant mode of neuronal communication in the mammalian CNS, electrical synapses are widespread and play critical functional roles. They are found between neurons and also heavily couple glial cells (like astrocytes). 

Major CNS locations and their functional significance include:
1.  **Inferior Olive and [[Cerebellum]]:** Gap junctions electrically couple neurons in the inferior olive. This allows for the **synchronization of network activity**, ensuring that climbing fiber outputs to the cerebellum are highly coordinated. 
2.  **Coincidence Detection:** Electrical synapses can detect the coincidence of simultaneous subthreshold depolarizations within a group of interconnected neurons. This heightens the sensitivity of the neuronal pool and triggers synchronous firing.
3.  **Widespread Distribution:** They are also present in the spinal cord, neocortex, [[thalamus]], [[hippocampus]], [[olfactory bulb]], [[retina]], and striatum. 
4.  **Mixed Synapses:** In many regions, electrical and chemical synapses coexist (conjoint synapses), allowing the rapid, synchronizing properties of gap junctions to interact with the modulatory, unidirectional features of chemical transmission.

### Clinical Significance and Pathologies

Because [[gap junctions]] are critical for rapid communication and metabolic coupling, genetic mutations in specific connexin genes result in serious neurologic and systemic channelopathies.

| Disease/Condition | Mutated Protein | Pathophysiology |
| :--- | :--- | :--- |
| **[[Charcot-Marie-Tooth disease]]** (X-linked variety) | Connexin-32 | Affects myelinating glial cells (Schwann cells) leading to progressive peripheral sensory and motor neuropathy. |
| **Idiopathic atrial fibrillation** | Connexin-40 | Though technically part of the cardiovascular system, this highlights that loss of gap junction integrity causes a failure of synchronous electrical activation, leading to severe arrhythmias in the heart. |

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
