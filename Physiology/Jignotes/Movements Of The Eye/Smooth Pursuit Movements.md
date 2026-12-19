---
status: pending
tags: []
subject: Physiology
topic: Movements Of The Eye
up: 1444
---

# Smooth Pursuit Movements

Smooth Pursuit Movements are a type of specialized, slow, and continuous eye movement designed to keep a moving visual target stabilized on the fovea centralis of the [[retina]]. *Please note that specific functional definitions contrasting the velocity of smooth pursuit against other eye movements rely on foundational medical knowledge from outside the provided sources, which you may want to independently verify.* 

These movements are essential for dynamic visual tracking and differ significantly from saccadic movements (rapid, ballistic jumps of the eye used when reading or shifting focus to a new target) and the [[vestibuloocular reflex]] (which stabilizes gaze during head movements).

#### Neural Pathway of Visual Tracking and Smooth Pursuit
Visual tracking involves transforming sensory visual signals into precise motor commands. The complex circuitry involves cortical processing of object motion, brainstem integration, and cerebellar fine-tuning before reaching the cranial nerve nuclei.

> [!warning] Diagram Alert
> Flowchart illustrating the neural circuitry of visual tracking from the retina to the extraocular muscles, including cortical, cerebellar, and brainstem relay centers

| Neural Structure | Category / Function |
| :--- | :--- |
| **Retina** | Initiates the sensory signal. |
| **Lateral Geniculate Nucleus (LGN)** | Thalamic relay center for visual inputs. |
| **[[Primary Visual Cortex]] (V1)** | Initial cortical processing of visual stimuli. |
| **MT & MST Areas** | Extrastriate cortical areas (Middle Temporal and Medial Superior Temporal) specifically involved in processing object motion. |
| **Frontal Eye Fields (FEF) & SEF** | Cortical areas (along with Supplementary Eye Fields) that generate descending motor commands for eye tracking. |
| **Pontine Nuclei & NRTP** | Brainstem relay centers that transfer the cortical sensory-motor signals to the cerebellum. |
| **[[Cerebellum]]** | Specifically the **flocculus**, **paraflocculus**, and **vermis**. Acts to fine-tune the motor command, providing damping and preventing overshoot. |
| **Vestibular Nuclei (y-group) & Fastigial Nucleus** | Brainstem and deep cerebellar nuclei that relay the processed command to the motor execution centers. |
| **Oculomotor Nuclei** | Cranial nerve nuclei (CN III, IV, VI) that issue the final motor commands to the extraocular muscles. |

#### Effector Mechanism: The Extraocular Muscles
The actual execution of smooth pursuit movements relies on the coordinated contraction and relaxation of the [[extraocular muscles]]. Abnormalities in this execution can lead to [[diplopia]] (double vision).

*   **Muscle Actions:**
    *   **Medial Rectus:** Adducts the eye.
    *   **Lateral Rectus:** Abducts the eye.
    *   **Superior Rectus:** Elevates the abducted eye.
    *   **Inferior Rectus:** Depresses the abducted eye.
    *   **Superior Oblique:** Depresses the adducted eye.
    *   **Inferior Oblique:** Elevates the adducted eye.

**Mnemonic for Extraocular Muscle Innervation:**
> **SO4 LR6** — All the rest are 3!
> *   **S**uperior **O**blique is innervated by CN **4** (Trochlear nerve).
> *   **L**ateral **R**ectus is innervated by CN **6** (Abducens nerve).
> *   All other extraocular muscles are innervated by CN **3** (Oculomotor nerve).

#### Integration with Other Eye Movements
During continuous visual tracking, smooth pursuit does not operate in isolation. It works synergistically with other ocular systems:
*   **Saccadic Movements:** If a tracked object moves too fast and slips off the fovea, the brain initiates a rapid catch-up "saccade" (a preplanned, ballistic movement) to quickly place the target back on the fovea.
*   **Vestibuloocular Reflex (VOR):** If the head is rotating while tracking an object, the VOR pathways (involving the [[semicircular canals]], vestibular nuclei, and medial longitudinal fasciculus) adjust the eye position to compensate for head movement, ensuring the smooth pursuit system can maintain target fixation.
*   **[[Nystagmus]]:** Normal tracking of a continuously moving background (like looking out a train window) produces an optokinetic nystagmus, consisting of a slow tracking phase (analogous to smooth pursuit) followed by a fast "saccadic" phase to snap the eyes back to the center.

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
