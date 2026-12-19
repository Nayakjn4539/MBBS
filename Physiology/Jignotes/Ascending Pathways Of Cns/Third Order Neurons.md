---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1162
---

# Third Order Neurons

### Overview of [[Gustatory Afferent Pathways#Third-Order Neurons|Third-Order Neurons]]

In the ascending sensory pathways of the [[central nervous system]], the **third-order neuron** is typically the final relay neuron in the sequence transmitting conscious sensory information from the periphery to the cerebral cortex. 

*   **Cell Body Location:** Located within specific sensory relay nuclei of the [[thalamus]].
*   **Termination:** Projects to the [[primary somatosensory cortex]] (SI) located in the postcentral gyrus of the parietal lobe.
*   **Primary Function:** To process, filter, and relay sensory signals (such as touch, pain, temperature, and proprioception) from the thalamus to the cerebral cortex for conscious perception and localization.

> [!warning] Diagram Alert
> A schematic drawing of an ascending sensory tract illustrating the sequence of first-order, second-order, and third-order neurons from the peripheral receptor, decussating in the spinal cord or brainstem, synapsing in the thalamus, and projecting to the primary somatosensory cortex

### Anatomical Course

The pathway of the third-order neuron follows a highly specific and somatotopically organized anatomical trajectory:
1.  **Origin:** Thalamic nuclei (primarily the [[ventral posterolateral nucleus]] and [[ventral posteromedial nucleus]]).
2.  **Projection:** Axons exit the thalamus and ascend ipsilaterally.
3.  **Transit:** Fibers pass densely packed through the posterior limb of the internal capsule.
4.  **Radiation:** Fibers fan out outward through the corona radiata (white matter of the cerebral hemispheres).
5.  **Destination:** Terminate predominantly in **Brodmann's areas 3, 1, and 2** of the primary somatosensory cortex.

### Distribution in Major [[Ascending Pathways]]

The specific thalamic nuclei involved depend on the anatomical source and sensory modality being relayed. 

| Ascending Pathway | Modality Transmitted | Thalamic Nucleus Origin | Cortical Termination |
| :--- | :--- | :--- | :--- |
| **Dorsal Column-Medial Lemniscus Pathway** | Fine touch, vibration, conscious proprioception (body) | Ventral posterolateral (VPL) nucleus | Primary somatosensory cortex (SI) |
| **[[Anterolateral System]] (Spinothalamic Tract)** | Pain, temperature, crude touch (body) | Ventral posterolateral (VPL) nucleus | Primary somatosensory cortex (SI) |
| **Trigeminal Pathway** | Fine touch, pain, temperature, proprioception (face) | Ventral posteromedial (VPM) nucleus | Primary somatosensory cortex (SI) (lateral portion) |
| **Paleospinothalamic Tract** | Slow, chronic, aching pain | Intralaminar nuclei and midline nuclei | Diffuse projection to [[limbic system]] and widespread cortical areas |
| **Gustatory Pathway** | Taste | Ventral posteromedial (VPM) nucleus | Postcentral gyrus and opercular insular area |

### Functional Significance and Somatotopy

*   **[[Sensory Homunculus]]:** The projection of third-order neurons is highly organized. Neurons carrying information from the lower limbs project to the medial aspect of the somatosensory cortex (within the longitudinal fissure), while those carrying information from the hands and face project to the more lateral, expansive regions. 
*   **Conscious Perception:** Only pathways that utilize a thalamocortical projection (a third-order neuron) reach conscious awareness. For example, the [[spinocerebellar tracts]], which only utilize two neurons and terminate in the [[cerebellum]], carry *unconscious* proprioception.
*   **Cortical Feature Extraction:** Once the third-order neurons deliver the signal to the primary somatosensory cortex, cortical neurons begin higher-order processing, such as feature extraction (e.g., determining the direction of a moving stimulus or recognizing an object by touch, known as stereognosis).

### Clinical Application: [[Thalamic Syndrome]]

Because the thalamus houses the cell bodies of all major third-order neurons for conscious somatic sensation, a lesion (such as a stroke affecting the thalamic nuclei) can cause profound sensory deficits. 
*   **Features:** Contralateral loss of all sensation (anesthesia), often followed by a period of intense, poorly localized, and spontaneous pain (known as thalamic pain syndrome or Dejerine-Roussy syndrome). 
*   **Internal Capsule Lesions:** Damage to the internal capsule will also sever the ascending axons of these third-order neurons, leading to dense contralateral hemianesthesia (along with hemiplegia if motor tracts are involved).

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
