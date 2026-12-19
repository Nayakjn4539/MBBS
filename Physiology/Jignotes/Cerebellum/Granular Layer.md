---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1287
---

# Granular Layer

### Anatomical Overview of the Granular Layer
The granular layer is the deepest and innermost layer of the three-layered cerebellar cortex, lying directly beneath the [[molecular layer]] and the [[Purkinje cell layer]]. It is composed of a densely packed network of cells and possesses the highest cellular density of any structure in the [[central nervous system]]. It acts as the primary sensory input receiving station for the cerebellum.

> [!warning] Diagram Alert
> Cross-sectional diagram of the cerebellar cortex showing the outer molecular layer, middle Purkinje cell layer, and inner granular layer, highlighting the mossy fiber inputs terminating on granule cells and the ascending parallel fibers

### Cellular Components
The granular layer is populated by specific types of neurons and interneurons that tightly regulate the flow of motor and sensory information:

*   **Granule Cells**: 
    *   These are the most numerous neurons in the brain, numbering approximately 500 to 1000 for every single Purkinje cell.
    *   **Function & Pathway**: They receive excitatory input from [[mossy fibers]]. Their axons ascend into the superficial molecular layer where they bifurcate into a "T" shape to form [[parallel fibers]]. These parallel fibers run parallel to the cerebellar folia and make excitatory synapses with the dendritic trees of Purkinje cells, basket cells, stellate cells, and Golgi cells. 
    *   **Neurotransmitter**: They are unique as they are the *only* excitatory neurons within the cerebellar cortex, utilizing glutamate as their neurotransmitter.
    *   **Receptor Specificity**: The granule cell is the only known neuron in the central nervous system that possesses a GABAA receptor containing the α6 subunit.
*   **Golgi Cells**: 
    *   These are large inhibitory interneurons found interspersed among the granule cells within the granular layer.
    *   **Function & Pathway**: Their dendrites extend outward into the molecular layer to receive excitatory inputs from the parallel fibers. Their cell bodies also receive excitatory collateral inputs directly from incoming mossy fibers. Their axons project to the granule cells to exert an inhibitory effect.
    *   **Neurotransmitter**: They release [[Gamma-Aminobutyric Acid|GABA]] to inhibit the granule cells.
*   **Unipolar Brush Cells**: 
    *   A specialized class of interneurons found in the granular layer.
    *   They are anatomically restricted primarily to the regions of the cerebellum that process vestibular input (the [[vestibulocerebellum]]).
*   **Lugaro Cells**:
    *   Found slightly deeper at the extreme upper border of the granular layer, sitting immediately below the Purkinje cell layer.

### Afferent Inputs and Synaptic Organization
The granular layer is the primary target for the major afferent pathways entering the cerebellum:

*   **Mossy Fibers**: These are the main source of input to the cerebellum, carrying proprioceptive inputs from the entire body and motor plans from the cerebral cortex (via pontine nuclei). They terminate extensively within the granular layer, projecting mainly to the granule cells. 
*   **Cerebellar Glomeruli**: The functional synaptic contacts between mossy fibers and the cells of the granular layer occur in complex, specialized synaptic clusters called cerebellar glomeruli. A single glomerulus consists of:
    1.  The central excitatory terminal of a mossy fiber.
    2.  The receiving dendrites of multiple granule cells.
    3.  The inhibitory axonal endings of Golgi cells.

### Functional Circuitry and Signal Processing
The granular layer serves to process and massively diverge incoming signals before they reach the primary output cells (the Purkinje cells).

*   **Massive Divergence and Convergence**: Mossy fibers exert a relatively weak excitatory effect on a vast number of Purkinje cells by first routing the signal through the granule cells. A single parallel fiber (the axon of the granule cell) can pass through and synapse with over 100 Purkinje cell dendritic trees. Conversely, a single Purkinje cell receives convergent synaptic input from 80,000 to 200,000 parallel fibers.
*   **Inhibitory Modulatory Loops**: The Golgi cells form critical regulatory loops with the granule cells.
    *   *Feedforward Inhibition*: When Golgi cells are excited by incoming mossy fibers, they immediately inhibit the granule cells, modulating the initial incoming signal.
    *   *[[Feedback Inhibition]]*: When Golgi cells are excited by the parallel fibers (axons of the granule cells), they loop back to inhibit those exact same granule cells. This tightly regulates and dampens the activity flowing through the mossy fiber-parallel fiber pathway.

### Summary of Granular Layer Cells

| Cell Type | Function | Neurotransmitter | Primary Input Received From | Primary Output Target |
| :--- | :--- | :--- | :--- | :--- |
| **Granule Cells** | Excitation / Signal Divergence | Glutamate | Mossy Fibers, Golgi Cells (inhibitory) | Purkinje Cells, Basket Cells, Stellate Cells, Golgi Cells (via Parallel Fibers) |
| **Golgi Cells** | Inhibition / Signal Modulation | GABA | Mossy Fibers, Parallel Fibers | Granule Cells |
| **Unipolar Brush Cells** | Specialized Sensory Processing | Excitatory (Glutamate) | Vestibular input (primarily) | Local Granule Cells and other Brush Cells |

> **Mnemonics:** 
> *   **M**any **P**eople **G**o: Layers of the cerebellar cortex from superficial to deep are **M**olecular, **P**urkinje, and **G**ranular.
> *   **G**reat **G**lutamate: **G**ranule cells are the only cells in the cerebellar cortex that secrete the excitatory neurotransmitter **G**lutamate (all other intrinsic cortical cells—Purkinje, Golgi, basket, stellate—secrete inhibitory GABA).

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
