---
status: pending
tags: []
subject: Physiology
topic: Trigeminal System
up: 1188
---

# Trigeminothalamic Tract

The trigeminothalamic tract (also known as the trigeminal lemniscus) is the primary ascending somatosensory pathway that relays sensory information—such as pain, temperature, touch, and proprioception—from the face, [[oral cavity]], and head to the [[thalamus]]. 

#### Pathway and Neuronal Organization

**1. First-Order Neurons ([[Primary Afferent Fibers]])**
*   **Cell Bodies:** Located in the semilunar ganglion (also known as the gasserian ganglion or trigeminal ganglion). These are pseudobipolar neurons.
*   **Peripheral Distribution:** Innervation is divided into three main branches:
    *   Ophthalmic division (V1)
    *   Maxillary division (V2)
    *   Mandibular division (V3)
*   **Central Processes:** The proximal axons enter the brainstem and divide into ascending and descending branches to synapse on second-order neurons. Additional primary afferents from stretch receptors in the [[Mastication#Muscles of Mastication|muscles of mastication]] project to the trigeminal motor nucleus or the nearby reticular formation.

**2. Second-Order Neurons (Brainstem Nuclei)**
The central processes synapse in two major brainstem nuclei:
*   **Spinal Nucleus of Trigeminal Nerve (Spinal V):** The trigeminal homologue of the spinothalamic tract. It receives nociceptive (pain and temperature) inputs via small-diameter fibers. It is subdivided into:
    *   *Caudal sub-division:* Receives nociceptive inputs directly from the face.
    *   *Interpolar sub-division:* Receives inputs from the teeth, gums, and oral mucous membranes.
    *   *Oral sub-division:* Receives nociceptive inputs primarily from the oral cavity.
*   **Main Sensory Nucleus of Trigeminal Nerve (Main Sensory V):** Located rostrally. It acts as the trigeminal homologue of the dorsal column nuclei. It receives ipsilateral projections from low-threshold [[mechanoreceptors]] (mediating fine touch and proprioception) from the face and teeth via large-diameter fibers.

**3. The Trigeminothalamic Tract**
*   Axons from the spinal nucleus and the main sensory nucleus generally cross to the opposite side of the brainstem (decussate).
*   They ascend toward the thalamus as the trigeminal lemniscus, running alongside the [[medial lemniscus]].
*   Additionally, axons from the reticular formation (carrying proprioceptive and motor-related sensory information) join the trigeminothalamic tract.

**4. Third-Order Neurons (Thalamic Terminations)**
The ascending fibers terminate primarily in the contralateral thalamus within specific nuclei:
*   **[[Ventral Posteromedial Nucleus]] (VPM):** A major thalamic relay center for trigeminal sensory signals.
*   **Ventral Posterior and Lateral Nucleus (VPL):** Receives inputs from the rostral sub-divisions of Spinal V and the Main Sensory V.
*   **Posterior Nucleus (PO):** Receives inputs from the caudal sub-divisions of Spinal V.
*   From the thalamus, third-order neurons project the sensory information to the somatosensory cortex for conscious perception.

> [!warning] Diagram Alert
> Pathway of the Trigeminothalamic Tract from the trigeminal ganglion through the brainstem nuclei (Spinal V and Main Sensory V) crossing the midline and ascending to the thalamus

#### Somatosensory Representation and Function

| Feature | Spinal Nucleus (Spinal V) | Main Sensory Nucleus (Main Sensory V) |
| :--- | :--- | :--- |
| **Fiber Type** | Small diameter | Large diameter |
| **Sensory Modality** | Pain and temperature (nociception) | Fine touch, pressure, and proprioception |
| **Spinal Cord Homologue** | Spinothalamic tract | Dorsal column nuclei |
| **Thalamic Projection** | Caudal portion projects to Posterior Nucleus (PO) | Projects to Ventral Posterior and Lateral Nucleus (VPL) / Ventral Posteromedial Nucleus (VPM) |

#### Applied Physiology: [[Trigeminal Neuralgia]]
**Trigeminal Neuralgia** (also called *Tic Douloureux*) is a chronic, severely debilitating pain condition associated with this pathway.
*   **Pathophysiology:** Most often caused by mechanical compression of the trigeminal nerve roots (commonly by an impinging artery), leading to nerve irritation or degeneration.
*   **Clinical Features:** Characterized by episodic bursts of severe, lancinating facial pain localized to the distribution of one or more branches of the [[trigeminal nerve]].
*   **Trigger Zones:** Mild mechanical stimulation (like light touch) of specific, restricted areas (e.g., cheek, nose, lip, oral mucosa) can provoke intense pain episodes.
*   **Management:**
    *   Medical management with analgesics/anticonvulsants.
    *   Surgical microvascular decompression to physically separate the impinging artery from the trigeminal nerve roots.
    *   Surgical lesioning of the caudal sub-division of the spinal nucleus of trigeminal nerve to interrupt the pain pathway in cases of untreatable chronic facial pain.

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
