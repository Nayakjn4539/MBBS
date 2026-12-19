---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 976
---
# Chief Sensory Nucleus of Trigeminal Nerve

### Overview and Location
The **Chief Sensory Nucleus** of the trigeminal nerve, also referred to as the main or principal sensory nucleus, is a major collection of sensory neurons situated within the central nervous system. 
*   **Location:** It lies in the posterior (tegmental) part of the upper [[pons]].
*   **Relation:** It is positioned immediately lateral to the motor nucleus of the trigeminal nerve. 
*   **Continuity:** Inferiorly, it is continuous with the spinal nucleus of the trigeminal nerve.

### Functional Column
The chief sensory nucleus belongs to the **General Somatic Afferent (GSA)** functional column. This column is responsible for receiving exteroceptive impulses from the skin of the face and the mucous membranes of the cranial region.

### Functions and Sensory Modalities
This nucleus specifically mediates fine, discriminative sensations from the facial region. Its primary sensory modalities include:
1.  **Light Touch:** Perception of fine, discriminative touch.
2.  **Pressure:** Sensation of pressure from the skin of the face, anterior scalp, and underlying mucous membranes.

*Mnemonic:* **C**hief **T**ouches **P**ons. (**C**hief sensory nucleus mediates **T**ouch and **P**ressure, located in the **P**ons).

### Neural Pathway (Connections)
The conduction of sensory impulses for touch and pressure from the face follows a classic three-neuron pathway:

*   **First-Order Neurons:** The cell bodies are located in the **trigeminal (semilunar or Gasserian) ganglion**. Their peripheral processes receive touch and pressure stimuli from the face, while their central processes enter the anterior aspect of the pons to synapse on the chief sensory nucleus.
*   **Second-Order Neurons:** The cell bodies are located within the chief sensory nucleus. The axons of these neurons cross the median plane (decussate) and ascend through the brainstem as a distinct tract called the trigeminal lemniscus.
*   **Third-Order Neurons:** The trigeminal lemniscus terminates by synapsing on the **ventral posteromedial (VPM) nucleus** of the [[thalamus]]. The axons of these third-order neurons then travel through the [[internal capsule]] and corona radiata to terminate in the primary somatosensory cortex (areas 3, 1, and 2) located in the postcentral gyrus.

> [!warning] Diagram Alert
> neural pathway showing the trigeminal lemniscus ascending from the chief sensory nucleus in the pons to the ventral posteromedial nucleus of the thalamus

### Clinical Anatomy
*   **Dissociated Sensory Loss:** Because the sensory modalities of the trigeminal nerve are anatomically separated in the brainstem (touch/pressure in the upper pons via the chief sensory nucleus, and pain/temperature in the lower pons and medulla via the spinal nucleus), specific lesions can cause a *dissociated sensory loss*. For example, a localized lesion in the medulla will cause a loss of pain and temperature sensation on the ipsilateral face, but the sensations of light touch and pressure will be preserved because the chief sensory nucleus in the upper pons remains perfectly intact.
*   **Corneal Reflex:** The chief sensory nucleus acts as the central receiving station for the afferent limb of the corneal reflex (carried by the ophthalmic division of the trigeminal nerve), which then connects to the facial nerve nucleus to produce a blink.

### Trigeminal Nerve Nuclei Comparison
| Nucleus | Brainstem Location | Modality / Function | Functional Column |
| :--- | :--- | :--- | :--- |
| **Chief (Principal) Sensory** | Upper Pons | Touch and pressure | GSA |
| **Spinal Nucleus** | Lower Pons to C2 | Pain and temperature | GSA |
| **Mesencephalic** | Midbrain to Upper Pons | Proprioception (muscles of mastication, TMJ) | GSA |
| **Motor Nucleus** | Upper Pons | Motor to muscles of mastication (and 4 others) | SVE (Branchial Efferent) |

> [!warning] Diagram Alert
> transverse section of the upper pons showing the anatomical positions of the chief sensory nucleus and the motor nucleus of the trigeminal nerve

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
