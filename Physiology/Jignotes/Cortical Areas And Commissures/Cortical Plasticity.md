---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1391
---

# Cortical Plasticity

**Definition**
Cortical plasticity (also known as neural plasticity) is the remarkable ability of the cerebral cortex and its neural pathways to undergo structural and functional adaptations in response to sensory experience, environmental changes, learning, or nervous system injury. 

#### Mechanisms of Synaptic Plasticity
Changes in the efficacy of synaptic transmission form the cellular basis of learning, memory, and cortical remapping. 

*   **[[Long-term potentiation]] (LTP):** A persistent strengthening of synapses based on recent patterns of activity.
    *   Primarily involves excitatory amino acids acting on NMDA receptors.
    *   Activation of these receptors requires depolarization and leads to a massive calcium influx into the postsynaptic neuron.
    *   This activates second messenger pathways, including [[G Proteins|G proteins]], Ca2+/calmodulin-dependent kinase II, protein kinase G, and protein kinase C.
    *   Kinases trigger protein phosphorylation and alter the responsiveness of neurotransmitter receptors.
    *   A retrograde messenger (potentially [[nitric oxide]] or [[carbon monoxide]]) is released from the postsynaptic neuron to act on presynaptic endings, enhancing transmitter release.
    *   Activation of immediate-early genes promotes lasting changes in gene expression.
*   **[[Long-term depression]] (LTD):** A persistent weakening of synaptic strength.
*   **Axonal sprouting:** Following injury, new axonal sprouts can form in the damaged [[central nervous system]], although they may not always completely restore normal function.

#### Clinical Examples and Manifestations of Cortical Remapping
The somatosensory cortex (specifically the SI cortex) is highly dynamic and can reorganize its topographical map based on use or deprivation.

| Phenomenon | Mechanism / Manifestation |
| :--- | :--- |
| **Phantom limb sensation** | After a limb amputation, patients often perceive sensations from the missing limb when other body parts are stimulated. This occurs due to the spread of neural connections from surrounding cortical territories into the deafferented cortical region that formerly served the amputated limb. |
| **Digit Amputation** | Following surgical removal of specific digits, the cortical area that previously represented the amputated digits is remapped and overtaken by expanded representations of the adjacent digits. |
| **Syndactyly** | Individuals born with webbed or fused digits exhibit a single or highly overlapping cortical representation for the involved fingers. After corrective separation surgery, the cortex undergoes plasticity to create distinct, independent representations for each newly separated digit. |
| **Training-induced Remapping** | Repeated, intense daily use of specific body parts (e.g., fingertips in tactile sensory discrimination tasks) results in an enlarged cortical territory and an increased number of receptive fields mapped for those specific parts. |

> [!warning] Diagram Alert
> Schematic showing the somatosensory homunculus before and after digit amputation, demonstrating cortical remapping and the expansion of adjacent digit territories into the deafferented zone

#### Significance in Medicine
*   **Recovery of Function:** Plasticity is the fundamental mechanism allowing partial or full recovery of motor and sensory functions following a [[Stroke and Rheumatic Heart Disease|stroke]] or [[traumatic brain injury]].
*   **Therapeutic Targets:** Understanding adult CNS plasticity is vital for developing rehabilitation therapies, guiding treatments for neurodegenerative diseases, and exploring the future potential of human embryonic stem cells in restoring lost CNS functions.

***Mnemonic for Mechanisms of LTP:***
**N**ew **M**emories **D**emand **A**ction & **C**alcium!
*   **N**MDA receptor activation
*   **M**essenger (Retrograde, e.g., Nitric Oxide)
*   **D**epolarization 
*   **A**ltered gene expression
*   **C**alcium influx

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
