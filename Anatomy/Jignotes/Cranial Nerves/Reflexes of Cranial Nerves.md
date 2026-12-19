---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1029
---
# Reflexes of Cranial Nerves

### Visual and Pupillary Reflexes

#### 1. Pupillary Light Reflex (Direct and Consensual)
When light is shone into one eye, the pupil of that eye constricts (*direct light reflex*), and the pupil of the opposite eye also constricts (*consensual light reflex*). 
*   **Afferent Limb:** [[Optic nerve]] (CN II) transmits light signals to the pretectal nucleus in the midbrain.
*   **Efferent Limb:** Oculomotor nerve (CN III) carries preganglionic parasympathetic fibers from the Edinger-Westphal nucleus to the ciliary ganglion. Postganglionic fibers via short ciliary nerves supply the *sphincter pupillae* muscle.
*   **Clinical Application:** Loss of the light reflex with a preserved accommodation reflex is known as the *Argyll Robertson pupil*, classically seen in neurosyphilis.

> [!warning] Diagram Alert
> Flowchart demonstrating the afferent and efferent neural pathways of the direct and consensual pupillary light reflexes

#### 2. Accommodation Reflex
This reflex occurs when the eyes shift focus from a distant object to a near object. It involves three components: pupillary constriction, thickening of the lens, and convergence of the eyes.
*   **Afferent Limb:** CN II transmits visual impulses to the visual cortex.
*   **Efferent Limb:** CN III (parasympathetic component) supplies the *ciliaris* muscle (for lens thickening) and the *sphincter pupillae* (for pupillary constriction). Somatic motor fibers of CN III supply the *medial rectus* muscles for eye convergence.

#### 3. Visual Body Reflex
Automatic movements of the eyes, head, and neck in response to visual stimuli.
*   **Afferent Limb:** CN II to the superior colliculus.
*   **Efferent Limb:** Tectobulbar and tectospinal tracts synapse with anterior horn cells and cranial nerve motor nuclei to move skeletal muscles of the head and neck.

---

### Protective and Defensive Reflexes

#### 4. Corneal (Blink) Reflex
A bilateral blinking response triggered by touching the cornea (e.g., with a wisp of cotton). 
*   **Afferent Limb:** Ophthalmic division of the [[Trigeminal nerve]] (CN V1) carries touch sensation from the cornea to the principal sensory nucleus.
*   **Efferent Limb:** Facial nerve (CN VII) provides motor innervation to the *orbicularis oculi* muscle to close the eyelids.
*   **Clinical Application:** In facial nerve palsy (e.g., Bell's palsy) or trigeminal nerve injury, this reflex is lost or diminished.

#### 5. Sneeze Reflex
Irritation of the nasal mucosa provokes a forceful expulsion of air to clear the nasal passages.
*   **Afferent Limb:** Maxillary division of the Trigeminal nerve (CN V2) senses the irritation.
*   **Efferent Limb:** Coordinated output via the [[Vagus nerve]] (CN X) and spinal nerves (phrenic and intercostal nerves) to the respiratory and palatal muscles.

#### 6. Gag (Pharyngeal) Reflex
Stimulation of the posterior pharyngeal wall, tonsillar area, or base of the tongue induces an involuntary gag or swallow to prevent choking.
*   **Afferent Limb:** [[Glossopharyngeal nerve]] (CN IX) senses the touch/irritation.
*   **Efferent Limb:** CN X supplies the pharyngeal constrictor muscles via the nucleus ambiguus.

---

### Proprioceptive Reflexes

#### 7. Jaw Jerk Reflex (Masseter Reflex)
A stretch reflex elicited by tapping downward on the chin while the mouth is slightly open, causing the masseter muscles to jerk the mandible upward.
*   **Afferent Limb:** Mandibular division of the Trigeminal nerve (CN V3) carries proprioceptive impulses from muscle spindles to the *mesencephalic nucleus* of CN V.
*   **Efferent Limb:** CN V3 carries motor impulses from the motor nucleus of CN V to the muscles of mastication.
*   **Clinical Application:** An exaggerated jaw jerk reflex indicates an upper motor neuron lesion above the level of the pons.

---

### Cardiovascular Reflexes

#### 8. Carotid Sinus Reflex
A baroreceptor reflex regulating blood pressure. Elevated blood pressure stretches the carotid sinus wall, triggering a compensatory drop in heart rate.
*   **Afferent Limb:** Carotid sinus branch of CN IX.
*   **Efferent Limb:** Parasympathetic fibers of CN X to the heart, slowing the heart rate via the sinoatrial (SA) node.

---

### Summary Table of Major Cranial Nerve Reflexes

| Reflex | Afferent Limb (Sensory In) | Efferent Limb (Motor Out) | Major Effector Muscle(s) |
| :--- | :--- | :--- | :--- |
| **Pupillary Light** | CN II (Optic) | CN III (Oculomotor) | Sphincter pupillae |
| **Accommodation** | CN II (Optic) | CN III (Oculomotor) | Ciliaris, Sphincter pupillae, Medial rectus |
| **Corneal** | CN V1 (Ophthalmic) | CN VII (Facial) | Orbicularis oculi |
| **Sneeze** | CN V2 (Maxillary) | CN X (Vagus) & Spinal nerves | Respiratory & pharyngeal muscles |
| **Gag** | CN IX (Glossopharyngeal)| CN X (Vagus) | Pharyngeal constrictors |
| **Jaw Jerk** | CN V3 (Mandibular) | CN V3 (Mandibular) | Muscles of mastication (Masseter) |
| **Carotid Sinus** | CN IX (Glossopharyngeal)| CN X (Vagus) | Cardiac pacemaker (SA node) |

> **Easy Recall Mnemonic for High-Yield Reflexes!**
> Remember the input/output numbers:
> *   **Corneal Reflex:** *5 in, 7 out* (CN V1 in, CN VII out)
> *   **Gag Reflex:** *9 in, 10 out* (CN IX in, CN X out)
> *   **Light Reflex:** *2 in, 3 out* (CN II in, CN III out)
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
