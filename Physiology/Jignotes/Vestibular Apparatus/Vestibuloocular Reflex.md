---
status: pending
tags: []
subject: Physiology
topic: Vestibular Apparatus
up: 1314
---


# Vestibuloocular Reflex (VOR)

The vestibuloocular reflex (VOR) is a highly specialized vestibular reflex designed to stabilize gaze during head movements. By coordinating head and eye movements, the VOR ensures that visual images remain steadily focused on the [[retina]], even during rapid or continuous movement.

### Functional Anatomy & Neural Circuitry
The VOR relies on a precise neural reflex arc connecting the vestibular apparatus of the [[inner ear]] to the motor nuclei of the brainstem that control eye movements. 

*   **Sensory Receptors:** The reflex is initiated by hair cells located within the [[semicircular canals]] (and [[otolith organs]]), which detect head rotation and linear acceleration.
*   **Afferent Pathway:** Signals are transmitted via vestibular afferent fibers of the vestibulocochlear nerve (cranial nerve VIII).
*   **Integrating Center:** The vestibular nuclei in the brainstem receive the excitatory input from the afferent fibers.
*   **Central Pathways:** The vestibular nuclei give rise to projections that travel through the medial longitudinal fasciculus (MLF) to reach specific ocular motor nuclei.
*   **Efferent Motor Nuclei:** The reflex targets the oculomotor nucleus (cranial nerve III), trochlear nucleus (cranial nerve IV), and abducens nucleus (cranial nerve VI).
*   **Effector Organs:** The [[extraocular muscles]] contract and relax in a coordinated fashion to produce conjugate eye movements opposite to the direction of head movement.

| Structure | Associated Nerve | Function in VOR Circuit |
| :--- | :--- | :--- |
| **Vestibular afferent fibers** | Cranial nerve VIII | Carries sensory input regarding head movement from the semicircular canals to the brainstem. |
| **Abducens nucleus** | Cranial nerve VI | Innervates the lateral rectus muscle; sends internuclear neurons to the contralateral MLF. |
| **Oculomotor nucleus** | Cranial nerve III | Innervates the medial rectus muscle (and others) for coordinated gaze. |
| **Trochlear nucleus** | Cranial nerve IV | Innervates the superior oblique muscle (involved in vertical and torsional VOR). |

*Mnemonic for Extraocular Muscle Innervation:* **LR6 SO4 R3** 
**L**ateral **R**ectus by cranial nerve VI, **S**uperior **O**blique by cranial nerve IV, and the **R**est by cranial nerve III.

### Mechanism of Action: The Horizontal VOR
To understand the precise routing of the VOR, consider the sequence of events during a **leftward head rotation**:

1. **Receptor Activation:** Leftward head rotation causes the endolymph to flow in a way that stimulates the left horizontal semicircular canal.
2. **Afferent Firing:** There is an *increase* in the activity of the left vestibular afferent fibers and a corresponding *decrease* in the activity of the right vestibular afferent fibers.
3. **Vestibular Nuclei Excitation:** The left vestibular nuclei receive this excitatory input.
4. **Contralateral Abducens Activation:** Excitatory projections cross the midline to stimulate the right abducens nucleus (cranial nerve VI).
5. **Lateral Rectus Contraction:** The right abducens nerve innervates and contracts the right lateral rectus muscle, pulling the right eye to the right.
6. **MLF Transmission:** Internuclear neurons from the right abducens nucleus project back across the midline via the medial longitudinal fasciculus (MLF) to excite the left oculomotor nucleus (cranial nerve III).
7. **Medial Rectus Contraction:** The left oculomotor nerve innervates and contracts the left medial rectus muscle, pulling the left eye to the right.

*Net Result:* As the head turns to the left, both eyes move conjugately to the right, maintaining a stable visual field. Inhibitory pathways operate in parallel to relax the opposing muscles (left lateral rectus and right medial rectus).

> [!warning] Diagram Alert
> A schematic of the neural circuits underlying the horizontal vestibuloocular reflex, showing the semicircular canals, vestibular nuclei, MLF, abducens nucleus, oculomotor nucleus, and the extraocular muscles.

### Clinical Significance

*   **[[Nystagmus]]:** An involuntary, rhythmic, oscillatory movement of the eyes. During sustained rotation or in cases of vestibular dysfunction, a nystagmus can occur. It consists of a slow phase (driven by the VOR tracking an object) and a fast "saccadic" phase (a rapid cortical resetting movement). 
*   **Internuclear Ophthalmoplegia (INO):** Lesions in the medial longitudinal fasciculus (MLF) disrupt the critical communication between the abducens nucleus and the contralateral oculomotor nucleus. This results in an inability to adduct the ipsilateral eye during lateral gaze, often accompanied by nystagmus in the abducting eye.
*   **Complementary Systems:** The VOR works in tandem with the optokinetic reflex to ensure continuous stabilization of gaze. While the VOR compensates for rapid, short-duration head movements, the optokinetic reflex stabilizes gaze during slow, sustained movements.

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
