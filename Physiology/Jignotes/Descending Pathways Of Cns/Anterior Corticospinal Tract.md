---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1257
---
# Anterior Corticospinal Tract

The anterior corticospinal tract (also known as the ventral corticospinal tract) is a major descending motor pathway of the [[central nervous system]] (CNS). It constitutes approximately 20% of the fibers of the pyramidal tracts and belongs to the [[Descending Pathways#Medial System Pathways|medial system pathways]] that primarily control posture and gross movements.

#### 1. Origin
*   **Primary origins:** The fibers originate from the same cortical regions as the [[lateral corticospinal tract]].
    *   30% from the [[primary motor cortex]] (Brodmann area 4).
    *   30% from the premotor cortex and supplementary motor areas (Brodmann area 6).
    *   40% from the somatosensory cortex (Brodmann areas 3, 1, 2) lying posterior to the central sulcus.

#### 2. Course and Trajectory 
*   **Descent through the Brain:**
    *   Fibers descend from the cerebral cortex through the corona radiata.
    *   They pass through the posterior limb of the internal capsule (situated between the caudate nucleus and putamen).
    *   They travel downward through the cerebral peduncles of the midbrain and the longitudinal fascicles of the pons.
*   **At the Medulla:** 
    *   The fibers enter the medullary pyramids. 
    *   Unlike the 80% of fibers that decussate (cross over) to form the lateral corticospinal tract, the remaining **20% of fibers do NOT cross** in the lower medulla.
*   **In the Spinal Cord:**
    *   These uncrossed fibers descend ipsilaterally in the anterior funiculus (ventral white column) of the spinal cord.
    *   **Segmental Decussation:** Before terminating, the majority of these fibers eventually cross to the opposite side of the spinal cord (usually in the cervical or upper thoracic regions) via the anterior white commissure.

> [!warning] Diagram Alert
> Anatomical course of the anterior corticospinal tract descending uncrossed through the medulla, traveling through the anterior funiculus, and crossing at the segmental spinal level via the anterior white commissure to innervate medial motor neurons.

#### 3. Termination
*   The fibers terminate predominantly on interneurons located in the intermediate regions of the spinal cord gray matter.
*   These interneurons subsequently synapse on the medial group of motor neurons situated in the ventral horn of the spinal cord.
*   Some fibers may have bilateral terminations, projecting to both the ipsilateral and contralateral anterior motor neurons.

#### 4. Physiological Functions
*   **Target Musculature:** The medial group of motor neurons innervated by this tract controls the axial musculature (muscles of the trunk/back) and proximal limb muscles.
*   **Motor Control:**
    *   **Posture and Balance:** Highly involved in the regulation of posture and the stabilization of proximal joints to provide a solid background for fine motor movements.
    *   **Bilateral Postural Movements:** Concerned with executing bilateral postural movements dictated by the supplementary motor cortex.

#### 5. Clinical and Applied Physiology
*   **Upper Motor Neuron (UMN) Lesions:** Isolated lesions of the anterior corticospinal tract are extremely rare. Usually, damage involves the entire corticospinal tract (e.g., capsular stroke at the internal capsule), leading to UMN paralysis.
*   **Presentation:** Damage disrupts the descending inhibitory controls and normal motor commands, leading to:
    *   Spasticity and hypertonia (increased resistance to passive movement).
    *   Hyperreflexia (exaggerated deep tendon reflexes).
    *   Positive Babinski sign (dorsiflexion of the great toe and fanning of other toes).
    *   Weakness, though trunk and proximal muscle weakness may be less severe or partially compensated due to the bilateral nature of the medial motor system pathways.

---

**Mnemonic to Remember Descending Tract Targets:**
*   **"Anterior is Axial"** -> The **Anterior** corticospinal tract controls **Axial** (and proximal) muscles for posture.
*   **"Lateral is Limbs"** -> The **Lateral** corticospinal tract controls distal **Limb** muscles for fine, skilled movements.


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
