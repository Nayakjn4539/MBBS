---
status: pending
tags: []
subject: Physiology
topic: Movements Of The Eye
up: 1445
---

# Vestibular Eye Movements

#### Overview of the Vestibulo-Ocular Reflex (VOR)
*   **Definition:** The vestibulo-ocular reflex (VOR) is a highly specialized reflex mechanism that stabilizes gaze by moving the eyes in the exact opposite direction of head rotation.
*   **Function:** It ensures that images remain fixed and stable on the [[retina]] (specifically the fovea) during rapid movements of the head, preventing visual blurring.
*   **Sensory Input:** The reflex is driven primarily by the [[semicircular canals]] (which detect angular acceleration) and the [[otolith organs]] (which detect linear acceleration and head tilt) within the [[inner ear]]. 

> [!warning] Diagram Alert
> neural circuitry underlying the horizontal vestibulo-ocular reflex showing connections from the semicircular canals to the cranial nerve nuclei

#### Mechanism of the Horizontal VOR
The horizontal VOR is the most classically studied vestibular eye movement. The following precise sequence of events occurs when the head rotates (for example, to the left):
1.  **Receptor Activation:** Leftward head rotation causes endolymph within the left horizontal semicircular canal to move relative to the canal walls, deflecting the stereocilia and stimulating the hair cells. Simultaneously, the right horizontal canal is inhibited.
2.  **Afferent Transmission:** Excitatory signals travel via the vestibulocochlear nerve (CN VIII) to the left vestibular nuclei located in the brainstem.
3.  **Contralateral Motor Activation:** Neurons from the left vestibular nuclei cross over the midline and project to the contralateral (right) abducens nucleus (CN VI).
4.  **Muscle Execution (Right Eye):** The right abducens nerve directly innervates and causes contraction of the right lateral rectus muscle (abducting the right eye).
5.  **Ipsilateral Motor Activation:** Excitatory interneurons from the right abducens nucleus travel back across the midline via the medial longitudinal fasciculus (MLF) to the ipsilateral (left) oculomotor nucleus (CN III).
6.  **Muscle Execution (Left Eye):** The left oculomotor nerve innervates and causes contraction of the left medial rectus muscle (adducting the left eye).
7.  **Net Result:** Both eyes turn smoothly to the **right** at the exact same velocity that the head turns to the **left**, stabilizing the visual field.

#### Nystagmus
*   **Definition:** An involuntary, rhythmical, oscillatory movement of the eyeball.
*   **Phases of Nystagmus:**
    *   **Slow Phase:** Driven by the vestibulo-ocular reflex, attempting to keep the eyes locked on a target as the head continues to move.
    *   **Fast Phase (Saccadic phase):** A rapid, corrective reset of the eyes back to the primary position once they reach the limit of their physical excursion. By clinical convention, the *direction* of the nystagmus is named after the direction of this fast phase.
*   **Postrotatory Nystagmus:** When a person is spun in a chair (e.g., a Bárány chair) and suddenly stopped, the endolymph continues to move due to inertia. This creates the sensory illusion of rotating in the opposite direction, triggering a nystagmus where the fast phase is directed *opposite* to the original rotation.

#### Clinical Testing: The Caloric Test
The caloric test assesses the integrity of the [[vestibular apparatus]] and the associated brainstem pathways by introducing warm or cold water into the external auditory canal.

*   **Warm Water:** Simulates a head turn *toward* the irrigated ear. The eyes slowly drift away, and the fast saccadic reset (nystagmus) is directed *toward* the irrigated ear.
*   **Cold Water:** Simulates a head turn *away from* the irrigated ear. The eyes slowly drift toward the irrigated ear, and the fast saccadic reset (nystagmus) is directed *away from* the irrigated ear.

> **Mnemonic for Caloric Testing: COWS** (Identifies the direction of the fast phase of nystagmus)
> **C**old = **O**pposite side
> **W**arm = **S**ame side

#### Clinical Significance & Abnormalities

| Pathology / Condition | Description & Impact on Vestibular Eye Movements |
| :--- | :--- |
| **Internuclear Ophthalmoplegia (INO)** | A lesion in the medial longitudinal fasciculus disrupts communication between the abducens nucleus and the oculomotor nucleus. Results in impaired adduction of the ipsilateral eye and nystagmus of the abducting contralateral eye. |
| **Brainstem Lesions** | Damage to the vestibular nuclei or cranial nerve nuclei (CN III, IV, VI) can abolish the VOR, leading to [[diplopia]] (double vision) and blurred vision during head movements. |
| **[[Meniere's disease]]** | Characterized by episodic [[vertigo]], [[tinnitus]], and hearing loss due to fluid imbalance in the labyrinth; can trigger spontaneous, abnormal nystagmus even at rest. |
| **Coma Assessment** | The VOR (tested via the "doll's eyes" maneuver or caloric testing) is used to assess brainstem viability in comatose patients. An intact reflex indicates a functioning brainstem. |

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
