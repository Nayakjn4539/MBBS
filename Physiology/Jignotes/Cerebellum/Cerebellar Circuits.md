---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1281
---

# Cerebellar Circuits

The cerebellar cortex is a highly organized, stereotyped structure that functions essentially as a massive processing network for motor coordination, motor learning, and balance. Its internal circuitry acts to modulate the excitatory output of the [[deep cerebellar nuclei]] through a precise balance of excitation and inhibition. 

#### Layers of the Cerebellar Cortex
The cerebellar cortex is anatomically divided into three distinct layers, from superficial to deep:
1. **[[Molecular layer]]**: The outermost layer. It is relatively cell-sparse but contains the expansive, flattened dendritic trees of the Purkinje cells, along with basket cells, stellate cells, and the [[parallel fibers]] (axons of granule cells).
2. **[[Purkinje cell layer]]**: A thin middle layer that is only one cell thick. It contains the large somas of the Purkinje cells.
3. **[[Granular layer]]**: The deepest layer, densely packed with tiny granule cells and a smaller population of Golgi cells.

#### Neurons of the Cerebellar Cortex
There are five primary types of neurons within the cerebellar cortex. The granule cells are the *only* excitatory neurons; the other four are inhibitory.

| Cell Type | Cortical Layer | Neurotransmitter | Action | Primary Target |
| :--- | :--- | :--- | :--- | :--- |
| **Purkinje cells** | Purkinje cell layer | [[Gamma-Aminobutyric Acid\|GABA]] | Inhibitory | Deep cerebellar nuclei |
| **Granule cells** | Granular layer | [[Glutamic acid\|Glutamate]] | Excitatory | Purkinje cells, Basket cells, Stellate cells, Golgi cells |
| **Basket cells** | Molecular layer | GABA | Inhibitory | Purkinje cells (soma/axon hillock) |
| **Stellate cells** | Molecular layer | GABA | Inhibitory | Purkinje cells (dendrites) |
| **Golgi cells** | Granular layer | GABA | Inhibitory | Granule cells |

#### Afferent Inputs to the Cerebellum
The cerebellum receives two highly distinct types of excitatory inputs from the [[central nervous system]]:

1. **[[Climbing fibers]]**
   * **Origin:** Exclusively from the inferior olivary nucleus in the medulla.
   * **Pathway:** Send excitatory collaterals to the deep cerebellar nuclei, then project directly to the cerebellar cortex.
   * **Synapse:** Each climbing fiber wraps tightly around the dendrites of a single Purkinje cell. (Ratio is 1 climbing fiber to 1 Purkinje cell).
   * **Action:** Elicits a massive, prolonged action potential in the Purkinje cell known as a **complex spike**. This is heavily involved in *motor learning*.

2. **[[Mossy fibers]]**
   * **Origin:** All other afferent pathways (e.g., [[spinocerebellar tracts]], corticopontocerebellar tract, vestibular nuclei).
   * **Pathway:** Send excitatory collaterals to the deep cerebellar nuclei, then project to the granular layer of the cerebellar cortex.
   * **Synapse:** Synapse onto the dendrites of granule cells within complex structures called glomeruli.
   * **Action:** The granule cells then stimulate the Purkinje cells via parallel fibers, producing short, crisp action potentials known as **[[simple spikes]]**.

> [!warning] Diagram Alert
> basic cerebellar neuronal circuit showing mossy fibers, climbing fibers, granule cells, Purkinje cells, and deep cerebellar nuclei

#### The Basic Cerebellar Circuit (Signal Flow)
The internal circuitry of the cerebellum operates on a precise "start-stop" signaling mechanism:
* **The "Start" Signal (Excitation):** Mossy fibers and climbing fibers send excitatory collaterals directly to the deep cerebellar nuclei, initiating an excitatory output to the brainstem and [[thalamus]].
* **Cortical Processing:** 
  * Mossy fibers excite granule cells. 
  * Granule cell axons ascend to the molecular layer, split into T-shaped **parallel fibers**, and run perpendicular to the Purkinje cell dendritic trees. A single parallel fiber can synapse with thousands of Purkinje cells.
* **The "Stop" Signal (Inhibition):** The Purkinje cells—the *only* output of the cerebellar cortex—project down to the deep cerebellar nuclei and release GABA, inhibiting them.

*Note: Despite the strong inhibitory input from the Purkinje cells, the final output from the deep cerebellar nuclei to the rest of the central nervous system is **always excitatory**.*

#### Internal Regulatory Loops
To prevent over-excitation and maintain precise timing, the cerebellar cortex uses specialized local interneurons:
* **Feedforward Inhibition:** Parallel fibers excite basket cells and stellate cells, which immediately inhibit adjacent Purkinje cells. This limits the duration of the excitatory signal and provides lateral inhibition to sharpen the motor signal.
* **Feedback Inhibition:** Parallel fibers and mossy fibers excite Golgi cells, which in turn inhibit the granule cells, cutting off the original excitatory transmission at its source.

#### Deep Cerebellar Nuclei
The deep cerebellar nuclei serve as the sole relay station for output leaving the cerebellum. 

**Mnemonic:** *To remember the deep cerebellar nuclei from lateral to medial:*
**D**on't **E**at **G**reasy **F**ood!
* **D**entate nucleus (Lateral, receives input from [[cerebrocerebellum]])
* **E**mboliform nucleus
* **G**lobose nucleus 
  *(Note: Emboliform + Globose = [[Interposed nucleus]], receives input from [[spinocerebellum]])*
* **F**astigial nucleus (Medial, receives input from [[vestibulocerebellum]])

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
