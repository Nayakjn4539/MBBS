---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1369
---

# Primary Motor Cortex

### Functional Anatomy and Location
The primary motor cortex (also designated as Brodmann's area 4) is located in the precentral gyrus of the frontal lobe, extending anteriorly to the central sulcus. It plays a paramount role in the execution of fine, discrete, and highly skilled voluntary movements. 

*   **Cytoarchitecture:** It is classified as an agranular cortex because it lacks a well-defined granular layer (Layer IV).
*   **Vertical Columns:** The neurons are functionally arranged in vertical columns, each a fraction of a millimeter in diameter and containing thousands of neurons. Each column functions as a discrete unit, usually stimulating a group of synergistic muscles or occasionally a single muscle.
*   **Betz Cells:** Layer V of the primary motor cortex contains giant pyramidal cells known as Betz cells. These massive neurons (>150 µm in diameter) give rise to the fastest conducting fibers in the corticospinal tract (transmitting at ~70 m/sec). Though there are about 34,000 Betz cell fibers in each tract, they account for only 3% of the total corticospinal fibers.

### Somatotopic Organization: The Motor Homunculus
The representation of different muscle groups within the primary motor cortex is highly organized topologically, classically mapped as the [[Motor Homonculus#Motor Homunculus|motor homunculus]]. 

> [!warning] Diagram Alert
> mapping of the motor homunculus along a coronal section of the precentral gyrus, showing the feet dipping into the longitudinal fissure and the face located laterally near the sylvian fissure

*   **Proportional Representation:** The cortical area devoted to a specific body part is strictly proportional to the skill, precision, and complexity of movement required, *not* to the muscle mass. 
*   **Location of Body Parts:**
    *   **Lower Extremities:** The feet and legs are represented at the top of the precentral gyrus and dip medially into the longitudinal fissure.
    *   **Trunk and Arms:** Moving laterally and inferiorly, the trunk, shoulder, arm, and hands are represented.
    *   **Face and Head:** The mouth, lips, face, and vocalization structures are located most laterally and inferiorly, near the sylvian fissure.
*   **Bilateral vs. Unilateral Control:** Most body parts have a unilateral, contralateral representation. However, the areas for the upper face are represented bilaterally.

> **Mnemonic:** 
> To remember the massive cortical representation in the homunculus, think **FAT FACE & FINGERS**. More than half of the entire primary motor cortex is devoted to the muscles of the hands/fingers and the muscles of speech/facial expression due to the extreme dexterity required.

### Neural Connections
The primary motor cortex integrates vast amounts of information and translates them into descending motor commands. 

#### Afferent Inputs
*   **Cortical Inputs:** Receives extensive inputs from the premotor cortex, [[supplementary motor area]], and the somatosensory cortex (especially the areas posterior to the central sulcus).
*   **Sensory Feedback:** Somatosensory signals rapidly return from the activated regions, originating in muscle spindles, Golgi tendon organs, and tactile receptors to guide and correct ongoing movements.

#### Efferent Outputs (Descending Pathways)
The output of the primary motor cortex is routed through several critical descending motor pathways:
| Descending Pathway | Origin & Course | Primary Function |
| :--- | :--- | :--- |
| **Corticospinal Tract (Pyramidal Tract)** | ~30% of fibers originate from the primary motor cortex. Fibers pass through the internal capsule, form the pyramids of the medulla, and cross over to the contralateral spinal cord. | Controls discrete, finely controlled voluntary movements, especially of distal limbs (hands and fingers). |
| **Corticorubral Tract** | Direct fibers project from the motor cortex to the red nucleus in the mesencephalon, proceeding as the [[rubrospinal tract]]. | An accessory pathway controlling distal limb muscles, functioning in close association with the [[cerebellum]]. |
| **[[Corticobulbar Tract]]** | Fibers projecting to cranial nerve nuclei in the brainstem. | Controls muscles of the face, head, and neck. |
| **Extrapyramidal Projections** | Sends fibers to the [[basal ganglia]] (e.g., putamen circuit), reticular formation, and pontine nuclei (projecting to the cerebellar hemispheres). | Involved in planning, timing, damping, and background postural adjustments. |

### Physiology of Motor Execution
When a specific area of the primary motor cortex is stimulated, it rarely causes the contraction of just a single muscle. Instead, it excites a highly coordinated **pattern** of separate muscles. 
*   **Force and Direction:** Motor cortex neurons encode the amount of contractile force required and the rate of change in force, rather than just the final joint position or displacement.
*   **Directional Tuning:** Many cells are broadly tuned, possessing a "preferred direction" of movement where they fire at maximum rates, but also contributing to movements in other directions.

### Clinical Aspects: Lesions and Upper Motor Neuron Syndrome
Damage to the primary motor cortex or its descending efferent fibers (e.g., due to an ischemic [[Stroke and Rheumatic Heart Disease|stroke]] or hemorrhage) leads to characteristic clinical findings:

1.  **Loss of Fine Motor Control:** Removal or destruction of the primary motor cortex (area pyramidalis) specifically abolishes the ability to execute finely controlled, discrete movements, particularly of the hands and fingers, although gross postural movements may remain if accessory pathways are intact.
2.  **Upper Motor Neuron Syndrome:** Interruption of the descending cortical efferent fibers (often at the internal capsule) classically results in contralateral [[hemiplegia]].
    *   **Initial Phase:** Muscles become weak and flaccid.
    *   **Later Phase:** Develops into spasticity, hypertonia (increased resistance to passive stretch), and hyperactive stretch reflexes.
    *   **Pathological Reflexes:** Appearance of a positive Babinski sign (dorsiflexion of the great toe and fanning of other toes) and reduction of superficial reflexes (e.g., abdominal reflexes). 
    *   *Note:* The severe spasticity seen in human strokes requires the concurrent interruption of non-pyramidal extrapyramidal pathways (like the reticulospinal tract) that normally inhibit lower brainstem motor nuclei.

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
