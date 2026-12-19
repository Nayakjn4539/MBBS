---
status: pending
tags: []
subject: Physiology
topic: Trigeminal System
up: 1187
---


# Spinal Trigeminal Nucleus (Spinal V)

The spinal nucleus of the trigeminal nerve, commonly referred to as the **Spinal V**, is a major sensory nucleus in the brainstem. As an integral part of the Trigeminal System, it is functionally analogous to the spinothalamic tract of the body, as it primarily receives and processes nociceptive inputs and temperature information from the face, oral cavity, and head.

### Anatomical Pathway and Afferent Inputs
*   **First-Order Neurons:** The primary sensory neurons of the trigeminal system are pseudobipolar neurons.
*   **Ganglion:** The cell bodies for these neurons reside in the trigeminal ganglion, which is also known as the semilunar ganglion or gasserian ganglion. 
*   **Central Axon Course:** After entering the brainstem (midpontine level), the proximal axons divide. Fibers carrying pain and temperature (along with some touch information) turn downward to form the descending tract of the trigeminal nerve. They travel through the medulla down to the upper cervical spinal cord, gradually peeling off to synapse on second-order neurons within the spinal nucleus of the trigeminal nerve.
*   **Fiber Types:** The nucleus predominantly receives inputs from small-diameter fibers that carry pain sensation and temperature sensation. Additional contributions come from the [[facial nerve]] (VII), [[glossopharyngeal nerve]] (IX), and vagus nerve (X).

> [!warning] Diagram Alert
> anatomical pathways of the trigeminal system including the spinal trigeminal nucleus, its subdivisions, and thalamic projections

### Subdivisions of the Spinal Trigeminal Nucleus
The Spinal V nucleus is longitudinally divided into three distinct rostro-caudal sub-divisions, each receiving specific regional inputs:

| Sub-division | Anatomical Position | Source of Afferent Inputs |
| :--- | :--- | :--- |
| **Oral sub-division** | Upper most (Rostral) | Receives nociceptive inputs mainly from the [[oral cavity]]. |
| **Interpolar sub-division** | Middle | Receives inputs from the teeth, gums, and the mucous membrane of the mouth. |
| **Caudal sub-division** | Lower most (Caudal) | Receives numerous nociceptive afferent fibers from the face. |

*Mnemonic to remember the rostro-caudal order of the Spinal V subdivisions:* **O**ur **I**gloo **C**ollapsed (**O**ral, **I**nterpolar, **C**audal).

### Thalamic Projections (Efferent Pathway)
After synapsing in the spinal nucleus of the trigeminal nerve, the second-order neurons cross the midline and ascend via the [[trigeminothalamic tract]] to relay information to the [[thalamus]]. The specific target nuclei in the thalamus depend on the subdivision of origin:
*   **Posterior nucleus (PO):** Receives inputs primarily from the **caudal sub-divisions** of the Spinal V.
*   **Ventral posterior and lateral nucleus (VPL):** Receives inputs from the **rostral sub-divisions** of the Spinal V (as well as from the main sensory nucleus of the trigeminal nerve).

### Clinical Correlates & Applied Physiology

*   **[[Trigeminal Neuralgia]]**: This condition presents as episodic bursts of severe, lancinating facial pain, often triggered by mild mechanical stimulation of a "trigger zone". It is frequently caused by mechanical compression of the trigeminal nerve roots or trigeminal ganglion by an aberrant artery. When analgesic control fails, surgical lesions of the **caudal sub-division** of the spinal nucleus are sometimes performed to relieve this untreatable chronic facial pain.
*   **Crossed Sensory Loss (Brainstem Lesion)**: A unilateral lesion in the medulla can simultaneously damage the descending tract of the trigeminal nerve and the adjacent crossed [[lateral spinothalamic tract]]. This unique anatomical grouping results in a classic presentation:
    *   Loss of pain and temperature on the *ipsilateral* half of the face (due to damage to the uncrossed descending trigeminal fibers).
    *   Loss of pain and temperature on the *contralateral* half of the body (due to damage to the already-crossed spinothalamic tract).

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
