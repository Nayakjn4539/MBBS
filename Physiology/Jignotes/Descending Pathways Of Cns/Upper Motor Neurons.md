---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1254
---
# Upper Motor Neurons

### Upper Motor Neurons (UMNs)

Upper motor neurons (UMNs) are motor neurons that originate in the motor areas of the cerebral cortex or brainstem and terminate either directly or indirectly (via interneurons) on [[lower motor neurons]] in the spinal cord or cranial nerve nuclei. Their axons form the major descending motor pathways of the central nervous system, carrying signals that regulate voluntary movement and posture.

> [!warning] Diagram Alert
> descending pathways of the CNS showing the corticospinal tract and extrapyramidal tracts originating from the cortex and brainstem and synapsing on lower motor neurons in the spinal cord

#### Classification of Descending Pathways
The axons of upper motor neurons are functionally and anatomically divided based on their termination sites within the spinal cord. 

*   **Lateral System Pathways:**
    *   Descend in the lateral columns (funiculi) of the spinal cord and terminate on laterally placed motor neurons in the ventral horn. 
    *   **Function:** Control distal limb muscles, primarily facilitating fine, skilled, and voluntary movements.
    *   **Major Tracts:** [[Lateral corticospinal tract]] and [[Rubrospinal tract]].
*   **Medial System Pathways:**
    *   Descend in the medial and anterior columns and terminate on medially placed motor neurons.
    *   **Function:** Control axial and proximal limb muscles, primarily for the regulation of posture, balance, and crude movements.
    *   **Major Tracts:** [[Anterior corticospinal tract]], Reticulospinal tract (medullary and pontine), Vestibulospinal tract (lateral and medial), and [[Tectospinal tract]].

#### Functions of Upper Motor Neurons
The supraspinal inputs carried by upper motor neurons to the spinal circuits perform three critical functions:
1.  **Initiation and execution** of voluntary motor activities.
2.  **Coordination and smoothing** of complex movements.
3.  **Postural adjustments** to provide a stable background and foundation for movement.
4.  **Regulation of [[muscle tone]]**, which is the resting resistance of muscles to changes in length.

---

### Upper Motor Neuron Lesions (Pyramidal Tract Syndrome)

Damage to upper motor neurons interrupts the cerebral cortical efferent fibers (e.g., due to strokes affecting the internal capsule, tumors, or [[amyotrophic lateral sclerosis]]). This interruption predominantly removes the descending inhibitory control over the brainstem nuclei and spinal reflex arcs, leading to a distinct constellation of clinical signs known as Upper Motor Neuron disease.

*   **Distribution of Weakness:** Paralysis or weakness typically affects broad regional groups of muscles (e.g., hemiplegia, paraplegia) rather than individual muscles. Lesions above the medullary decussation cause contralateral deficits, while lesions below cause ipsilateral deficits. Weakness is particularly prominent in distal muscles, especially the fingers.
*   **Spasticity and Hypertonia:** Increased resistance to passive movement. The loss of descending inhibition causes lower brainstem motor nuclei (like the vestibular and reticular nuclei) to become overactive, driving excessive muscle tone. 
*   **Hyperreflexia:** Deep tendon reflexes (phasic and tonic stretch reflexes) become grossly exaggerated.
*   **Pathological Reflexes:** Appearance of a positive Babinski sign (dorsiflexion of the big toe and fanning of the other toes when the lateral sole of the foot is stroked).
*   **Loss of Superficial Reflexes:** Absence of normal superficial responses, such as the abdominal reflex and cremasteric reflex.
*   **Absence of Severe Atrophy:** Muscle bulk is generally maintained, though mild disuse atrophy may develop over prolonged periods.
*   **Absence of Spontaneous Activity:** No fasciculations or fibrillations are observed.

> **Mnemonic for UMN Lesion Signs:** **STORM**
> *   **S**pasticity / **S**uperficial reflexes lost
> *   **T**one increased (Hypertonia)
> *   **O**utstretched toes (Positive Babinski sign)
> *   **R**eflexes exaggerated (Hyperreflexia)
> *   **M**uscle mass maintained (No severe atrophy)

---

### Comparison: UMN vs LMN Lesions

Understanding the difference between upper motor neuron damage and lower motor neuron damage is fundamental to neurological localization.

| Clinical Feature | Upper Motor Neuron (UMN) Lesion | Lower Motor Neuron (LMN) Lesion |
| :--- | :--- | :--- |
| **Muscle Tone** | Hypertonia (Spasticity) | Hypotonia (Flaccidity) |
| **Deep Tendon Reflexes** | Hyperreflexia (Exaggerated) | Hyporeflexia or Areflexia |
| **Muscle Atrophy** | Absent (or mild disuse atrophy late) | Pronounced (Neurogenic atrophy) |
| **Fasciculations** | Absent | Present |
| **Babinski Sign** | Positive (Extensor response) | Negative (Normal flexor response) |
| **Pattern of Weakness** | Regional (Groups of muscles, e.g., hemiplegia) | Segmental (Individual/specific muscles) |
| **Superficial Reflexes** | Lost | Intact (unless the specific nerve is damaged) |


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
