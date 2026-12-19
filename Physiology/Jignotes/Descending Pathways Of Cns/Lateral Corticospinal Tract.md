---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1256
---

# Lateral Corticospinal Tract

## Overview
The lateral corticospinal tract (LCST), also traditionally known as the pyramidal tract, is the major descending motor pathway in the [[central nervous system]]. It constitutes about 80% of the fibers in the corticospinal pathway and is the most important pathway for the control of fine, skilled voluntary activities, particularly of the distal extremities.

## Origin
The fibers of the corticospinal tract arise from pyramidal cells (including the giant Betz cells found in the 5th layer of the cortex). The origins of the fibers are distributed as follows:
*   **30%** from the [[primary motor cortex]] (Brodmann area 4).
*   **30%** from the premotor cortex and supplementary motor areas (Brodmann area 6).
*   **40%** from the somatosensory cortex (areas posterior to the central sulcus).

## Course of the Tract
The fibers undergo a specific anatomical course from the cortex down to the spinal cord:
1.  **Corona Radiata:** Fibers originating from the widespread cortical areas converge and descend in a radiating pattern called the corona radiata.
2.  **Internal Capsule:** They pass through the **posterior limb** of the internal capsule (squeezing between the caudate nucleus and the putamen of the [[basal ganglia]]).
3.  **Brainstem:** 
    *   **Midbrain:** Descend through the ventral brainstem as the cerebral peduncles (basis pedunculi).
    *   **Pons:** Pass through the longitudinal fascicles of the pons.
    *   **Medulla:** Form the prominent medullary pyramids on the ventral surface of the medulla oblongata.
4.  **Decussation:** In the lower medulla, approximately **80% of the fibers decussate** (cross over) to the opposite side at the pyramidal decussation.
5.  **Spinal Cord:** After crossing, these fibers descend in the lateral funiculus of the spinal cord to form the lateral corticospinal tract. (The remaining 20% of fibers that do not cross form the [[anterior corticospinal tract]]).

> [!warning] Diagram Alert
> Flowchart tracing the descending pathway of the lateral corticospinal tract from the cerebral cortex through the internal capsule, brainstem, and its decussation into the spinal cord

## Termination
*   Fibers of the lateral corticospinal tract terminate primarily on interneurons and directly on the [[alpha motor neurons]] (anterior horn cells) in the ventral horn of the spinal cord.
*   Specifically, they synapse on the **lateral group of motor neurons**, which are responsible for innervating the distal muscles of the limbs.
*   In the cervical enlargement, a high density of these fibers terminates directly on motor neurons to allow direct cortical control of intricate hand and finger movements.

## Functions
*   **Voluntary Movement:** Primarily responsible for the initiation and execution of skilled, fine, and discrete voluntary movements.
*   **Distal Muscle Control:** Exerts highly precise control over the distal musculature of the limbs, particularly the fingers and hands (e.g., playing a musical instrument, writing, grasping).
*   **Motor Neuron Modulation:** It generally acts to facilitate flexor motor neurons and inhibit extensor motor neurons.

## Applied Physiology: Lesions of the Lateral Corticospinal Tract

### Upper Motor Neuron (UMN) Paralysis
A lesion of the corticospinal tract above the level of the anterior horn cells results in upper motor neuron syndrome. Because the tract is tightly packed in the internal capsule, lesions here (such as a capsular stroke or hemorrhage) commonly cause massive neurological deficits.

*   **Contralateral Hemiplegia:** Paralysis of the opposite side of the body if the lesion is above the medullary decussation (e.g., a lesion in the right internal capsule causes left-sided hemiplegia).
*   **Spasticity & Hypertonia:** Increased muscle tone and resistance to passive movement, largely due to the loss of descending inhibitory control over brainstem motor nuclei and spinal reflexes (often resulting in "clasp-knife" rigidity).
*   **Hyperreflexia:** Exaggerated deep tendon reflexes (e.g., knee jerk) due to disinhibition of the local reflex arcs.
*   **Babinski Sign:** A positive Babinski sign (dorsiflexion of the great toe and fanning of the other toes when the lateral aspect of the sole of the foot is stroked) replaces the normal adult plantar flexion reflex.
*   **Loss of Superficial Reflexes:** Absence of abdominal and cremasteric reflexes.
*   **Clonus:** Rhythmic, involuntary muscle contractions may be elicited upon sustained stretch of a spastic muscle.
*   **Muscle Atrophy:** Disuse atrophy occurs gradually over a long period, unlike the rapid, profound atrophy with fasciculations seen in lower motor neuron lesions.

*Note: Pure corticospinal tract lesions are extremely rare in humans because the tract lies in close proximity to extrapyramidal pathways. A purely isolated lesion (e.g., restricted strictly to the medullary pyramid) presents mainly with distal muscle weakness (loss of fine finger movements) and a positive Babinski sign, but lacks the severe spasticity typically seen in internal capsule lesions.*

## Mnemonic
To remember the clinical signs of an **Upper Motor Neuron Lesion**, think **SPASTIC**:
*   **S**light atrophy (mostly from disuse)
*   **P**ositive Babinski sign
*   **A**bsent superficial reflexes
*   **S**uperactive (hyperactive) deep tendon reflexes
*   **T**one is increased (Hypertonia/Spasticity)
*   **I**ncreased clonus
*   **C**ontralateral paralysis (if the lesion is above the decussation)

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
