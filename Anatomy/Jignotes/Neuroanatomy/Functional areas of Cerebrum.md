---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 943
---
### Functional Areas of the Cerebrum

The cerebral cortex is structurally and functionally divided into specific areas mapped primarily by Brodmann, and it is broadly categorized into motor, sensory, and association areas. The functional areas are distributed across the four lobes of the Cerebral hemisphere: the frontal, parietal, occipital, and temporal lobes. 

> [!warning] Diagram Alert
> Lateral and medial views of the cerebral hemisphere showing the functional areas of the frontal, parietal, temporal, and occipital lobes

#### **1. Frontal Lobe**
The frontal lobe primarily controls voluntary motor functions, speech production, conjugate eye movements, and higher cognitive functions like personality and judgement.

| Area Name | Area Number | Function | Clinical Anatomy |
| :--- | :--- | :--- | :--- |
| **Primary Motor Area** | 4 | Controls voluntary activities of the opposite half of the body. | Destructive lesions result in contralateral voluntary paralysis. Irritative lesions lead to focal convulsive movements known as Jacksonian fits (epilepsy). |
| **Premotor Area** | 6 | Controls gross and complex movements. Controls movements requiring sequential organization. | Lesions lead to apraxia and akinesia, which is the difficulty in performing skilled movements once learned. |
| **Frontal Eye Field** | 8 | Controls voluntary conjugate scanning movements of the eyes to the opposite side. | Lesions cause deviation of the eyes to the side of the lesion and an inability to turn the eyes to the opposite side. |
| **Motor Speech Area (Broca's Area)** | 44, 45 | Responsible for the motor control of speech. | Lesions in the dominant hemisphere result in expressive or Broca's aphasia (inability to produce speech despite intact vocal muscles). |
| **Prefrontal Area** | 9, 10, 11, 12 | Governs personality, emotional control, social behavior, initiative, and judgement. | Damage causes lack of initiation, antisocial behavior, impaired memory, and altered personality. |

#### **2. Parietal Lobe**
The parietal lobe is the primary receiving and integration center for general somatic sensations and is crucial for spatial awareness and language comprehension.

| Area Name | Area Number | Function | Clinical Anatomy |
| :--- | :--- | :--- | :--- |
| **Primary Sensory (Somesthetic) Area** | 3, 1, 2 | Perception of exteroceptive impulses (touch, pain, and temperature) and proprioceptive impulses from the opposite half of the body. | Lesions lead to a loss of appreciation of the sensory impulses received (e.g., loss of tactile localization and discrimination). |
| **Sensory Association Area** | 5, 7 | Responsible for stereognosis (the appreciation of form, size, and texture in three dimensions). | Lesions result in Astereognosis (inability to recognize objects by touch with closed eyes). |
| **Sensory Speech Area (Wernicke's Area)** | 39, 40 (often inclusive of 22) | Understanding and processing of spoken and written language (sensory speech). | Lesions result in sensory aphasia (fluent but unintelligible jargon) or alexia (inability to understand written speech). |

#### **3. Occipital Lobe**
The occipital lobe is entirely dedicated to the reception, perception, and interpretation of visual information.

| Area Name | Area Number | Function | Clinical Anatomy |
| :--- | :--- | :--- | :--- |
| **Visuosensory Area (Striate Area)** | 17 | Reception and perception of isolated visual impressions (color, size, form, motion, illumination). | Unilateral lesions cause contralateral Homonymous hemianopia with macular sparing. |
| **Visuopsychic Area (Parastriate & Peristriate)** | 18, 19 | Correlation of visual impulses with past memory, recognition of objects seen, and depth perception. | Lesions result in visual agnosia (inability to recognize seen objects despite intact vision). |

#### **4. Temporal Lobe**
The temporal lobe contains the auditory centers for hearing and the interpretation of sounds, and is also closely linked with the limbic system for memory.

| Area Name | Area Number | Function | Clinical Anatomy |
| :--- | :--- | :--- | :--- |
| **Auditosensory Area** | 41, 42 | Reception and perception of isolated auditory impressions of loudness, quality, and pitch. | Lesions result in impaired hearing (though rarely total deafness in one ear due to bilateral cortical projections). |
| **Auditopsychic Area** | 22 | Correlation of auditory impressions with past memory and identification/interpretation of the sounds heard. | Lesions result in auditory agnosia (inability to interpret the meaning of sounds). |

---

### **Mnemonic to Remember Lobe Functions**
* **F**rontal = **F**orward thinking & **F**luid movement (Motor, Personality, Broca's speech).
* **P**arietal = **P**erceiving the **P**hysical world (Somatosensory, Stereognosis).
* **O**ccipital = **O**bserving (Visual cortex).
* **T**emporal = **T**ones & **T**alk (Auditory cortex, Wernicke's area).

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
