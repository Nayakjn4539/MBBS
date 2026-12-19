---
status: pending
tags: []
subject: Physiology
topic: Sensory Cortex
up: 1202
---

# Somatosensory Association Cortex

**Overview and Anatomical Location**
The somatosensory association cortex is a higher-order sensory processing region located in the posterior parietal lobe. It is responsible for the integration, processing, and perception of complex sensory information, allowing the brain to decipher the "deeper meanings" of sensory inputs. 

*   It is located immediately posterior to the [[primary somatosensory cortex]] (SI).
*   It corresponds specifically to **Brodmann area 5** and **Brodmann area 7**.
*   It also includes the supplementary sensory area, which is located on the medial wall of the parietal lobe.

> [!warning] Diagram Alert
> Diagram of the human cerebral cortex showing Brodmann's areas, specifically highlighting the parietal lobe with the primary sensory areas 1, 2, 3 and the adjacent somatosensory association areas 5 and 7

**Afferent Connections (Inputs)**
To successfully integrate multisensory information, the [[somatosensory association area]] receives diverse and complex inputs from several key regions of the [[central nervous system]]:
1.  **Somatosensory area I** (SI) and **Somatosensory area II** (SII).
2.  **Ventrobasal nuclei of the thalamus**.
3.  Other, non-specific areas of the **[[thalamus]]**.
4.  **Visual cortex**.
5.  **[[Cochlea|Auditory cortex]]**.

> **Mnemonic for Inputs to the Somatosensory Association Cortex:**
> **"V-A-S-T"**
> **V**isual cortex
> **A**uditory cortex
> **S**omatosensory cortices (SI & SII)
> **T**halamus (Ventrobasal complex and other nuclei)

**Physiological Functions**
*   **Multisensory Integration:** It combines highly specific somatosensory inputs with visual and auditory information to decipher the exact nature, shape, and spatial context of a given stimulus.
*   **Complex Perception:** Electrical stimulation of this area in an awake patient can evoke complex body sensations, such as the distinct feeling of holding a specific object (e.g., a ball or a knife), rather than just simple isolated touch.
*   **Spatial Context:** The right parietal lobe specifically is heavily involved in determining the spatial context of the body and its relation to the surrounding environment.

**Clinical Significance & Lesions**
Lesions to the somatosensory association cortex generally produce more subtle sensory deficits compared to the profound loss of sensation seen with damage to the primary somatosensory cortex. Because of cerebral dominance, the clinical symptoms depend heavily on whether the left or right hemisphere is damaged.

| Lesion Location | Associated Syndrome | Clinical Features |
| :--- | :--- | :--- |
| **Left Parietal Lobe** | **Gerstmann's syndrome** | Patient presents with an inability to name their own fingers (**finger agnosia**) and an inability to perform numerical calculations (**acalculia**). |
| **Right Parietal Lobe** | **Neglect syndrome (or Personal neglect syndrome)** | Patient is completely unaware of the left side of their body and objects/events on their left. They may only copy the right side of a drawing, avoid using their left arm, or even forget to wash the left side of their body. |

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
