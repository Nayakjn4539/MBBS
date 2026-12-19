---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1374
---

# Somatosensory Association Area

### Location and Definition
The Somatosensory Association Area is a higher-order sensory processing region located in the parietal lobe of the cerebral cortex. It lies immediately posterior to the [[Primary Somatosensory Cortex]] (also known as SI or Somatosensory Area I).
*   **Brodmann's Areas:** It corresponds anatomically to **Brodmann's area 5** and **Brodmann's area 7**.
*   **Gross Anatomy:** Situated in the [[posterior parietal cortex]], behind the postcentral gyrus.

> [!warning] Diagram Alert
> Lateral view of the human cerebral cortex highlighting the posterior parietal lobe, specifically mapping out Brodmann's areas 5 and 7 behind the postcentral gyrus

### Inputs to the Somatosensory Association Area
To effectively decipher and integrate complex sensory meanings, the Somatosensory Association Area receives a wide convergence of nerve signals from multiple regions of the [[central nervous system]]. 

| Source of Input | Type of Information Provided |
| :--- | :--- |
| **Somatosensory Area I (SI)** | Detailed tactile and proprioceptive data (basic touch, pressure, position). |
| **Ventrobasal nuclei of the thalamus** | Relay of ascending sensory tracts directly from the periphery. |
| **Other thalamic nuclei** | Generalized sensory arousal and associative signals. |
| **Visual cortex** | Visual spatial cues to integrate what is felt with what is seen. |
| **[[Cochlea\|Auditory cortex]]** | Auditory cues to combine sound processing with spatial awareness. |

> **Mnemonic:** 
> To remember the inputs to the Somatosensory Association Area, think of **"STT-AV"** (Sensory Things Take Awesome Vision!):
> **S**omatosensory Area I
> **T**halamus (Ventrobasal nuclei)
> **T**halamus (Other areas)
> **A**uditory cortex
> **V**isual cortex

### Physiological Functions
The core role of the Somatosensory Association Area is the **integration and interpretation** of sensory information. It acts as a higher-level processing center that:
*   **Deciphers Deeper Meanings:** It combines information arriving from multiple points in the [[primary somatosensory area]] to decipher the meaning of the sensory input.
*   **Complex Object Recognition:** It allows a person to recognize complex objects, their forms, and textures (e.g., feeling a key or a coin in the pocket without looking at it).
*   **Spatial Context and Body Image:** It integrates visual, auditory, and somatosensory inputs to build a cohesive internal map of the body and its relationship to the surrounding spatial environment.
*   **Motor Preparation:** By sending projections to the frontal lobe and motor cortex, it aids in the planning and execution of voluntary motor activity based on current spatial and sensory context.

*Note: Electrical stimulation of this area in an awake person rarely causes a simple tactile sensation; instead, it causes a complex body sensation or the "feeling" of interacting with a whole object (like holding a ball)*.

### Applied Physiology and Clinical Correlates

Damage to the Somatosensory Association Area (due to [[Stroke and Rheumatic Heart Disease|stroke]], brain tumor, or [[traumatic brain injury]]) results in specific and fascinating neurological deficits, largely depending on which hemisphere is affected.

#### 1. Amorphosynthesis (Personal Neglect Syndrome)
When the posterior parietal cortex (especially on the right, non-dominant hemisphere) is removed or damaged, the patient loses the ability to recognize complex objects and forms felt on the opposite side of the body. 
*   **Hemispatial Neglect**: The patient becomes completely oblivious to the contralateral side of their own body. They may forget to wash the left side of their face, dress the left side of their body, or eat food on the left side of their plate.
*   **Visual-Spatial Impairment**: When asked to draw a clock or a house, they will only draw the right half and entirely ignore the left half.

#### 2. Astereognosis (Tactile Agnosia)
*   **Definition:** The inability to identify familiar objects by touch alone, despite having intact basic touch and pressure sensation. 
*   **Pathophysiology:** The primary sensory pathways are intact (the patient knows they are touching *something*), but the association cortex cannot synthesize the size, shape, and texture into a recognized concept.

#### 3. Gerstmann's Syndrome
If the lesion is highly localized to the **left** (dominant) parietal lobe (specifically affecting the parietal association cortex near the angular gyrus), it can result in Gerstmann's syndrome. 
*   **Classic Tetrad of Symptoms:**
    1.  **Agraphia** (inability to write)
    2.  **Acalculia** (inability to perform mathematical calculations)
    3.  **Finger agnosia** (inability to name or distinguish individual fingers)
    4.  **Left-right disorientation** (inability to tell left from right)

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
