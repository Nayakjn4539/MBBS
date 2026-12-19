---
status: pending
tags: []
subject: Physiology
topic: Complex Brain Functions
up: 1130
---

# Reflex Modification

### Basic Mechanisms of Reflex Modification

Reflexes integrated at the level of the spinal cord (such as the [[stretch reflex]] and [[withdrawal reflex]]) are continuously modulated and fine-tuned by higher centers in the [[central nervous system]] (CNS). This supraspinal modification is achieved via descending motor pathways that exert both excitatory and inhibitory influences on spinal circuits.

*   **Direct control of Motor Neurons:** Descending tracts synapse directly on [[alpha motor neurons]] to initiate or suppress reflex contraction. 
*   **Interneuron Modulation:** Most descending pathways terminate on [[spinal interneurons]], altering the threshold for reflex activation (e.g., modulating [[reciprocal inhibition]] or facilitating [[afterdischarge]]).
*   **Gamma-Loop Modulation:** The CNS modifies the sensitivity of the [[muscle spindle]] stretch receptor by regulating the firing of [[gamma motor neurons]]. 

#### Role of the Gamma Motor System
The gamma motor neurons innervate the contractile ends of [[intrafusal muscle fibers]] within the muscle spindle. 
*   **Spindle Sensitization:** When gamma motor neurons are stimulated by the bulboreticular facilitatory region of the brainstem, the intrafusal fibers contract, stretching the central receptor zone. This lowers the threshold for the stretch reflex.
*   **Alpha-Gamma Coactivation:** During voluntary movement, upper motor neurons simultaneously activate both alpha motor neurons and gamma motor neurons. This prevents the muscle spindle from becoming unloaded (slack) during muscle shortening, maintaining continuous sensory feedback and reflex readiness.

> [!warning] Diagram Alert
> Flowchart illustrating alpha-gamma coactivation and its effect on muscle spindle tension during voluntary muscle contraction

### Specific Descending Pathways Modulating Reflexes

The modification of reflexes is a delicate balance between inhibitory and excitatory descending tracts:

*   **Corticospinal Tract:** Primarily involved in fine, skilled movements. It generally exerts an inhibitory influence on spinal stretch reflexes. Loss of this tract leads to exaggerated reflexes.
*   **Vestibulospinal Tract:** Originates in the vestibular nuclei and carries powerful excitatory signals to the alpha motor neurons and gamma motor neurons of extensor (antigravity) muscles, enhancing extensor stretch reflexes to maintain posture.
*   **Reticulospinal Tracts:**
    *   *Pontine Reticulospinal Tract:* Excitatory to extensor reflexes; activated by the pontine reticular formation.
    *   *Medullary Reticulospinal Tract:* Inhibitory to extensor reflexes; receives input from the cerebral cortex and red nucleus to counterbalance pontine excitation.

### Disorders of Reflex Modification

Disruptions in the CNS hierarchy lead to predictable and highly testable abnormalities in reflex function, predominantly seen as "release phenomena" where lower spinal reflexes operate without higher-level modulation.

#### Upper Motor Neuron (UMN) Lesions
Interruption of the descending motor pathways (especially the corticospinal tract and associated inhibitory reticulospinal fibers) removes the normal suppressive effect on spinal reflexes.
*   **Hyperreflexia:** Deep tendon reflexes (e.g., knee jerk) become greatly exaggerated.
*   **Spasticity:** A velocity-dependent increase in muscle tone due to hyperexcitable stretch reflexes. 
*   **[[Clonus]]:** Rhythmic, oscillating muscle contractions in response to sustained stretch, caused by a hyperactive, unsynchronized stretch reflex loop.
*   **Pathological Reflexes:** Appearance of the Babinski sign (dorsiflexion of the great toe and fanning of other toes upon stroking the plantar surface of the foot), representing a failure of the CNS to suppress a primitive withdrawal reflex.

#### Spinal Shock
When the spinal cord is suddenly transected, all cord functions distal to the lesion immediately become depressed.
*   **Mechanism:** Acute loss of continuous, tonic facilitation from descending pathways (primarily the reticulospinal tracts and vestibulospinal tracts).
*   **Clinical Presentation:** Immediate, profound areflexia (complete absence of reflexes) and flaccid paralysis. Over weeks to months, reflexes return and become hyperactive due to denervation hypersensitivity and the sprouting of new, unmodulated local synapses.

#### Decerebrate and Decorticate Rigidity
These are severe postural abnormalities resulting from specific levels of brainstem or cortical damage, characterized by profound reflex dysregulation.

| Feature | [[Decorticate Rigidity]] | [[Decerebrate Rigidity]] |
| :--- | :--- | :--- |
| **Lesion Level** | Above the midbrain (above the red nucleus) | Mid-collicular level (between superior and inferior colliculi) |
| **Upper Extremities** | Flexed, internally rotated | Extended, pronated |
| **Lower Extremities** | Extended, plantar-flexed | Extended, plantar-flexed |
| **Pathophysiology** | Loss of cortical inhibition, but intact [[rubrospinal tract]] drives upper limb flexion. | Loss of cortical/rubral control. Unopposed excitation of extensor motor neurons by the pontine reticular formation and vestibular nuclei. |

#### Cerebellar Disorders
The [[cerebellum]] normally dampens and coordinates movement by modifying reflex responses in real-time.
*   **Pendular Knee Jerk:** In cerebellar disease, eliciting the patellar reflex causes the lower leg to swing back and forth multiple times like a pendulum. This occurs due to the loss of the cerebellum's damping function, which normally uses proprioceptive feedback to stop the reflex movement cleanly.
*   **Hypotonia:** Decreased resting muscle tone due to reduced facilitation of the gamma motor neurons by the deep cerebellar nuclei.

### Behavioral Modification of Reflexes
The CNS can also modify reflexes based on repetitive sensory experience and learning:
*   **[[Habituation]]:** A progressive decrease in a reflex response to a repeated, benign stimulus (e.g., diminished withdrawal reflex if the stimulus is not noxious).
*   **[[Sensitization]]:** A prolonged, enhanced reflex response to an ordinarily benign stimulus after exposure to an intense or noxious stimulus.
*   **Conditioned Reflexes:** Through associative learning (Classical Pavlovian conditioning), a reflex can be modified so that an initially neutral stimulus (e.g., a bell) elicits an autonomic or somatic reflex response (e.g., salivation) previously triggered only by an unconditioned stimulus (e.g., food).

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
