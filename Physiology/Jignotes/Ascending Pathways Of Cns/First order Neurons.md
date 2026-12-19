---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1160
---

# First order Neurons

### Overview of First-Order Neurons
In the sensory pathways of the [[Central Nervous System]], [[Gustatory Afferent Pathways#First-Order Neurons|first-order neurons]] are the primary afferent neurons responsible for detecting sensory stimuli from the external and internal environment and transmitting this information into the spinal cord or brainstem. They form the initial fundamental link in the neural chain of all [[ascending pathways]].

### Anatomical Characteristics
*   **Neuron Morphology:** They are almost exclusively pseudounipolar neurons.
*   **Cell Body Location:** The somas (cell bodies) of these neurons are concentrated in the [[dorsal root ganglion]] for all spinal nerves. For cranial nerves, they are located in homologous cranial nerve ganglia (such as the trigeminal ganglion).
*   **Neuronal Processes:** Because they are pseudounipolar, their single axon splits into two distinct branches:
    *   **Peripheral process:** Extends outward from the cell body to end in sensory receptors within the skin, muscles, joints, or viscera.
    *   **Central process:** Travels inward and enters the spinal cord via the dorsal root.

### Trajectory in Specific Ascending Pathways
The destination and synaptic connections of the central processes of first-order neurons depend strictly on the sensory modality they carry:

#### 1. Dorsal Column-Medial Lemniscus Pathway (DCML)
*   **Sensory Modality:** Fine touch, vibration, and conscious proprioception.
*   **Pathway:** The large, heavily myelinated central processes of these first-order neurons enter the spinal cord and **do not synapse immediately**.
*   **Ascent & Termination:** Instead, they ascend *ipsilaterally* (on the same side) through the dorsal columns of the spinal cord (forming the fasciculus gracilis for the lower body and fasciculus cuneatus for the upper body). They travel all the way up to the lower medulla, where they finally synapse onto second-order neurons in the nucleus gracilis and nucleus cuneatus.

#### 2. [[Anterolateral System]] (Spinothalamic Tract)
*   **Sensory Modality:** Pain, temperature, and crude touch.
*   **Pathway & Termination:** The central processes of these first-order neurons (typically slower, thinly myelinated A-delta fibers or unmyelinated C fibers) enter the spinal cord and synapse *immediately* (or within one to two spinal segments via the posterolateral tract of Lissauer) onto second-order neurons located within the dorsal horn of the spinal cord.

#### 3. Spinocerebellar Pathways
*   **Sensory Modality:** Unconscious proprioception (from muscle spindles and Golgi tendon organs).
*   **Pathway & Termination:** Similar to the anterolateral system, these first-order neurons synapse locally on second-order neurons within specific nuclei of the spinal cord (such as the nucleus dorsalis/Clarke's column) before the second-order fibers ascend to the cerebellum.

### Summary of First-Order Neurons
| Feature | Characteristic |
| :--- | :--- |
| **Function** | First link in the sensory chain; detects stimuli and relays to the CNS |
| **Cell Type** | Pseudounipolar neurons |
| **Soma Location** | Dorsal root ganglion (DRG) |
| **DCML Synapse Location** | Lower medulla (nucleus gracilis / nucleus cuneatus) |
| **Spinothalamic Synapse Location** | Dorsal horn of the spinal cord |

> **💡 Mnemonic:** 
> **1-D** rule for Sensory Neurons: **1**st order neurons always live in the **D**orsal root ganglion.
> *To remember pathway differences:* The **DCML** goes the **Distance** (first-order neurons travel all the way to the medulla), while the **Spinothalamic** stops **Short** (first-order neurons synapse immediately in the spinal cord).

> [!warning] Diagram Alert
> Schematic showing a first-order pseudounipolar neuron with its cell body in the dorsal root ganglion, featuring its peripheral process extending to a skin receptor and its central process entering the dorsal horn of the spinal cord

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
