---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 946
---
# Frontal Lobe

### Gross Anatomy of the Frontal Lobe
The frontal lobe is the largest lobe of the cerebral hemisphere, located in the anterior cranial fossa. It extends from the frontal pole to the central sulcus posteriorly and is bounded inferiorly by the lateral sulcus. 

> [!warning] Diagram Alert
> Superolateral, medial and inferior surfaces of the frontal lobe showing major sulci and gyri

#### Superolateral Surface
*   **Central sulcus:** Forms the posterior boundary of the frontal lobe.
*   **Precentral sulcus:** Runs parallel and anterior to the central sulcus.
*   **[[Primary motor cortex]] (Precentral gyrus):** Located between the central and precentral sulci. 
*   **Superior and inferior frontal sulci:** Divide the remaining anterior portion into the **superior**, **middle**, and **inferior frontal gyri**.
*   **Inferior frontal gyrus subdivisions:** The anterior and ascending rami of the lateral sulcus divide the inferior frontal gyrus into three parts:
    1.  *Pars orbitalis* (below the anterior ramus)
    2.  *Pars triangularis* (between the anterior and ascending rami)
    3.  *Pars opercularis* (between the ascending and posterior rami)

#### Medial Surface
*   **Medial frontal gyrus:** The medial continuation of the superior frontal gyrus.
*   **Paracentral lobule (anterior part):** The medial continuation of the precentral gyrus, responsible for motor control of the contralateral lower limb and perineum (highest center for micturition and defecation).

#### Inferior (Orbital) Surface
*   **Olfactory sulcus:** A straight anteroposterior sulcus that lodges the olfactory bulb and tract.
*   **Gyrus rectus:** The medial-most gyrus, situated medial to the olfactory sulcus.
*   **Orbital gyri:** An H-shaped orbital sulcus divides the remaining inferior surface into anterior, posterior, medial, and lateral orbital gyri.

---

### Functional Cortical Areas of the Frontal Lobe

The frontal lobe houses critical motor and cognitive centers characterized predominantly by agranular cortex (abundance of pyramidal cells and absence of granular layers). 

> [!warning] Diagram Alert
> Functional cortical areas of the frontal lobe including the primary motor cortex, premotor area, frontal eye field, and Broca's area

| Functional Area | Brodmann's Area (BA) | Location | Primary Function |
| :--- | :--- | :--- | :--- |
| **Primary Motor Area** | 4 | Precentral gyrus and anterior paracentral lobule | Controls voluntary skilled movements of the opposite half of the body. Contains giant pyramidal cells of Betz. |
| **Premotor Area** | 6 | Anterior to the precentral gyrus | Stores programs of past motor activity and controls complex, sequential movements. |
| **Supplementary Motor Area** | 6 (medial) | Medial surface, anterior to paracentral lobule | Bilateral movement control and postural stabilization. |
| **Frontal Eye Field** | 8 | Posterior part of the middle frontal gyrus | Controls voluntary conjugate movements of the eyes to the opposite side. |
| **Broca's area** | 44, 45 | Pars triangularis and pars opercularis of inferior frontal gyrus (dominant hemisphere) | Expressive motor speech (translates thoughts into articulated speech). |
| **Prefrontal Cortex** | 9, 10, 11, 12 | Extensive area anterior to motor areas | Regulation of personality, emotional control, social behavior, initiative, and judgment. |

*Note: The motor homunculus in the primary motor area is represented upside down, with the head and face located inferiorly near the lateral sulcus, the upper limb in the middle, and the lower limb and perineum draped over the medial surface (paracentral lobule).*

---

### Arterial Supply of the Frontal Lobe

The frontal lobe is heavily vascularized by two main arteries:

1.  **Middle cerebral artery (MCA):** 
    *   Supplies the majority of the superolateral surface of the frontal lobe.
    *   Vascularizes the motor areas for the head, neck, trunk, and upper limbs.
    *   Supplies Broca's motor speech area.
2.  **Anterior cerebral artery (ACA):**
    *   Supplies the medial surface of the frontal lobe, the frontal pole, and the superomedial margin.
    *   Vascularizes the paracentral lobule (motor control for the contralateral lower limb and perineum).

---

### Clinical Anatomy and Lesions

Damage to specific areas of the frontal lobe produces distinct localizing neurological signs:

*   **Primary Motor Cortex Lesions (Area 4):**
    *   Contralateral spastic hemiplegia (upper motor neuron lesion).
    *   Jacksonian epileptic fits (focal seizures marching along the homunculus).
    *   *Vascular note:* MCA stroke affects the contralateral upper limb and face; ACA stroke affects the contralateral lower limb.
*   **Premotor Area Lesions (Area 6):**
    *   Apraxia (inability to perform skilled, learned movements despite having normal muscle strength).
*   **Frontal Eye Field Lesions (Area 8):**
    *   Destructive lesions cause the eyes to deviate *towards* the side of the lesion (inability to look voluntarily to the contralateral side).
*   **Broca's Area Lesions (Areas 44, 45):**
    *   Broca's Aphasia (Expressive or non-fluent aphasia). The patient can understand spoken and written language but has severe difficulty articulating speech. Speech is slow, labored, and telegraphic.
*   **Prefrontal Cortex Lesions:**
    *   Frontal lobe syndrome.
    *   Severe personality changes, loss of emotional control, apathy, lack of initiative.
    *   Antisocial behavior, poor judgment, and loss of working memory.
    *   Incontinence of micturition (due to loss of social inhibition and paracentral lobule connections).

---

### Mnemonic for Frontal Lobe Functions

**"M-I-N-D"**
*   **M**otor control (Primary, premotor, and supplementary motor areas)
*   **I**nitiative and Impulses (Prefrontal cortex controls personality and drive)
*   **N**aming and Narration (Broca's area for expressive speech)
*   **D**eviation of eyes (Frontal eye field controls contralateral conjugate gaze)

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
