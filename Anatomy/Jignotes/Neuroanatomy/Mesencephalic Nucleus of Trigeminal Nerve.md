---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 978
---
# Mesencephalic Nucleus of Trigeminal Nerve

### Location and Extent
* Located primarily within the [[Midbrain]] (mesencephalon).
* Situated in the lateral part of the central gray matter surrounding the cerebral aqueduct. 
* Extends inferiorly from the midbrain into the upper part of the pons, reaching as far down as the principal (main) sensory nucleus of the trigeminal nerve.

### Unique Histological Feature
* The mesencephalic nucleus is composed of a column of unipolar (pseudounipolar) nerve cells.
* **Embryological anomaly:** It is the *only* known site in the entire central nervous system containing primary sensory (first-order) neurons whose cell bodies are located *inside* the CNS. Normally, such first-order sensory neurons are restricted to peripheral sensory ganglia (e.g., the trigeminal ganglion or dorsal root ganglia). 
* Proprioceptive fibers bypass the trigeminal ganglion entirely to reach these unipolar cells directly.

### Functional Column and Modality
* **Functional Column:** General Somatic Afferent (GSA).
* **Sensory Modality:** Unconscious and conscious Proprioception (position and movement sense).

### Afferent Connections (Inputs)
The peripheral processes of the unipolar neurons in the mesencephalic nucleus receive proprioceptive sensory information from specialized receptors located in the head and neck. 

| Receptor Location | Structures Involved |
| :--- | :--- |
| **Masticatory Apparatus** | Muscles of mastication, periodontal ligaments (teeth), and the temporomandibular joint (TMJ). |
| **Extraocular Structures** | Extraocular muscles controlling eyeball movement. |
| **Facial Region** | Muscles of facial expression. |

### Efferent Connections (Outputs)
The central processes (axons) of these unipolar neurons follow two primary pathways to facilitate both rapid reflexes and conscious perception:

1. **Reflex Arc Pathway (Monosynaptic):** Fibers project downward and synapse directly on the motor nucleus of the [[Trigeminal nerve]] located in the pons. This establishes a two-neuron reflex arc, primarily responsible for the stretch reflex of the muscles of mastication (e.g., the jaw-jerk reflex).
2. **Ascending Sensory Pathway:** Other central processes cross the median plane and ascend as part of the **trigeminal lemniscus**. These fibers terminate by synapsing on the third-order neurons in the [[Ventral posteromedial nucleus]] (VPM) of the thalamus. From the thalamus, the axons travel through the internal capsule to reach the primary somatosensory cortex (postcentral gyrus, areas 3, 1, and 2) for the conscious appreciation of jaw and bite position.

> [!warning] Diagram Alert
> transverse section of the midbrain showing the location of the mesencephalic nucleus of the trigeminal nerve lateral to the cerebral aqueduct and its reflex arc connections to the motor nucleus in the pons

### Clinical Anatomy: The Jaw-Jerk Reflex
* **Mechanism:** Tapping the chin downward with the mouth slightly open stretches the masseter and temporalis muscles. 
* **Afferent Limb:** Stretch receptors (muscle spindles) send impulses directly to the mesencephalic nucleus.
* **Efferent Limb:** The mesencephalic neurons send direct monosynaptic collaterals to the trigeminal motor nucleus, which fires efferent impulses causing the jaw muscles to contract and close the mouth.
* **Clinical Significance:** The jaw-jerk reflex is normally absent or very slight. A hyperactive (exaggerated) jaw-jerk reflex indicates an upper motor neuron lesion above the level of the pons. 

### Mnemonic
To remember the function and location of this nucleus, use the **4 M's**:
* **M**esencephalic nucleus is in the
* **M**idbrain, handles 
* **M**uscle position (proprioception) for 
* **M**astication!

***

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
