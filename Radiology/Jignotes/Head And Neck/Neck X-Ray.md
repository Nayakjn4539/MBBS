---
status: pending
tags: []
subject: Radiology
topic: Head And Neck
up: 155
---

# Normal Neck X-Ray
### 1. Essential Radiographic Views
A complete and standard radiographic evaluation of the normal neck and cervical spine (C-spine) requires a methodical approach. The normal cervical spine is structured much like a stacked column, presenting a natural posterior curvature known as **cervical lordosis**. To fully assess the bones, cartilage, and soft tissues, three primary views are routinely obtained:

*   **The Lateral View:** This is the single most important radiograph and must be evaluated first to rule out life-threatening instability. 
*   **The Frontal (AP) View:** Provides a stack-of-blocks perspective to ensure bilateral symmetry and spinous process alignment.
*   **The Open-Mouth (Odontoid) View:** Specifically evaluates the complex articulation between C1 (Atlas) and C2 (Axis).

***

### 2. The Lateral View: Step-by-Step Evaluation
When examining the lateral radiograph, a systematic approach prevents missed diagnoses.

**A. Verification of Adequate Imaging**
You must clearly visualize all 7 cervical vertebral bodies, from C1 down to the top of T1. If the seventh cervical vertebra (C7) is obscured by the shoulders, a **Swimmer's view** (a lateral view taken with one of the patient's arms raised) must be obtained to properly display the cervicothoracic junction.

**B. The Five Lines of Alignment**
Normal cervical vertebrae should stack in a smooth, continuous lordotic arc. You must trace five imaginary lines down the spine. Any step-deformity or discontinuity in these lines suggests a fracture, subluxation, or facet joint dislocation.

| Alignment Line | Anatomical Landmark | Clinical Significance |
| --- | --- | --- |
| **Anterior Vertebral Line** | Traces the anterior margins of the vertebral bodies along the anterior longitudinal ligament. | Disruption suggests anterior wedge fractures, teardrop fractures, or severe hyperextension injuries. |
| **Posterior Vertebral Line** | Traces the posterior margins of the vertebral bodies along the posterior longitudinal ligament. | **The most reliable line.** It directly borders the spinal cord and is least distorted by degenerative osteophytes (bone spurs). |
| **Spinolaminar Line** | Connects the anterior margins of the junction between the laminae and the spinous processes. | Defines the posterior margin of the spinal canal. Essential for distinguishing true subluxation from pediatric pseudosubluxation. |
| **Spinous Process Line** | Connects the posterior tips of the spinous processes. | Widening (fanning) of the space between these tips indicates hyperflexion sprain or posterior ligamentous disruption. |
| **Posterior Pillar Line** | Outlines the posterior margins of the articular pillars. | An abrupt variation or step-off in this line specifically indicates a rotational abnormality or facet dislocation. |

**C. The Atlantodental Interval (ADI)**
The ADI is the gap between the posterior aspect of the anterior arch of C1 (Atlas) and the anterior surface of the odontoid process (dens) of C2 (Axis) in the sagittal plane.
*   **Adults:** The distance must strictly remain **< 3 mm**. 
*   **Children:** The distance can be up to **5 mm** due to normal ligamentous laxity.
*   *Explanation:* If this distance is increased, it indicates a rupture of the transverse ligament or an odontoid fracture, resulting in severe atlantoaxial subluxation.

**D. Prevertebral Soft Tissue Evaluation**
Enlargement of the prevertebral soft tissue on the lateral view is often the first and only sign of underlying hematoma, soft tissue swelling, or subtle fracture.

*   **Mnemonic for Normal Limits:** ***The Rule of 7 and 21***
    *   At the **C3 level**, the soft tissue should be **<= 7 mm**.
    *   At the **C7 level**, the soft tissue should be **<= 21 mm** (some sources allow up to 22 mm for the retrotracheal space in adults).
    *   *Clinical Pearl:* Even if the numerical measurements are strictly normal, any focal bulge or convexity in the prevertebral soft tissue is highly suspicious for injury or hematoma.

***

### 3. The Frontal (AP) View
Because the mandible obscures the upper cervical vertebrae on a standard AP view, this film predominantly evaluates the lower cervical spine (C3-C7). 

*   **Alignment:** Ensure that the spinous processes fall in a perfectly straight midline vertical line. A sudden horizontal shift in a spinous process suggests a unilateral facet dislocation (the spinous process rotates away from the midline).
*   **Spacing:** Ensure the intervertebral disc spaces are equal and preserved.
*   **Masses:** Look for any large paravertebral soft tissue masses pushing the airway off the midline.

***

### 4. The Open-Mouth (Odontoid) View
This specialized AP projection is designed specifically to visualize the C1-C2 complex, which is hidden behind the teeth on a standard frontal X-ray.

*   **Key Finding:** The lateral edges of the lateral masses of C1 (Atlas) must be perfectly flush and aligned with the lateral edges of the articular masses of C2 (Axis).
*   **Explanation:** If the lateral masses of C1 are slipping outward (overhanging the edges of C2), it indicates a **Jefferson burst fracture** (a compressive axial load that breaks the bony ring of C1 in multiple places).
*   You must also carefully inspect the odontoid process itself for any transverse black radiolucent lines that would indicate a Type II odontoid fracture.

***

### 5. Essential Pediatric Variations
Children are not simply small adults. Their developing spines have unique features that perfectly mimic severe trauma to the untrained eye.

| Pediatric Variant | Radiological Presentation & Explanation |
| --- | --- |
| **Pseudosubluxation of C2 on C3** | Seen in up to 25% of children under 8 years old. Appears as if C2 is sliding forward over C3.<br><br>• *Verification:* Check the spinolaminar line. In pseudosubluxation, the spinolaminar line remains perfectly intact and straight, confirming it is physiological ligamentous laxity, not a fracture. |
| **Prominent Prevertebral Soft Tissues** | The retropharyngeal tissues may appear falsely thickened and the trachea may buckle anteriorly on a lateral X-ray.<br><br>• *Explanation:* This is a normal phenomenon in children under 2 years old during the expiratory phase of breathing due to laxity of the retropharyngeal tissues. |
| **High-Riding C1 Arch** | In about 20% of children under 8, more than half of the anterior arch of C1 projects above the tip of the dens.<br><br>• *Significance:* This is normal and should not be mistaken for vertical atlantoaxial dislocation. |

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
