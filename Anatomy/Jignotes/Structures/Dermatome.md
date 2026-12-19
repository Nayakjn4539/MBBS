---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 41
---

# Dermatome

### Embryological Definition of a Dermatome
In embryology, a dermatome is a distinct lateral subdivision of a somite, which is a segmented block of tissue derived from the [[paraxial mesoderm]]. 
*   During early development, each somite differentiates into three parts: the sclerotome (which forms the vertebral column and [[ribs]]), the myotome (which forms striated muscles), and the dermatome.
*   The dermatome gives rise to the [[dermis]] of the [[skin]] and the underlying subcutaneous tissue. 
*   *Recent Advances:* It was traditionally thought that the dermatome formed the dermis everywhere. However, recent evidence clarifies that the somitic contribution from the epithelial plate is limited to the dermis overlying the epaxial muscles of the back. The dermis of the limbs and the ventral body wall actually develops from the somatopleuric mesenchyme of the [[lateral plate mesoderm]]. 

### Neurological Definition of a Dermatome
In clinical neuroanatomy, a dermatome is defined as the specific area of skin supplied by a single spinal segment through a pair of right and left spinal nerves, utilizing both their dorsal and ventral rami.

> [!warning] Diagram Alert
> map of the human body illustrating the anterior and posterior dermatomal distribution across the trunk and upper and lower limbs

#### Embryological Basis of Neurological Dermatomes
*   **Segmentation:** The early human embryo exhibits regular body segmentation, with each segment supplied by its corresponding segmental nerve.
*   **Trunk Distribution:** In the trunk, dermatomes maintain a predictable, uniform pattern, extending continuously from the posterior median line to the anterior median line.
*   **Limb Distribution:** The limb buds arise in the region of the body wall supplied by the lateral branches of anterior primary rami. As the limbs elongate and rotate during development, the dermatomes migrate irregularly, disturbing the original uniform pattern. 

#### Dermatomal Overlap and Axial Lines
*   **Sensory Overlap:** There is considerable structural overlap between adjacent dermatomes. Because of this overlapping, the destruction of a single spinal nerve usually does not result in complete anesthesia of the associated skin area.
*   **Axial Lines:** While adjacent dermatomes overlap significantly, the overlap across axial lines (the lines where discontinuous dermatomes meet due to limb bud growth) is minimal. 

### Clinically Important Dermatomal Landmarks
Testing dermatomes is crucial for evaluating neurological deficits. 

| Spinal Segment | Area of Skin Supplied |
| :--- | :--- |
| **C4** | Shoulder tip. |
| **C5** | Lateral aspect of the arm. |
| **C6** | Lateral aspect of the forearm and thumb. |
| **C4 & T2 Junction** | Meet exactly at the sternal angle. |
| **T1** | Chest, [[axilla]], and upper lateral part of the medial arm. |
| **T10** | Level of the [[umbilicus]]. |
| **L1** | Inguinal region. |
| **S1-S3** | Posterior aspect of the leg and perineal region. |

> **Mnemonic for Key Dermatomes:**
> *   **C4** is at the **Shoulder Door**.
> *   **T4** is at the **Teat** (Nipple).
> *   **T10** is at the **Belly bu-TEN** (umbilicus).
> *   **L1** is where the **Legs Begun** ([[inguinal ligament]]).

### Clinical Significance
*   **Spinal Cord Lesions:** Mapping sensory loss to specific dermatomes allows a clinician to accurately localize the exact spinal segment affected by trauma, tumor compression, or a prolapsed intervertebral disc. For example, a fracture dislocation of a thoracic vertebra will present with anesthesia in the dermatomes strictly below the level of the injury. 
*   **Herpes Zoster (Shingles):** This is a viral infection of the posterior root ganglia (or [[sensory ganglia]] of cranial nerves). The virus produces an acute inflammation along the sensory neurons of a specific spinal segment, leading to a painful, vesicular skin eruption that strictly follows the unilateral path of a single dermatome (e.g., along the 5th intercostal space).
*   **Radiculopathy:** Compression of a nerve root (such as the posterior root of a thoracic spinal nerve by a carcinomatous deposit) produces localized hyperesthesia, hyperalgesia, or shooting pain along its specific dermatome.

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
