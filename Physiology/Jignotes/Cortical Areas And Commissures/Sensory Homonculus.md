---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1368
---

# Sensory Homonculus

### Sensory Homunculus

The [[sensory homunculus]] is a highly specialized topographical map of the body represented within the cerebral cortex. It illustrates how different anatomical regions are spatially organized in the brain for the processing of somatic sensations. 

#### Anatomical Location
*   **Gyrus & Lobe:** The sensory homunculus is located primarily in the postcentral gyrus of the parietal lobe.
*   **Brodmann's Areas:** It corresponds to the [[primary somatosensory cortex]] (often abbreviated as SI), which includes Brodmann's areas 3, 1, and 2.
*   **Sensory Input:** It receives afferent sensory information primarily from the contralateral side of the body. Third-order neurons from the [[thalamus]] relay this information to the somatosensory cortex.

#### Topographical Organization (The Inverted Map)
The body is mapped in an inverted sequence along the convexity of the postcentral gyrus.
*   **Medial/Superior Region:** Dips into the longitudinal fissure and represents the legs, feet, and toes.
*   **Intermediate Region:** Represents the trunk, neck, shoulders, arms, and hands.
*   **Lateral/Inferior Region:** Extends down toward the lateral sulcus (Sylvian fissure) and represents the head, face, lips, jaw, and [[tongue]].

> [!warning] Diagram Alert
> Coronal section of the postcentral gyrus demonstrating the sensory homunculus map highlighting the inverted body orientation and the disproportionately large representation of the hands and lips

#### Proportional Representation (Cortical Magnification)
The visual depiction of the sensory homunculus appears grossly distorted compared to actual human proportions. 
*   **Principle of Representation:** The size of the cortical receiving area for a specific body part is strictly proportional to the **density of sensory receptors** and the functional importance of that area, rather than its physical size or muscle mass.
*   **High Receptor Density:** The hands (especially the digits and thumb) and the face (especially the lips) have a massive cortical footprint. This massive representation reflects their critical roles in highly skilled, discriminatory tactile activities and speech.
*   **Low Receptor Density:** Conversely, the trunk and back possess very small cortical receiving areas because they require far less precision in sensory discrimination.

#### Comparison: Sensory vs. Motor Homunculus
| Feature | Sensory Homunculus | Motor Homunculus |
| :--- | :--- | :--- |
| **Location** | postcentral gyrus (parietal lobe) | precentral gyrus (frontal lobe) |
| **Function** | Processes somatosensory input (touch, pain, temperature) | Controls discrete voluntary muscle movements |
| **Distortion** | Massive hands and lips for tactile acuity | Massive hands and muscles of speech for fine motor control |

#### Clinical Significance
Understanding the topographical layout of the sensory homunculus is critical for localizing cortical lesions, such as those caused by an [[Focal Cerebral Ischemia|ischemic stroke]] or a brain tumor.

*   **Medial Lesions:** A lesion affecting the medial aspect of the somatosensory cortex (e.g., an infarct in the territory of the anterior cerebral artery) will result in sensory deficits predominantly in the contralateral leg and foot.
*   **Lateral Lesions:** A lesion affecting the lateral aspect of the cortex (e.g., an infarct in the territory of the middle cerebral artery) will manifest as sensory deficits primarily in the contralateral face, arm, and hand.

**Mnemonic:** 
To easily remember the progression of the homunculus from the medial fissure down the lateral convexity, use the acronym **HAL**:
*   **H**alf (lower half of the body/legs dangle inside the medial fissure)
*   **A**rms (drape over the top and upper sides)
*   **L**ips/Face (rest at the bottom lateral edge)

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
