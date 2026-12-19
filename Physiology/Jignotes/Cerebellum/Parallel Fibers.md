---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1294
---

# Parallel Fibers

### Parallel Fibers of the Cerebellar Cortex

**Parallel fibers** are the bifurcated, unmyelinated axons of **granule cells** located within the **cerebellar cortex**. They are a critical component of the intrinsic circuitry of the **cerebellum**, playing a major role in relaying and processing motor and sensory information to fine-tune movement and coordination.

#### Origin and Anatomical Course
*   **Origin:** They arise from the **granule cells** residing in the deepest layer of the cerebellar cortex, the **[[granular layer]]**. 
*   **Ascension & Bifurcation:** The incredibly fine axons (<1 micrometer in diameter) project upward from the granular layer into the most superficial layer, the **[[molecular layer]]**.
*   **"T" Formation:** Upon reaching the molecular layer, each axon bifurcates forming a "T" shape. 
*   **Course:** The two branches of the "T" extend straight for 1 to 2 millimeters (up to 6 mm in total length) in opposite directions, running parallel to the long axis of the cerebellar **folia**. 

#### Geometric Relationship with Purkinje Cells
The functional architecture of the cerebellar cortex is highly dependent on the precise geometric arrangement between parallel fibers and **Purkinje cells**:
*   **Orthogonal Intersection:** The expansive dendritic trees of Purkinje cells are markedly flattened and oriented strictly at right angles (orthogonal) to the trajectory of the parallel fibers.
*   **Grid Formation:** This crossing creates a highly regular grid-like structure, similar to wires running along telephone poles.

> [!warning] Diagram Alert
> 3D block diagram of the cerebellar cortex showing the granular layer, molecular layer, Purkinje cell layer, and the perpendicular intersection of parallel fibers passing through the flattened dendritic trees of Purkinje cells

#### Synaptic Connections
The parallel fibers form the primary excitatory relay within the cerebellar cortex and utilize **glutamate** as their neurotransmitter. 

**1. Convergence and Divergence on Purkinje Cells:**
*   **Divergence:** A single parallel fiber passes through the narrow dimension of more than 100 Purkinje cell dendritic trees, making 1 or 2 synapses with each.
*   **Convergence:** There are roughly 500 to 1000 granule cells for every single Purkinje cell. As a result, a single Purkinje cell receives a massive convergence of excitatory input, synapsing with **80,000 to 200,000 parallel fibers**.

**2. Innervation of Interneurons:**
Parallel fibers do not just excite Purkinje cells; they also form excitatory synapses with the dendritic trees of several inhibitory interneurons:
*   **Basket cells** and **Stellate cells** (located in the molecular layer).
*   **Golgi cells** (whose dendrites extend into the molecular layer).

#### Functional Significance and Circuitry
*   **Relay of Mossy Fiber Input:** **[[Mossy fibers]]** entering the cerebellum synapse on granule cells. The granule cells then send this signal along the parallel fibers. Thus, parallel fibers are the second leg of the major **mossy fiber-granule cell-Purkinje cell pathway**.
*   **"Beam of Excitation":** When a bundle of parallel fibers is activated, it creates a linear "beam" of excitation that simultaneously excites a specific row of Purkinje cells and molecular layer interneurons.
*   **[[Feed-forward inhibition]] / Lateral Inhibition:** 
    *   While the parallel fibers directly excite the Purkinje cells, they simultaneously excite adjacent **basket cells** and **stellate cells**. 
    *   These interneurons project their axons perpendicular to the parallel fibers and release **[[Gamma-Aminobutyric Acid|GABA]]** to strongly inhibit adjacent Purkinje cells.
    *   **Result:** A sharp "beam of excitation" flanked on both sides by zones of inhibition. This focuses and sharpens the spatial pattern of cerebellar output.
*   **Feedback Inhibition:** Parallel fibers excite **Golgi cells**, which then send inhibitory signals back down to the **granule cells** (inhibiting transmission from the mossy fibers). This acts as a negative feedback loop to limit the duration of granule cell excitation.

> **Mnemonic:**
> To remember the geometry of the granule cell axons, think **T** for **T**ransverse and **T**-shape: Granule cell axons rise to the **T**op (molecular layer), split into a **T**, and **T**raverse the folia as parallel fibers.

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
