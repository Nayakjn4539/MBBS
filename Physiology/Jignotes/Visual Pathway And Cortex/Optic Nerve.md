---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1421
---

# Optic Nerve

### Origin and Formation of the Optic Nerve
The optic nerve (Cranial Nerve II) forms the critical first segment of the [[visual pathway]], transmitting visual information from the [[retina]] to the [[central nervous system]].

*   **Cellular Origin:** The nerve is formed by the convergence of the axons of the retinal ganglion cells.
*   **Point of Exit:** These unmyelinated axons travel across the innermost layer of the retina and exit the eyeball at the [[optic disc]] (also called the optic nerve head).
*   **Location of Exit:** The optic nerve leaves the eye at a point approximately 3 mm medial to and slightly above the posterior pole of the globe. 
*   **The Blind Spot:** Because there are no photoreceptors (rods or cones) overlying the optic disc, this specific area does not respond to light, creating a physiological blind spot in the visual field.
*   **Fiber Count:** There are approximately one million nerve fibers in the human optic nerve (illustrating massive convergence from the numerous photoreceptors to the retinal ganglion cells).

> [!warning] Diagram Alert
> Schematic of the eye and retina showing the convergence of retinal ganglion cell axons forming the optic nerve at the optic disc

### Anatomical Course and Decussation
After exiting the eye, the optic nerve travels posteriorly toward the brain. Its fibers follow a highly organized trajectory:

1.  **Optic Nerve segment:** Carries fibers from both the nasal and temporal halves of the ipsilateral retina.
2.  **[[Optic Chiasm]]:** The two optic nerves meet at the base of the brain to form the optic chiasm. 
    *   *Nasal fibers:* Fibers from the nasal half of each retina (which carry information from the temporal visual field) decussate (cross) to the contralateral side.
    *   *Temporal fibers:* Fibers from the temporal half of each retina (which carry information from the nasal visual field) remain uncrossed and continue on the ipsilateral side.
3.  **[[Optic Tract]]:** After the chiasm, the rearranged fibers form the optic tracts. Each optic tract contains fibers from the temporal half of the ipsilateral retina and the nasal half of the contralateral retina.

**Mnemonic to remember decussation:** 
*"**N**asal fibers cross near the **N**ose, but **T**emporal fibers stay on their **T**erritory."*

### Brain Targets and Terminations
While the primary destination is the visual cortex for conscious sight, the fibers of the optic nerve actually project to several distinct regions of the brain for different functions:

*   **Lateral Geniculate Nucleus (LGN):** Located in the [[thalamus]], this is the major relay station for conscious visual perception. Fibers synapse here before traveling via the [[geniculocalcarine tract]] (optic radiation) to the [[primary visual cortex]] (Brodmann's area 17).
*   **Superior Colliculus:** Located in the midbrain, involved in the control of saccadic eye movements and visual orientation reflexes.
*   **Pretectal Nucleus:** Involved in mediating the [[pupillary light reflex]].
*   **[[Suprachiasmatic Nucleus]]:** Located in the Adrenal Gland, this target controls circadian rhythms and the sleep-wake cycle based on light/dark cycles.

### Clinical Correlates and Pathologies

Because of the precise topographical arrangement of fibers in the visual pathway, lesions at specific points produce highly predictable [[visual field defects]].

| Pathology / Lesion Site | Clinical Manifestation / Visual Defect | Pathophysiological Basis |
| :--- | :--- | :--- |
| **Optic Nerve Lesion (Complete)** | **Complete ipsilateral blindness (Anopsia)** | Total interruption of all afferent visual signals from one eye. |
| **Optic Chiasm Lesion** | **[[Optic Chiasm#Bitemporal Hemianopsia\|Bitemporal hemianopsia]]** | Often caused by a pituitary tumor. It destroys the crossing nasal fibers, knocking out the temporal visual fields of *both* eyes. |
| **Optic Tract Lesion** | **Homonymous hemianopsia** | Loss of vision in the entire contralateral visual field (e.g., a right optic tract lesion causes blindness in the left visual field of both eyes). |
| **[[Optic Neuritis]]** | **Blurred vision, pain with eye movement, central scotoma** | Inflammation of the optic nerve, highly associated with demyelinating diseases like [[Multiple Sclerosis]] (MS). |
| **[[Papilledema]]** | **Protrusion of the optic disc** | Edema caused by increased intracranial pressure pushes the optic disc forward into the vitreous space. |
| **[[Optic Atrophy]]** | **Exaggerated depression of the optic disc (Cupping)** | Loss of retinal ganglion cells and their axons (such as in [[glaucoma]]) leads to an enlarged optic cup. |

> [!warning] Diagram Alert
> Diagram of the visual pathway showing lesions at the optic nerve, optic chiasm, and optic tract, alongside their corresponding visual field defects (Anopsia, Bitemporal Hemianopsia, and Homonymous Hemianopsia)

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
