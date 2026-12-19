---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 965
---
# Motor Nucleus of Trigeminal

### Motor Nucleus of the Trigeminal Nerve

The motor nucleus of the [[trigeminal nerve]] is a prominent collection of somatic motor neurons located within the central nervous system that provides the essential motor innervation for the muscles of mastication and other specialized muscles of the head and neck.

#### Anatomical Location and Functional Column
*   **Location:** The motor nucleus is situated in the tegmentum of the upper [[Pons]]. 
*   **Relations:** It lies immediately *medial* to the main sensory nucleus of the trigeminal nerve.
*   **Functional Column:** It belongs to the Special visceral efferent (SVE) or Branchial Efferent (BE) nuclear column. 
*   **Embryological Origin:** The neurons of this nucleus develop from the basal lamina and exclusively supply muscles derived from the mesoderm of the **first branchial (pharyngeal) arch**.

> [!warning] Diagram Alert
> Transverse section of the upper pons showing the location of the motor and main sensory nuclei of the trigeminal nerve

#### Course of the Motor Fibers
*   The axons arising from the motor nucleus form the distinct **motor root** of the trigeminal nerve.
*   The motor root emerges from the ventral surface of the pons, located slightly medial and anterior to the much larger sensory root.
*   Unlike the sensory root, the motor root *does not* synapse in or join the trigeminal ganglion; instead, it passes strictly deep (inferior) to the ganglion within the Meckel's cave.
*   It exits the cranial cavity through the **foramen ovale** and immediately joins the sensory root to form the trunk of the Mandibular nerve (V3) in the infratemporal fossa.

#### Central Connections
The motor nucleus integrates multiple inputs to coordinate complex movements like chewing, swallowing, and speech:
1.  **Corticonuclear (Corticobulbar) Tract:** Receives primarily **bilateral** upper motor neuron innervation from both cerebral hemispheres. 
2.  **Sensory Trigeminal Nuclei:** Receives local reflex connections from the mesencephalic, principal sensory, and spinal nuclei of the trigeminal nerve to mediate proprioceptive and protective reflexes.
3.  **Other Tracts:** Receives inputs from the reticular formation, red nucleus, and medial longitudinal fasciculus for widespread motor coordination.

#### Muscular Distribution
The motor nucleus supplies exactly **eight muscles**, all of which are 1st branchial arch derivatives.

**Mnemonic to remember the muscles supplied:**
***M.D. My TV***
*   **M**astication (4 muscles)
*   **D**igastric (Anterior belly)
*   **My**lohyoid
*   **T**ensor **T**ympani
*   **T**ensor **V**eli palatini

| Muscle Group | Specific Muscles Supplied | Function |
| :--- | :--- | :--- |
| **Muscles of Mastication** | Temporalis, Masseter, Lateral Pterygoid, Medial Pterygoid | Elevation, depression, protrusion, retraction, and side-to-side movements of the mandible. |
| **Suprahyoid Muscles** | Mylohyoid, Anterior belly of Digastric | Elevation of the hyoid bone and floor of the mouth; assists in depressing the mandible. |
| **Palatal Muscle** | Tensor veli palatini | Tenses the soft palate and opens the auditory tube during swallowing. |
| **Middle Ear Muscle** | Tensor tympani | Dampens the vibrations of the tympanic membrane in response to loud noises. |

#### Clinical Anatomy
*   **Lower Motor Neuron Lesion:** Injury to the motor nucleus or the mandibular nerve results in ipsilateral flaccid paralysis and eventual atrophy of the muscles of mastication.
*   **Jaw Deviation:** When a patient with a unilateral lesion attempts to open their mouth, the jaw noticeably **deviates toward the paralyzed side**. This occurs due to the unopposed forward-pulling action of the intact *contralateral* lateral pterygoid muscle.
*   **Loss of Reflexes:** Damage to the motor nucleus obliterates the efferent limb of the Jaw jerk reflex (the masseteric reflex), causing it to be diminished or absent. Both the afferent and efferent limbs of this reflex are mediated by the trigeminal nerve.
*   **Supranuclear Lesions:** Because the motor nucleus receives *bilateral* cortical innervation, a unilateral upper motor neuron lesion (e.g., a stroke in one cerebral hemisphere) usually produces minimal or no significant deficit in the muscles of mastication.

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
