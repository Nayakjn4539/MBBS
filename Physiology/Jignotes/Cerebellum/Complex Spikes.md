---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1296
---

# Complex Spikes

### Complex Spikes in the Cerebellum

Purkinje cells of the cerebellar cortex are the sole output neurons of the cerebellar cortex and exhibit two distinct types of [[Action Potential|action potentials]]: [[simple spikes]] and **complex spikes**. 

A **complex spike** is a specialized, multi-peaked action potential characterized by a high-frequency burst of several electrical discharges. It plays a critical role in motor coordination and motor learning.

#### Origin and Neural Pathway
*   **Source of Input:** Complex spikes are generated exclusively in response to excitatory input from **[[climbing fibers]]**.
*   **Origin of Fibers:** All climbing fibers originate from the **inferior olivary nucleus** located in the medulla.
*   **Innervation Ratio:** Each Purkinje cell receives a massive, powerful synaptic input from *just one* single climbing fiber. This starkly contrasts with the tens of thousands of [[parallel fibers]] that synapse onto a single Purkinje cell.

#### Characteristics and Synchronization
*   **Electrophysiological Appearance:** Unlike standard action potentials, a complex spike presents as an initial large spike followed by a high-frequency burst of several smaller action potentials (a multi-peaked configuration).
*   **Firing Frequency:** Complex spike activity is relatively rare (fires at a very low frequency) when compared to the continuous, rapid firing of simple spikes.
*   **Population Synchronization:** Despite their rarity, complex spikes are precisely synchronized across large populations of Purkinje cells.
*   **Mechanism of Synchronization:** This widespread synchronization is the result of direct electrical coupling between inferior olivary neurons via **[[gap junctions]]**. 
*   **Impact on Output:** Because many synchronized Purkinje cells converge onto **[[deep cerebellar nuclei]]** (or cerebellar nuclear neurons), the synchronized complex spike activity profoundly modulates overall **cerebellar output**.

#### Physiological Functions
*   **Motor Learning:** Complex spikes act as an "error signal" or teaching mechanism for the cerebellum. Climbing fiber activity is observed to increase significantly when a new motor task is being learned.
*   **Long-Term Adjustments:** The massive depolarization caused by a complex spike triggers long-term adjustments in motor responses, fundamentally altering the synaptic strength of other inputs (such as the parallel fiber synapses) to the Purkinje cell.

> [!warning] Diagram Alert
> detailed cellular diagram showing a single purkinje cell receiving input from a climbing fiber wrapping around its dendritic tree versus multiple parallel fibers synapsing on the peripheral dendrites

#### Comparison: Complex Spikes vs. Simple Spikes

| Feature | Complex Spikes | Simple Spikes |
| :--- | :--- | :--- |
| **Input Source** | Climbing fibers | [[Mossy fibers]] (via parallel fibers) |
| **Origin of Fibers** | Inferior olivary nucleus | Various brainstem and spinal cord nuclei |
| **Synaptic Ratio** | One climbing fiber per Purkinje cell | ~100,000 parallel fibers per Purkinje cell |
| **Action Potential Shape** | Multi-peaked, high-frequency burst | Single, standard spike |
| **Firing Rate** | Rare / Low frequency | Continuous / High frequency |
| **Primary Function** | Motor learning and long-term motor adjustment | Routine execution and ongoing motor control |

#### Mnemonic
To remember the specific pathway that generates complex spikes:
**"Climbing an Olive tree is a Complex task for one person!"**
*   **Climbing**: Climbing fibers
*   **Olive**: Inferior olivary nucleus
*   **Complex**: Generates **complex spikes**
*   **One person**: Ratio of exactly **one** climbing fiber per Purkinje cell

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
