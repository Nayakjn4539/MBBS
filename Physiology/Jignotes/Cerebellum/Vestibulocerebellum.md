---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1282
---

# Vestibulocerebellum

### Functional Anatomy and Phylogeny
The Vestibulocerebellum is the anatomical and functional division of the cerebellum primarily responsible for maintaining balance and coordinating eye movements. 
*   **Anatomical Structure**: It is composed of the nodulus (located in the vermis) and the flanking flocculus in the cerebellar hemispheres on each side. Together, these structures form the flocculonodular lobe.
*   **Phylogeny**: It is phylogenetically the oldest part of the cerebellum, thus it is also referred to as the archicerebellum. It developed in parallel with the vestibular system to control body equilibrium.

> [!warning] Diagram Alert
> A mid-sagittal and ventral view of the cerebellum highlighting the flocculonodular lobe (vestibulocerebellum) and its proximity to the brainstem

### Connections of the Vestibulocerebellum
The Vestibulocerebellum functions as a comparator for the vestibular system, receiving continuous sensory feedback regarding head position and movement, and sending corrective motor signals back to the brainstem.

| Connection Type | Origin / Destination | Pathway / Tract | Function / Notes |
| :--- | :--- | :--- | :--- |
| **Afferent (Input)** | [[Vestibular apparatus]] (labyrinths) and vestibular nuclei | Vestibulocerebellar tract | Transmits sensory impulses regarding head position, linear acceleration, and angular rotation. |
| **Efferent (Output)** | Purkinje cells of the flocculonodular lobe | Inhibitory projections | Project directly to the vestibular nuclei and to the [[fastigial nucleus]] (a deep cerebellar nucleus). |
| **Efferent (Output)** | Fastigial nucleus | Fastigioreticular tract and projections to vestibular nuclei | Relays corrective signals to the brainstem reticular formation and vestibular nuclei to modulate the vestibulospinal tract and reticulospinal tract. |

### Physiological Functions
The Vestibulocerebellum operates subconsciously to integrate vestibular signals and adjust motor outputs for balance.
*   **Maintenance of Equilibrium**: It works in close association with the vestibular apparatus and the brainstem vestibular nuclei to constantly adjust postural muscle tone, maintaining balance during stance, rotation, and acceleration.
*   **Coordination of Eye Movements**: It integrates signals to stabilize gaze during head movements. It heavily influences the vestibulo-ocular reflex to keep the eyes fixated on a visual target while the head is in motion. 
*   **Regulation of Axial Musculature**: By projecting to the medial descending systems (vestibulospinal tract and reticulospinal tract), it regulates the tone of the axial muscles and proximal limb muscles, providing a stable postural background for movement.

### Clinical/Applied Physiology
Dysfunction or lesions localized to the Vestibulocerebellum (often caused by tumors like medulloblastomas in children) present with a distinct set of clinical signs collectively known as flocculonodular lobe syndrome.

*   **Truncal Ataxia**: Patients exhibit a wide-based, unsteady, "drunken" gait due to severe loss of equilibrium. Unlike lesions in the [[spinocerebellum]], there is typically no pronounced ataxia of the limbs when the patient is lying down (the limbs are coordinated, but standing/walking is severely impaired).
*   **[[Nystagmus]]**: An involuntary, rhythmical, oscillatory movement of the eyeball. Because the vestibulocerebellum coordinates eye movements with the vestibular system, its damage results in an inability to stabilize gaze.
*   **[[Vertigo]]**: A subjective sensation of spinning or dizziness often accompanies vestibular and vestibulocerebellar disorders.
*   **Disequilibrium at Rest**: Unlike some cerebellar lesions that only manifest during movement, vestibular disequilibrium can be present even when the patient is at rest.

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
