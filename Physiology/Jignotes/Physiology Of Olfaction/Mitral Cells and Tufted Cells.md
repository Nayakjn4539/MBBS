---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1489
---

# Mitral Cells and Tufted Cells

### Functional Anatomy of Mitral Cells and Tufted Cells

Mitral cells and tufted cells serve as the **second-order neurons** of the olfactory pathway. They are primarily located within the [[olfactory bulb]], a highly organized neural structure situated just above the cribriform plate of the ethmoid bone.

*   **Mitral Cells:** Large neurons that act as the principal projection neurons of the olfactory bulb.
*   **Tufted Cells:** Smaller neurons that share similar functions and pathways with the mitral cells.

> [!warning] Diagram Alert
> schematic diagram showing the synaptic organization in the olfactory bulb including olfactory sensory neurons converging on mitral cells and tufted cells within an olfactory glomerulus

### Synaptic Organization and the Olfactory Glomeruli

The integration of smell begins when the axons of bipolar olfactory sensory neurons (the first-order neurons from the [[olfactory epithelium]]) enter the olfactory bulb. 

*   **Synaptic Convergence:** These incoming axons synapse on the primary dendrites of both mitral cells and tufted cells.
*   **Formation of Glomeruli:** These highly organized synaptic clusters are called olfactory glomeruli. 
*   **Spatial Mapping:** Each olfactory sensory neuron expresses only a single functional olfactory gene and projects to only one or two olfactory glomeruli. This precise convergence provides a distinct, two-dimensional spatial map in the olfactory bulb that is completely unique to the specific odorant detected. 

### Local Circuitry and Inhibitory Interneurons

The olfactory bulb does not simply relay signals; it extensively processes them. This is achieved through complex interactions with two distinct types of inhibitory interneurons:
1.  **Periglomerular cells**
2.  **Granule cells**

*   **Reciprocal Synapses:** The granule cells and periglomerular cells form reciprocal synapses with the mitral cells and tufted cells. 
*   **Contrast Enhancement:** This lateral inhibitory network allows for stimulus adaptation and extreme **contrast enhancement**. This is the mechanism by which the central nervous system sharpens the signal, distinguishing one specific odor cleanly from background noise or similar odors.

### Centrifugal Control of Olfaction

The central nervous system maintains direct control over how mitral cells and tufted cells fire via centrifugal pathways:
*   Nerve fibers originating from higher olfactory centers in the brain travel backwards (centrifugally) via the [[olfactory tract]] to reach the olfactory bulb.
*   These centrifugal fibers terminate on the small granule cells situated among the mitral cells and tufted cells.
*   Upon activation, the granule cells send inhibitory feedback signals to the mitral cells and tufted cells, further refining and sharpening the individual's specific ability to discriminate between complex odors.

### Projections to the Olfactory Cortex

Once the sensory information is processed and sharpened within the olfactory glomeruli:
*   The axons of the mitral cells and tufted cells exit the olfactory bulb to form the olfactory tract.
*   These axons project directly to multiple areas of the olfactory cortex (e.g., the prepiriform cortex, amygdala, and entorhinal cortex). 
*   *Note on uniqueness:* Olfaction is the only sensory system whose pathways do not require an obligatory synaptic relay in the [[thalamus]] before reaching the cerebral cortex. 

### Summary Table: Neurons of the Olfactory Bulb

| Cell Type | Classification | Primary Function / Characteristic |
| :--- | :--- | :--- |
| **Mitral Cells** | Second-order neuron | Large projection neurons; receive inputs in glomeruli and send axons via the olfactory tract to the cortex. |
| **Tufted Cells** | Second-order neuron | Smaller projection neurons; function similarly to mitral cells in relaying sensory signals. |
| **Periglomerular Cells** | Interneuron | Located near glomeruli; provide lateral inhibition to sharpen the sensory signal. |
| **Granule Cells** | Interneuron | Make reciprocal synapses with mitral/tufted cells; mediate centrifugal inhibitory feedback from the brain. |

**Mnemonic for the Cells of the Olfactory Bulb:**
To easily remember the four main cells of the olfactory bulb, use the phrase: 
**M**y **T**ongue **P**refers **G**ood (Smells)
*   **M** = Mitral cells
*   **T** = Tufted cells
*   **P** = Periglomerular cells
*   **G** = Granule cells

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
