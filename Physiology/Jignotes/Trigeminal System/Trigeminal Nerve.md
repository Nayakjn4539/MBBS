---
status: pending
tags: []
subject: Physiology
topic: Trigeminal System
up: 1184
---

# Trigeminal Nerve

### Overview of the Trigeminal System

The trigeminal system provides a complete somatosensory representation of the face, oral cavity, teeth, and cranial meninges. The primary sensory neurons of the trigeminal nerve (Cranial Nerve V) are pseudobipolar neurons. The cell bodies for these afferent fibers are primarily located in the semilunar ganglion, also known as the gasserian ganglion or trigeminal ganglion.

> [!warning] Diagram Alert
> Anatomical distribution of the ophthalmic, maxillary, and mandibular divisions of the trigeminal nerve

### Anatomical Divisions

The trigeminal nerve divides into three major branches that supply distinct territories of the face and head:
1. **Ophthalmic division (V1):** Innervates the upper face, forehead, and eye.
2. **Maxillary division (V2):** Innervates the mid-face, nasal cavity, and upper teeth.
3. **Mandibular division (V3):** Innervates the lower face, jaw, lower teeth, and contains the motor fibers for the [[Mastication#Muscles of Mastication|muscles of mastication]].

*Mnemonic:* **O**h **M**y **M**andible! (**O**phthalmic, **M**axillary, **M**andibular).

### Trigeminal Nuclear Complex

The central processes of the trigeminal ganglion cells enter the brainstem at the midpontine level. The [[Trigeminal Nerve#Trigeminal Nuclear Complex|trigeminal nuclear complex]] consists of four main divisions—three sensory and one motor. 

| Nucleus | Location | Function & Characteristics |
| :--- | :--- | :--- |
| **Mesencephalic nucleus** | Midbrain | Unique because it contains first-order sensory neurons within the CNS, making it functionally analogous to a [[dorsal root ganglion]]. Relays proprioceptive information. |
| **Main sensory nucleus** (Chief sensory) | Midpons | Receives large-caliber axons carrying fine, discriminative touch and low-threshold mechanoreceptor inputs from the face and teeth. It is the trigeminal homologue of the dorsal column nuclei. |
| **[[Spinal trigeminal nucleus]]** (Descending) | Medulla to upper cervical spinal cord | Receives intermediate- and small-caliber axons carrying pain, temperature, and crude touch. Subdivided into three regions: oral, interpolar, and caudal. |
| **Motor nucleus of the trigeminal nerve** | Midpons | Projects motor neurons to the skeletal muscles of the head, primarily the muscles of mastication. |

#### Subdivisions of the Spinal Trigeminal Nucleus
The spinal trigeminal nucleus (caudal nucleus) is further divided into three distinct sub-divisions:
*   **Oral sub-division (Pars oralis):** Located uppermost, it primarily receives nociceptive inputs from the oral cavity.
*   **Interpolar sub-division (Pars interpolaris):** Located in the middle, it receives inputs from the teeth, gums, and oral mucosa.
*   **Caudal sub-division (Pars caudalis):** Located lowermost, it receives a vast majority of the nociceptive afferent fibers from the face. Surgical lesions here are sometimes performed to treat intractable facial pain.

### Central Trigeminal Pathways

Sensory fibers originating from the face travel through specific ascending tracts to reach the [[thalamus]] and subsequently the somatosensory cortex. 

#### 1. Fine Touch and Proprioception Pathway
*   **First-order neurons:** Originate in the trigeminal ganglion and project to the main sensory nucleus in the pons.
*   **Second-order neurons:** Arise from the main sensory nucleus, cross the midline, and ascend via the trigeminal lemniscus. 
*   **Third-order neurons:** Terminate in the specific sensory nuclei of the thalamus, notably the [[ventral posteromedial nucleus]] (VPM) and [[ventral posterolateral nucleus]] (VPL).
*   **Cortical projection:** Thalamic neurons project to the ventrolateral portion of the [[primary somatosensory cortex]] (SI), where the face, lips, and mouth have a disproportionately large cortical representation due to high innervation density.

#### 2. Pain and Temperature Pathway
*   **First-order neurons:** Enter the brainstem and descend via the descending tract of the trigeminal nerve to synapse in the spinal trigeminal nucleus.
*   **Second-order neurons:** Cross the midline and ascend via the ventral trigeminothalamic tract, which runs closely associated with the medial lemniscus.
*   **Third-order neurons:** Terminate in the ventral posteromedial nucleus (VPM), ventral posterior inferior nucleus (VPI), and the posterior thalamic nuclei (PO). They also send diffuse projections to the intralaminar complex.
*   **Cortical projection:** From the thalamus, signals are relayed to the somatosensory cerebral cortex for sensory discrimination and to other regions responsible for motivational-affective responses. 

### Applied Physiology

#### Trigeminal Neuralgia (Tic Douloureux)
[[Trigeminal neuralgia]] is a condition characterized by brief, episodic bursts of severe, lancinating, or stabbing pain in the distribution of one or more branches of the trigeminal nerve. 
*   **Etiology:** Most commonly caused by mechanical damage or root compression of the trigeminal ganglion or nerve roots by an adjacent looping artery (neurovascular compression). 
*   **Trigger Zones:** The pain is uniquely initiated by an innocuous or weak mechanical stimulus applied to a specific, restricted area called a trigger zone. Trigger zones may be located on the cheek, nose, lip, oral mucosa, teeth, or scalp, and might not anatomically correspond directly to the perceived pain area.
*   **Treatment:** 
    *   Pharmacologic management utilizing analgesics.
    *   Surgical interventions such as microvascular decompression (the Jannetta procedure) to move the offending artery away from the nerve.
    *   Sectioning of the peripheral nerve, dorsal rhizotomy, or placing lesions in the caudal sub-division of the spinal nucleus if medical control is inadequate.

#### Toothache
Teeth are heavily populated with nociceptors and are innervated by the maxillary and mandibular divisions of the trigeminal nerve. Unmyelinated Sensation Of Pain, Itch And Temperature, as well as myelinated Aδ fibers and Aβ fibers, enter through the root apex to form a neural plexus within the dental pulp. As the pulp is tightly encased in a rigid bony wall, any pulpal inflammation causes severe pain.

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
