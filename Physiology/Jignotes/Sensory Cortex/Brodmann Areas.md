---
status: pending
tags: []
subject: Physiology
topic: Sensory Cortex
up: 1203
---

# Brodmann Areas

### **Brodmann Areas of the Sensory Cortex**

Brodmann areas refer to a cytoarchitectonic map of the cerebral cortex that divides it into 52 discrete regions based on their histological structure and cellular arrangements. Within the sensory system, specific Brodmann areas are dedicated to the reception, processing, and higher-order interpretation of incoming sensory information. 

> [!warning] Diagram Alert
> mapping of brodmann areas on the lateral and medial surfaces of the cerebral hemisphere

#### **[[Primary Somatosensory Cortex]] (SI)**
The Primary Somatosensory Cortex is located in the postcentral gyrus of the parietal lobe, immediately posterior to the central sulcus. It is responsible for the initial cortical processing of somatic sensations and encompasses **Brodmann areas 3, 1, and 2**. 

*   **Area 3**: This area is further subdivided functionally and histologically into two distinct zones:
    *   ***Area 3b***: Responds predominantly to **cutaneous stimulation** triggered by rapidly adapting [[mechanoreceptors]].
    *   ***Area 3a***: Responds predominantly to **deep stimulation**, specifically receiving proprioceptive input (muscle and joint data) from slowly adapting mechanoreceptors.
*   **Area 1**: Responds to both cutaneous and deep stimuli, but **cutaneous input** is the dominant signal.
*   **Area 2**: Responds primarily to **deep stimulation**, heavily dominated by proprioception.

*Mnemonic:* To remember the organization of the primary somatosensory cortex front-to-back: **"3 is split, 1 is skin, 2 is deep within!"** (Anterior to posterior sequence on the gyrus is 3a, 3b, 1, then 2).

#### **[[Somatosensory Association Cortex]]**
Located in the posterior parietal lobe directly behind the Primary Somatosensory Cortex, this region encompasses **Brodmann areas 5 and 7**.
*   **Function**: Acts as the higher somatosensory cortex. It is heavily involved in the perception, integration, and deciphering of deeper meanings from sensory signals (e.g., recognizing an object by touch, a process known as stereognosis).
*   **Inputs**: Receives massive projections from **SI** and **SII** (Secondary Somatosensory Area).
*   **Clinical Correlation**: Lesions in the right parietal lobe affecting these association areas can lead to **neglect syndrome**, a condition where the patient remains entirely unaware of the contralateral (left) side of their body or environment.

#### **Other Major Sensory Areas**
Sensory processing extends beyond general somatic sensation to include the special senses. The cortex allocates distinct Brodmann areas for these modalities:

| Sensory Modality | Cortical Region | Brodmann Areas | Key Functions |
| :--- | :--- | :--- | :--- |
| **[[Vision]]** | [[Primary visual cortex]] | Area 17 | Initial reception of visual stimuli; located mostly on the medial surface of the occipital lobe around the calcarine sulcus. |
| **Vision** | Visual association cortex | Area 18, Area 19 | Higher-order visual processing, form detection, and feature extraction. |
| **Audition** | [[Primary auditory cortex]] | Area 41, Area 42 | Initial reception of auditory stimuli; located on the superior temporal gyrus. |
| **Audition / Language** | Wernicke's area | Area 22 | Sensory speech area; crucial for the comprehension and recognition of spoken language. |
| **Language** | Angular gyrus | Area 39 | Subserves the perception and processing of written language (reading). |

> [!warning] Diagram Alert
> sensory homunculus showing topographic organization of body parts along the postcentral gyrus

#### **Topographic Organization: The [[Sensory Homunculus]]**
Within the Primary Somatosensory Cortex (Areas 3, 1, and 2), the body is mapped topographically to form the sensory homunculus. 
*   The cortical representation of each body part is proportional to its **sensory innervation density**, not its physical size. 
*   The **face**, **lips**, and **hands** (especially the digits) have massive cortical representations due to their role in highly skilled, sensitive tactile activities.
*   The map sequence places the lower extremity on the medial surface of the hemisphere, moving superiorly and laterally across the convexity to the trunk, upper extremity, hand, and finally the face at the most lateral, inferior position.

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
