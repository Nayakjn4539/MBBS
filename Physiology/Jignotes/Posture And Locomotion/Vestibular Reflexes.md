---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1245
---

# Vestibular Reflexes

### Overview of Vestibular Reflexes
The [[vestibular apparatus]] acts as the primary sensory system for maintaining equilibrium, maintaining upright posture, and coordinating eye movements with head movements. It detects changes in the body's position in space and rapidly generates vestibular reflexes to appropriately adjust the [[muscle tone]] of the neck, trunk, limbs, and extraocular muscles.

These reflexes operate continuously as part of the extrapyramidal system, working alongside visual and proprioceptive feedback to form a stable background for voluntary movement and locomotion.

### Receptors for Vestibular Reflexes
Vestibular reflexes are driven by highly specialized sensory receptors located within the [[inner ear]]'s bony and membranous labyrinths. The primary functional unit is the hair cell, which transduces mechanical force into electrical receptor potentials.

| Sensor Type | Location | Specific Receptor Structure | Stimulus Detected |
| :--- | :--- | :--- | :--- |
| **[[Semicircular canals]]** (Anterior, Posterior, Horizontal) | Base of each canal | [[Crista ampullaris]] (covered by the gelatinous cupula) | **Angular acceleration** (rotational head movements). |
| **[[Otolith organs]]** | [[Utricle]] and [[Saccule]] | [[Macula]] (covered by otolithic membrane with calcium carbonate crystals) | **Linear acceleration** and **static head tilt** (gravity). |

### Major Vestibular Reflexes
The neural output from the hair cells travels via the vestibulocochlear nerve (Cranial Nerve VIII) to the vestibular nuclei in the brainstem, which serve as the integration center for three primary motor reflexes.

#### 1. Vestibulo-ocular reflex (VOR)
The VOR is a crucial gaze-stabilizing reflex. It ensures that when the head moves, the eyes move at the exact same velocity in the opposite direction, keeping the visual image perfectly still on the [[retina]] (specifically the fovea centralis).

*   **Stimulus:** Head rotation (e.g., turning the head to the left).
*   **Sensory Transduction:** 
    *   Leftward rotation causes the endolymph in the left horizontal semicircular canal to shift due to inertia, pushing the cupula toward the kinocilium.
    *   This depolarizes the left hair cells, increasing the firing rate of the left vestibular nerve.
    *   Simultaneously, the right horizontal canal is hyperpolarized (decreased firing).
*   **Central Pathway:** 
    *   Excitatory signals travel from the left vestibular nuclei through the medial longitudinal fasciculus (MLF).
*   **Efferent Response:** 
    *   Signals cross over to excite the right **abducens nucleus (CN VI)**, which contracts the right **lateral rectus** muscle.
    *   Internuclear neurons from the right abducens nucleus travel back across the midline to excite the left **oculomotor nucleus (CN III)**, contracting the left **medial rectus** muscle.
*   **Motor Output:** Both eyes smoothly deviate to the *right* to compensate for the leftward head turn.

> [!warning] Diagram Alert
> Neural circuitry of the horizontal vestibulo-ocular reflex, illustrating the excitatory and inhibitory pathways from the horizontal semicircular canals to cranial nerves III and VI via the MLF.

> **Mnemonic for Extraocular Muscle Innervation (crucial for VOR tracking):**
> **LR6 - SO4 - Rest 3**
> *   **L**ateral **R**ectus = CN **VI** (Abducens nerve)
> *   **S**uperior **O**blique = CN **IV** (Trochlear nerve)
> *   All the **Rest** = CN **III** (Oculomotor nerve)

#### 2. Vestibulospinal reflex (VSR)
The VSR stabilizes the body below the neck to maintain an upright posture and prevent falls during head movements or body tilts. 

*   **Stimulus:** Tilting of the body or changes in linear acceleration (detected primarily by the otolith organs and supplemented by the semicircular canals).
*   **Central Pathway:** Signals from the vestibular apparatus are sent to the lateral and medial vestibular nuclei.
*   **Efferent Response:**
    *   The **[[lateral vestibulospinal tract]]** projects uncrossed to all levels of the spinal cord. It exerts a powerful excitatory influence on [[alpha motor neurons]] and [[gamma motor neurons]] that innervate the **antigravity muscles** (primarily the proximal limb extensors) and inhibits flexor motor neurons.
    *   This rapid adjustment in muscle tone provides the rigid support needed to stay upright against gravity.

#### 3. Vestibulocollic reflex (VCR)
The VCR acts specifically on the neck musculature to stabilize the head in space independently of the trunk.

*   **Stimulus:** Unexpected head movements or accelerations.
*   **Central Pathway:** Input passes to the medial and inferior vestibular nuclei.
*   **Efferent Response:** Signals travel bilaterally down the **[[medial vestibulospinal tract]]**, descending only as far as the cervical and upper thoracic spinal cord segments. 
*   **Motor Output:** Selectively activates cervical motor neurons to contract neck muscles that oppose the head movement, ensuring the head remains level.

### Integration with Posture and Locomotion
Vestibular reflexes do not act in isolation. They are highly integrated with other pathways to coordinate smooth locomotion:
*   **Cerebellar Modulation:** The [[vestibulocerebellum]] (flocculonodular lobe) receives direct input from the vestibular apparatus and projects back to the vestibular nuclei. It dynamically adjusts the "gain" or sensitivity of the VOR and VSR, allowing for motor learning and the refinement of balance.
*   **Brainstem Postural Centers:** The excitatory lateral vestibulospinal tract works in parallel with the [[pontine reticulospinal tract]] to facilitate extensor muscle tone. This system is normally counterbalanced by the inhibitory [[medullary reticulospinal tract]] (driven by higher cortical centers).

### Pathophysiological and Clinical Correlates

*   **[[Nystagmus]]:** An involuntary, rhythmic oscillation of the eyes. Normal physiological nystagmus (e.g., post-rotatory nystagmus) is driven by the VOR. It consists of a slow phase driven by the vestibular apparatus and a fast "catch-up" saccadic phase driven by the brainstem/cortex. 
*   **[[Decerebrate Rigidity]]:** Occurs with brainstem lesions (typically mid-collicular) that disconnect higher inhibitory cortical centers from the brainstem. The uninhibited vestibular nuclei and pontine reticular formation cause massive over-excitation of the antigravity muscles, leading to rigid extension of all four limbs. (Note: Deafferentation via dorsal rhizotomy proves that the vestibulospinal tract acts directly on alpha motor neurons, as rigidity persists even without muscle spindle input).
*   **[[Vertigo]]:** The false perception of spinning or movement. It is the hallmark symptom of vestibular dysfunction. A common cause is **[[Meniere's disease]]**, characterized by episodic vertigo, sensorineural hearing loss, and tinnitus due to excessive endolymph fluid pressure.
*   **[[Motion sickness]]:** Occurs when there is a significant sensory conflict between the vestibular reflexes (signaling movement) and visual/proprioceptive inputs (signaling stillness).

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
