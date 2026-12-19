---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1260
---

# Lateral Vestibulospinal Tract

### Origin and Anatomical Course
*   **Origin:** The lateral vestibulospinal tract originates exclusively from the lateral vestibular nucleus (also known as Deiters' nucleus) located in the pons and medulla oblongata.
*   **Inputs:** The lateral vestibular nucleus receives sensory input from the [[otolith organs]] (utricle and saccule), the [[semicircular canals]], and the [[cerebellum]] (specifically the [[vestibulocerebellum]]).
*   **Pathway:** The nerve fibers descend **ipsilaterally** (without crossing) through the anterior funiculus (or ventrolateral white column) of the spinal cord.
*   **Termination:** Unlike the [[medial vestibulospinal tract]] (which stops at cervical levels), the lateral vestibulospinal tract extends throughout the entire length of the spinal cord, terminating at all spinal levels. The fibers synapse primarily on interneurons and directly on [[alpha motor neurons]] and [[gamma motor neurons]] located in the medial portion of the ventral horn.

> [!warning] Diagram Alert
> Flowchart tracing the Lateral Vestibulospinal Tract from the lateral vestibular nucleus in the brainstem, descending ipsilaterally through the anterior funiculus, and synapsing on anterior motor neurons in the spinal cord

### Classification in the Motor System
*   **Medial System Pathway:** Physiologically, the lateral vestibulospinal tract is classified under the [[Descending Pathways#Medial System Pathways|medial system pathways]] of the descending motor tracts. 
*   Pathways in the medial system (which also include the reticulospinal tract, [[tectospinal tract]], and [[anterior corticospinal tract]]) are primarily responsible for the subconscious regulation of body posture, balance, and the control of axial musculature and proximal limbs.

### Physiological Functions
*   **Extensor Muscle Activation:** The primary role of this tract is to strongly excite the motor neurons that supply the antigravity muscles (primarily the proximal extensor muscles of the limbs and the muscles of the back). 
*   **Postural Reflexes:** It maintains upright body posture and balance by making rapid, reflex adjustments in muscle tone in response to changes in head position and linear/angular acceleration of the body detected by the [[vestibular apparatus]].
*   **Inhibition of Flexors:** While it strongly facilitates extensor motor neurons, it simultaneously inhibits the motor neurons supplying the antagonistic flexor muscles.

### Applied Physiology and Clinical Significance
*   **[[Decerebrate Rigidity]]:** If a severe brain injury or transection occurs at the midbrain level (between the superior and inferior colliculi), the upper inhibitory cortical and [[rubrospinal tract]] controls are severed, but the vestibulospinal tracts and reticulospinal tracts remain intact.
*   **Mechanism of Rigidity:** The lateral vestibular nucleus becomes "disinhibited" (freed from higher cortical inhibition) and spontaneously hyperactive. This leads to a massive, unopposed continuous discharge down the lateral vestibulospinal tract, resulting in excessive spastic tone in the extensor muscles.
*   **Clinical Presentation:** The patient presents with classic decerebrate posturing (exaggerated standing posture, marked extension of all four limbs, arched back, and downward pointed toes). Destruction of the vestibular nuclei will abolish this rigidity, proving that the lateral vestibulospinal tract is the major driver of this pathology.

### Mnemonic
**LVT** Loves **V**ery **T**ense **E**xtensors!
*   **L**ateral **V**estibulospinal **T**ract 
*   **L**eaves **V**estibular nucleus 
*   **T**riggers **E**xtensors (antigravity muscles) to keep you standing!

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
