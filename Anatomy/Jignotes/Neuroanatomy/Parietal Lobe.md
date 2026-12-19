---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 947
---
# Parietal Lobe

### Gross Anatomy and Boundaries
The parietal lobe is a major division of the cerebral hemisphere, located posterior to the frontal lobe and superior to the temporal lobe. 

**Boundaries:**
*   **Anteriorly:** Central sulcus (of Rolando), which separates it from the frontal lobe.
*   **Posteriorly:** The parieto-occipital sulcus and an imaginary line drawn from this sulcus down to the preoccipital notch.
*   **Inferiorly:** The posterior ramus of the lateral sulcus (Sylvian fissure) and an imaginary horizontal line extending posteriorly from it.

> [!warning] Diagram Alert
> lateral and medial views of the cerebral hemisphere highlighting the boundaries, sulci, and gyri of the parietal lobe

### Key Sulci and Gyri
The parietal lobe presents distinctly different anatomical landmarks on its superolateral and medial surfaces.

**Superolateral Surface:**
*   **Postcentral Sulcus:** Runs parallel and posterior to the central sulcus.
*   **Postcentral Gyrus:** Situated between the central and postcentral sulci.
*   **Intraparietal Sulcus:** Runs horizontally backwards from the middle of the postcentral sulcus, dividing the remainder of the parietal lobe into superior and inferior lobules.
*   **Superior Parietal Lobule:** Lies superior to the intraparietal sulcus.
*   **Inferior Parietal Lobule:** Lies inferior to the intraparietal sulcus and is subdivided into:
    *   *Supramarginal Gyrus:* Caps the upturned posterior end of the lateral sulcus.
    *   *Angular Gyrus:* Caps the upturned posterior end of the superior temporal sulcus.

**Medial Surface:**
*   **Paracentral Lobule (Posterior Part):** The medial continuation of the postcentral gyrus. It represents the lower limb and perineum, acting as the highest cortical center for micturition and defecation.
*   **Precuneus:** Bounded anteriorly by the marginal branch of the cingulate sulcus, posteriorly by the parieto-occipital sulcus, and inferiorly by the subparietal sulcus.

### Functional Cortical Areas 
The parietal lobe is primarily responsible for processing and integrating somatosensory information.

| Functional Area | Brodmann Area | Location | Core Functions |
| :--- | :--- | :--- | :--- |
| **[[Primary somatosensory area]]** | 3, 1, 2 | Postcentral gyrus and posterior part of the paracentral lobule. | Perception of exteroceptive (touch, pain, temperature) and proprioceptive impulses. The contralateral half of the body is represented inverted (upside down), except for the face. |
| **Somesthetic Association Area** | 5, 7 | Superior parietal lobule. | Integration of tactile and proprioceptive data; critical for the appreciation of form, size, and texture in three dimensions (stereognosis). |
| **Sensory Speech Area (Wernicke's)** | 39, 40 | Inferior parietal lobule (angular and supramarginal gyri) in the dominant hemisphere. | Reception and sensory integration of spoken and written language. |

### Blood Supply
*   **Superolateral Surface:** Predominantly supplied by cortical branches of the Middle cerebral artery.
*   **Medial Surface:** Supplied by cortical branches of the anterior cerebral artery (supplying the paracentral lobule and precuneus).

### Clinical Anatomy and Applied Concepts

**1. Lesions of the Primary Somatosensory Area (Areas 3, 1, 2)**
Destruction of the postcentral gyrus results in contralateral sensory deficits. Patients lose the appreciation of fine touch, tactile localization, and proprioception, though crude pain and temperature awareness may return due to thalamic processing. 

**2. Astereognosis (Tactile Agnosia)**
A lesion specifically involving the superior parietal lobule (Areas 5 and 7) leaves crude sensation intact but destroys the patient's ability to integrate these sensations. When the patient's eyes are closed, they are unable to recognize common objects (like a key or a coin) placed in their contralateral hand.

**3. Gerstmann syndrome**
A classic constellation of symptoms resulting from a localized lesion in the *dominant* (usually left) inferior parietal lobule (involving the angular gyrus). 
*Mnemonic to remember Gerstmann Syndrome features: **FALA*** 
*   **F**inger agnosia (inability to recognize one's own or others' fingers)
*   **A**graphia (inability to write)
*   **L**eft-Right disorientation (inability to distinguish right from left sides of the body)
*   **A**calculia (inability to perform simple mathematical calculations)

**4. Hemiasomatognosia (Contralateral Neglect Syndrome)**
Caused by an extensive lesion in the *non-dominant* (usually right) parietal lobe. Patients completely lose awareness of the contralateral (left) half of their body and their contralateral visual space. A patient may fail to wash, dress, or shave the left side of their body, and may deny that their left limbs belong to them. 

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
