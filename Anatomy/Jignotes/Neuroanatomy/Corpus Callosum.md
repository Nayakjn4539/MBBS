---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 945
---
# Corpus Callosum

The corpus callosum is the largest bundle of commissural fibres in the brain, consisting of a massive band of myelinated white matter that measures approximately 10 cm in length in humans. It occupies the central part of the medial aspect of the hemisphere and structurally interconnects corresponding cortical areas of the two cerebral hemispheres.

#### Functions
*   **Hemispheric Communication:** It acts as the primary conduit for transferring information between the right and left cerebral hemispheres.
*   **Cognitive Integration:** It is absolutely essential for coordinating activities of the two hemispheres, contributing to learned discrimination, shared sensory experiences, and memory consolidation.

> [!warning] Diagram Alert
> Sagittal section of the brain highlighting the medial surface of the cerebral hemisphere, prominently displaying the rostrum, genu, trunk, and splenium of the corpus callosum

#### Anatomical Parts
From anterior to posterior, the corpus callosum is divided into four distinct regions:

| Part | Anatomical Features & Topography | Cortical Connection |
| :--- | :--- | :--- |
| **Rostrum** | Directed downwards and backwards from the genu; ends by joining the lamina terminalis. | Orbital parts of the frontal lobes. |
| **Genu** | The anterior curved end; lies about 4 cm behind the frontal pole. | Frontal lobes. |
| **Trunk (Body)** | The main arching central segment; related inferiorly to the septum pellucidum and fornix. | Parietal lobes and Temporal lobes. |
| **Splenium** | The thick, rounded posterior extremity; overhangs the pineal gland and midbrain. | Occipital lobes. |

*Mnemonic to remember the parts of the Corpus Callosum from anterior to posterior:*
**R**eally **G**reat **B**rain **S**tructure 
(**R**ostrum, **G**enu, **B**ody, **S**plenium)

#### Associated Fibre Bundles
As the fibres of the corpus callosum radiate into the white matter of each hemisphere, they form specific tracts:
1.  **Forceps Minor:** Formed by the fibres of the genu curving anteriorly to interconnect the two frontal lobes.
2.  **Forceps major:** Formed by the fibres of the splenium curving posteriorly to interconnect the two occipital lobes.
3.  **Tapetum:** Formed by diverging fibres from the trunk and splenium. These fibres form the roof and lateral wall of the posterior horn, as well as the lateral wall of the inferior horn of the lateral ventricle.

#### Important Anatomical Relations
*   **Superiorly:** Covered by a thin layer of grey matter known as the indusium griseum and the medial/lateral longitudinal striae.
*   **Inferiorly:** The corpus callosum is intimately related to the septum pellucidum, the fornix, and the thalamus. 
*   **Ventricular Relations:** The trunk forms the roof of the central part (body) of the lateral ventricle, while the genu forms the anterior boundary and roof of the anterior horn. 

#### Clinical Anatomy
*   **Agenesis of the Corpus Callosum:** In some individuals, the corpus callosum occasionally fails to develop. Surprisingly, these patients may exhibit no obvious or definite neurologic signs and symptoms in everyday life.
*   **Corpus Callosotomy (Surgical Sectioning):** The corpus callosum may be intentionally severed during neurosurgery to prevent the spread of severe epileptic seizures from one hemisphere to the other.
*   **Disconnection (Split-Brain) Syndrome:** If the corpus callosum is destroyed by disease or sectioned surgically, the two hemispheres become isolated. Because language function is typically dominant in the left hemisphere, a patient holding an object in their left hand (with eyes closed) will send tactile sensory information only to the right hemisphere. Without the corpus callosum to transfer this information to the left-sided speech area, the patient will be physically unable to name or verbally describe the object.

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
