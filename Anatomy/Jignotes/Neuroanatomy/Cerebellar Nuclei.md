---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 982
---
# Cerebellar Nuclei

### Deep Cerebellar Nuclei

The cerebellar nuclei are discrete subcortical masses of grey matter deeply embedded within the central white matter core of the cerebellum. They act as the primary relay stations for almost all efferent output leaving the cerebellum. 

#### Anatomical Arrangement
There are four pairs of deep cerebellar nuclei situated on each side of the midline. 

**Mnemonic** for the arrangement of the nuclei from **Lateral to Medial**: **Doctor Eat Good Food**
*   **D**entate
*   **E**mboliform
*   **G**lobose
*   **F**astigial

#### Features of the Individual Nuclei

*   **Nucleus Dentatus (Dentate Nucleus)**
    *   *Position:* The most lateral and by far the largest of the deep cerebellar nuclei.
    *   *Phylogeny:* Associated with the neocerebellum.
    *   *Morphology:* It has the appearance of a crumpled purse or bag with its opening (hilum) facing medially. It can be further subdivided anatomically into dorsomedial microgyric and ventrocaudal macrogyric parts.
    *   *Outflow:* The interior of the "bag" is filled with white matter consisting of efferent fibers. These fibers exit through the hilum to form the bulk of the superior cerebellar peduncle.

*   **Nucleus Emboliformis (Emboliform Nucleus)**
    *   *Position:* Situated immediately medial to the dentate nucleus, partially covering its hilum.
    *   *Phylogeny:* Associated with the paleocerebellum.
    *   *Grouping:* Together with the globose nucleus, it is frequently referred to functionally as the **nucleus interpositus**.

*   **Nucleus Globosus (Globose Nucleus)**
    *   *Position:* Situated medial to the emboliform nucleus.
    *   *Phylogeny:* Associated with the paleocerebellum.

*   **Nucleus Fastigii (Fastigial Nucleus)**
    *   *Position:* The most medial of the nuclei, located near the midline (vermis) close to the roof of the fourth ventricle.
    *   *Phylogeny:* Associated with the archicerebellum.

> [!warning] Diagram Alert
> Transverse section of the cerebellum illustrating the medial to lateral arrangement of the fastigial, globose, emboliform, and dentate nuclei within the deep white matter core

#### Connections of the Cerebellar Nuclei

The axons from the neurons of the intracerebellar nuclei form the main cerebellar outflow. They do not send direct fibers to the lower motor neurons of the spinal cord but exert their influence indirectly via the brainstem and cerebral cortex.

##### Afferent Inputs
*   **Inhibitory:** They receive strong, direct inhibitory synaptic input from the Purkinje cells of the cerebellar cortex. 
*   **Excitatory:** They receive excitatory collateral branches from both incoming mossy fibers and climbing fibers before these tracts ascend to reach the cerebellar cortex.

##### Efferent Outputs

| Originating Nucleus | Exit Pathway (Peduncle) | Major Terminations / Targets |
| :--- | :--- | :--- |
| **Dentate, Emboliform, Globose** | superior cerebellar peduncle | Contralateral Red nucleus, Contralateral [[thalamus]] |
| **Fastigial** | inferior cerebellar peduncle | Vestibular nuclei, Reticular formation |

*   *Dentatorubral and Dentatothalamic Tracts:* Efferents from the lateral nuclei pass through the superior cerebellar peduncle and decussate in the midbrain to reach the contralateral red nucleus and thalamus (coordinating voluntary muscle activity).
*   *Fastigiovestibular and Fastigioreticular Tracts:* Efferents from the medial fastigial nucleus pass through the inferior cerebellar peduncle to influence the vestibular and reticular nuclei (modulating muscle tone, posture, and equilibrium). 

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
