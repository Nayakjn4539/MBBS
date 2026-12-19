---
status: pending
tags: []
subject: Physiology
topic: Trigeminal System
up: 1183
---

# Trigeminal System

### Functional Organization of the Trigeminal System
The trigeminal system provides a complete somatosensory representation of the head, face, and oral cavity. It transmits sensory information (touch, pain, temperature, and proprioception) and provides motor innervation to the muscles of mastication. 

Sensory inputs are carried via three main divisions of the [[trigeminal nerve]] (Cranial Nerve V):
1. **Ophthalmic division (V1)**
2. **Maxillary division (V2)**
3. **Mandibular division (V3)**

> [!warning] Diagram Alert
> Illustration of the face showing the sensory innervation territories of the ophthalmic (V1), maxillary (V2), and mandibular (V3) divisions of the trigeminal nerve

Most first-order sensory neurons are pseudobipolar cells with their cell bodies located in the trigeminal ganglion (also known as the semilunar ganglion or gasserian ganglion). From this ganglion, proximal axons enter the brainstem at the midpontine level and divide into ascending and descending branches to reach various nuclei.

### Nuclei of the Trigeminal System
The trigeminal nuclear complex consists of four main divisions: three sensory nuclei and one motor nucleus. 

| Trigeminal Nucleus | Structural/Functional Homologue | Function & Input | Pathway/Output |
| :--- | :--- | :--- | :--- |
| **Main Sensory Nucleus** (Chief Sensory V) | Dorsal column nuclei | Receives large-diameter fibers carrying fine/discriminative touch and low-threshold mechanoreceptor input from the face and teeth. | Ascends via the trigeminal lemniscus to the [[thalamus]]. |
| **Spinal Nucleus** (Descending V) | Spinothalamic pathway | Receives intermediate and small-caliber axons carrying pain, temperature, and crude touch via the descending trigeminal tract. | Ascends via the [[trigeminothalamic tract]] to the thalamus. |
| **Mesencephalic Nucleus** | [[Dorsal root ganglion]] | Unique nucleus containing first-order neurons within the CNS. Innervates stretch receptors in muscles of mastication and other head muscles. | Projects to the motor nucleus of trigeminal nerve for local reflexes and to the reticular formation. |
| **Motor Nucleus of Trigeminal Nerve** | Ventral horn motor neurons | Contains motor neurons that project via the trigeminal nerve to innervate skeletal muscles of the head (e.g., muscles of mastication). | Efferent motor commands and local jaw reflexes. |

#### Sub-divisions of the Spinal Nucleus (Spinal V)
The spinal nucleus of trigeminal nerve is further divided into three distinct functional zones from rostral to caudal:
*   **Oral sub-division:** Receives nociceptive inputs primarily from the oral cavity.
*   **Interpolar sub-division:** Receives nociceptive inputs from the teeth, gums, and oral mucous membranes.
*   **Caudal sub-division:** Receives the majority of nociceptive afferent fibers from the entire face.

### Trigeminal Sensory Pathways
After synapsing in the brainstem trigeminal nuclei, second-order neurons decussate (cross over) and project to higher brain centers. 

*   **Pathways for Fine Touch and Proprioception:** Fibers from the main sensory nucleus ascend in the trigeminal lemniscus (running alongside the medial lemniscus).
*   **Pathways for Pain and Temperature:** Fibers forming the descending trigeminal tract descend through the medulla to synapse in the spinal nucleus. From there, second-order neurons cross over and join the trigeminothalamic tract.
*   **Thalamic Terminations:** The ascending fibers terminate primarily in the contralateral thalamus. 
    *   The ventral posterior lateral nucleus (VPL) and ventral posterior medial nucleus (VPM) receive inputs from the rostral sub-divisions of the spinal V and the main sensory V. 
    *   The posterior nuclei (PO) of the thalamus receive inputs specifically from the caudal sub-division of the spinal V.

> [!warning] Diagram Alert
> Schematic drawing tracing the trigeminal pathways from the peripheral receptors on the face, through the trigeminal ganglion, synapsing in the main sensory and spinal nuclei, decussating, and ascending via the trigeminal lemniscus to the specific nuclei of the thalamus

### Applied Physiology: Trigeminal Neuralgia
**[[Trigeminal Neuralgia]]** (also known as Tic Douloureux) is a chronic pain condition characterized by spontaneous, severe, and lancinating (piercing) pain in the distribution of one or more branches of the trigeminal nerve.

*   **Triggers:** The pain occurs in episodic bursts and is typically triggered by weak, otherwise non-painful mechanical stimulation (e.g., light touch, chewing, wind) applied to a highly specific and restricted trigger zone. This zone may be located on the cheek, nose, lip, oral mucosa, teeth, or scalp. 
*   **Pathophysiology:** The condition frequently arises due to mechanical compression and damage to the trigeminal ganglion or nerve roots by an adjacent looping artery. This chronic irritation leads to nerve degeneration and hyperexcitability.
*   **Treatment Modalities:** 
    *   *Pharmacological:* Analgesic control (often requiring anticonvulsants/neuropathic pain medications).
    *   *Surgical (Vascular):* Surgical displacement (microvascular decompression) of the offending artery often resolves the condition.
    *   *Surgical (Neural):* In untreatable, refractory cases, targeted surgical release or lesioning of the trigeminal ganglion or the caudal sub-division of the spinal nucleus of trigeminal nerve may be considered to block nociceptive transmission.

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
