---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 147
---

# Cerebellar Cortex Histology

### General Architecture of the Cerebellar Cortex
The [[Cerebellum]] is highly folded to accommodate millions of neurons in a small area, forming folds known as Cerebellar folia. The gray matter forms the outer Cerebellar cortex, while the white matter lies internally, containing the [[Deep cerebellar nuclei]]. 

Unlike the cerebral cortex, the Cerebellar cortex is **homotypical**, meaning its histological structure is uniform throughout all its regions. 

> [!warning] Diagram Alert
> Histological section of cerebellar folia showing the three layers of the cerebellar cortex (molecular, Purkinje, and granular layers) overlying the central core of white matter

### Layers of the Cerebellar Cortex
From superficial (near the Pia mater) to deep (near the white matter), the Cerebellar cortex consists of three distinct layers:

#### 1. [[Molecular Layer]] (Superficial Layer)
*   **Staining Characteristics:** Lightly stained on routine H&E (hematoxylin and eosin) preparations due to a sparse cell population.
*   **Composition:** Primarily composed of nerve fibers and a few scattered neurons.
*   **Cells:** 
    *   **Stellate cells**: Located in the superficial part of the layer.
    *   **Basket cells**: Located in the deeper part of the layer, just above the Purkinje cells. Their axons form basket-like networks around the cell bodies of Purkinje cells. 
    *   *Function:* Both are **inhibitory interneurons** that synapse on Purkinje cells.
*   **Fibers:** 
    *   Extensive dendritic arborizations of Purkinje cells.
    *   **[[Parallel fibers]]**: Unmyelinated axons of the Granule cells that ascend from the deepest layer and run parallel to the long axis of the folium, synapsing with Purkinje cell dendrites.
    *   Terminals of **[[Climbing fibers]]**.

#### 2. [[Purkinje Cell Layer]] (Middle Layer)
*   **Structure:** Consists of a single row of large, flask-shaped (pyriform) neurons called **Purkinje cells**.
*   **Dendrites:** Arise from the apex of the cell body, enter the Molecular Layer, and branch profusely in a plane perpendicular to the longitudinal axis of the Cerebellar folia.
*   **Axons:** Emerge from the base of the cell, pass through the [[Granular Layer]], and enter the white matter. 
*   *Function:* These axons are the **sole efferent output** of the Cerebellar cortex and exert an **inhibitory influence** (via GABA) on the Deep cerebellar nuclei.

#### 3. Granular Layer (Deep Layer)
*   **Staining Characteristics:** Intensely basophilic (darkly stained on H&E) due to the densely packed nuclei of small neurons.
*   **Cells:**
    *   **Granule cells**: The most numerous and smallest neurons in the body. Their axons ascend into the molecular layer to become the excitatory Parallel fibers. *Function:* **Excitatory**.
    *   **Golgi cells**: Larger, stellate-shaped neurons scattered among the granule cells. Their dendrites extend into the molecular layer, while their axons synapse with granule cells. *Function:* **Inhibitory**.
*   **Cerebellar glomeruli**: 
    *   These are light-staining, complex synaptic islands within the granular layer.
    *   A single glomerulus consists of the dilated terminal of a **Mossy fiber** (forming a rosette) centrally, surrounded by synapsing dendrites of Granule cells and axons of Golgi cells.

### Afferent Fibers to the Cerebellar Cortex
The Cerebellar cortex receives input via two main types of afferent fibers, both of which are excitatory:

1.  **Climbing fibers**: 
    *   Origin: Arise exclusively from the contralateral Inferior olivary nucleus (forming the Olivocerebellar tract).
    *   Termination: Bypass the granular layer to terminate directly on the dendrites of Purkinje cells in the Molecular Layer. (One climbing fiber synapses on one Purkinje cell, but makes numerous contacts).
2.  **[[Mossy fibers]]**: 
    *   Origin: Formed by all other cerebellar afferent tracts (e.g., Spinocerebellar tract, Pontocerebellar tract, Vestibulocerebellar tract).
    *   Termination: End within the Granular Layer as the central core of the **Cerebellar glomeruli**, synapsing with multiple granule cells.

### Efferent Fibers from the Cerebellar Cortex
*   The output from the Cerebellar cortex is exclusively carried by the axons of **Purkinje cells**.
*   These axons travel through the white matter and synapse primarily on the **Deep cerebellar nuclei**.

> **Mnemonic for Deep Cerebellar Nuclei** (Lateral to Medial):
> **D**on't **E**at **G**reasy **F**ood 
> **D**entate, **E**mboliform, **G**lobose, **F**astigial

### Summary of Cells of the Cerebellar Cortex

| Cell Type | Cortical Layer | Axon Projection / Target | Neurotransmitter Action |
| :--- | :--- | :--- | :--- |
| **Purkinje cells** | Purkinje Cell Layer | Deep cerebellar nuclei | Inhibitory (GABA) |
| **Granule cells** | Granular Layer | Molecular Layer (as Parallel fibers) | Excitatory (Glutamate) |
| **Golgi cells** | Granular Layer | Dendrites of Granule cells | Inhibitory (GABA) |
| **Stellate cells** | Molecular Layer (Superficial) | Dendrites of Purkinje cells | Inhibitory (GABA/Taurine) |
| **Basket cells** | Molecular Layer (Deep) | Cell bodies of Purkinje cells | Inhibitory (GABA) |

### Applied Clinical Anatomy
Lesions to the Cerebellum or its pathways disrupt the fine coordination of movement (synergy) and muscle tone, resulting in a constellation of signs, typically on the **ipsilateral** side of the body:
*   **Ataxia**: Unsteady, staggering gait.
*   **Hypotonia**: Decreased muscle tone.
*   **[[Dysdiadochokinesia]]**: Inability to perform rapid, alternating movements (e.g., pronation and supination).
*   **[[Intention tremor]]**: Tremor that worsens as a limb approaches a target.
*   **[[Nystagmus]]**: Involuntary, oscillatory movements of the eyes.
*   **Scanning speech**: Slow, jerky, and explosive speech.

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
