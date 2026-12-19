---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1261
---

# Medial Vestibulospinal Tract

### Overview and Classification
The medial vestibulospinal tract is a vital descending motor pathway of the [[central nervous system]] that plays an essential role in coordinating reflex movements and maintaining equilibrium. It is functionally and anatomically classified as one of the [[Descending Pathways#Medial System Pathways|medial system pathways]]—a group of descending tracts that also includes the reticulospinal tract, [[tectospinal tract]], and [[anterior corticospinal tract]]. These medial pathways primarily govern the axial musculature and proximal muscles to control posture and balance.

> [!warning] Diagram Alert
> Course and bilateral projection of the medial vestibulospinal tract from the vestibular nuclei to the cervical spinal cord

### Origin, Course, and Termination
*   **Origin:** The tract originates primarily from the medial vestibular nucleus and the inferior vestibular nucleus located within the brainstem (specifically the medulla).
*   **Course:** The fibers of this tract project *bilaterally* and descend through the anterior funiculus and medial funiculus of the spinal cord. 
*   **Termination:** Unlike some descending tracts that travel the entire length of the spinal cord, the medial vestibulospinal tract extends only to the cervical spinal cord. It terminates in the ventromedial area of the spinal gray matter, where it synapses on the medial group of motor neurons located in the ventral horn.

### Physiological Functions
*   **Control of Neck Musculature:** By synapsing exclusively on cervical spinal motor neurons, the primary function of this tract is the precise control of the neck musculature. 
*   **Vestibular Reflexes:** It rapidly relays sensory feedback from the [[vestibular apparatus]] directly to the motor neurons of the neck. This facilitates reflexive adjustments of the head and neck position in response to changes in body acceleration or sudden shifts in spatial orientation.
*   **Postural Stability:** Working in tandem with other medial system pathways, it ensures the stabilization of the head in space, which is critical for maintaining a stable visual field (via coordination with eye movements) and overall postural balance.

### Comparison of Vestibulospinal Tracts
To fully understand its role, it is clinically useful to contrast the medial vestibulospinal tract with its counterpart, the [[lateral vestibulospinal tract]].

| Feature | Medial Vestibulospinal Tract | Lateral Vestibulospinal Tract |
| :--- | :--- | :--- |
| **Origin** | Medial vestibular nucleus and inferior vestibular nucleus | Lateral vestibular nucleus |
| **Spinal Projection** | Bilateral | Ipsilateral |
| **Level of Termination** | Ends at the cervical spinal cord | Extends to all spinal levels |
| **Target Muscles** | Neck musculature | Antigravity muscles (e.g., proximal limb extensors) |
| **Primary Function** | Head and neck reflex adjustments | Maintenance of upright posture and balance |

*Mnemonic:* 
To remember the specific target of the **M**edial Vestibulospinal Tract, remember: "**M**edial controls the **M**idline **M**uscles of the neck."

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
