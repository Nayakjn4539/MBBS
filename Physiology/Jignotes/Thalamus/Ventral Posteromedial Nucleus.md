---
status: pending
tags: []
subject: Physiology
topic: Thalamus
up: 1195
---


# Ventral Posteromedial Nucleus (VPM)

The Ventral Posteromedial Nucleus (VPM) is a specific sensory relay nucleus located within the thalamus. It plays a critical role in processing and relaying both general somatic sensations from the face and specialized gustatory sensations (taste) to the cerebral cortex.

### Anatomical Connections and Pathways

The VPM nucleus receives distinct sensory inputs from the head, face, and oral cavity, acting as the primary thalamic relay for the [[trigeminal system]] and the gustatory pathway. 

#### 1. Somatosensory Pathway (Face and Head)
*   **Modality:** Fine touch, proprioception, pain, and temperature from the face, teeth, oral cavities, nasal cavities, and cranial meninges. 
*   **Afferent Input:** [[Primary afferent fibers]] from the [[trigeminal nerve]] synapse in various brainstem nuclei (such as the main sensory nucleus and the descending nucleus of the trigeminal nerve). These fibers then project to the VPM.
*   **Role in Pain:** The spinothalamic relay in the VPM contributes to the sensory-discriminative aspects of pain for the facial and head regions.

#### 2. Gustatory Pathway (Taste)
*   **Modality:** Taste sensations (sweet, salt, sour, bitter, umami).
*   **Afferent Input:** All taste fibers (carrying signals from the facial, glossopharyngeal, and vagus nerves) synapse in the posterior brainstem at the nuclei of the tractus solitarius (NTS). 
*   **Relay:** Second-order neurons from the NTS project to a small, specific medial sub-region of the VPM, known as the parvocellular part, or VPMpc. This area lies slightly medial to the thalamic terminations for facial tactile signals.

### Efferent Projections
From the VPM, third-order neurons send their axons to specific cortical areas:
*   **For Somatic Sensation:** Projections travel to the face region of the [[primary somatosensory cortex]] (located in the postcentral gyrus) mapped out topographically on the [[sensory homunculus]].
*   **For Taste:** Third-order neurons transmit signals to the lower tip of the postcentral gyrus in the parietal cerebral cortex (curling deep into the sylvian fissure) and into the adjacent opercular insular area (the primary [[gustatory cortex]]). 

> [!warning] Diagram Alert
> Schematic flowchart showing the separate trigeminal (face/head sensation) and gustatory (taste) afferent pathways converging on the VPM nucleus of the thalamus and projecting to their respective areas in the postcentral gyrus

### Functional Organization

*   **Somatotopic Organization:** The VPM is highly organized somatotopically and contains internal inhibitory circuits. 
*   **Multiple Maps:** Instead of a single map, the VPM contains multiple somatotopic maps, with a distinct map dedicated to each somatosensory submodality.
*   **Parallel Processing:** The parallel flow of sensory information from the periphery through the VPM ensures that sensory modalities remain distinct before being relayed to the cerebral cortex.

### Summary Table: VPM Relay Functions

| Sensory Modality | Origin of Afferent Signals | Thalamic Target | Cortical Destination |
| :--- | :--- | :--- | :--- |
| **Facial Touch/Proprioception** | Trigeminal nuclei (Main sensory) | VPM (Main portion) | Face area of postcentral gyrus (SI) |
| **Facial Pain/Temperature** | Trigeminal nuclei (Descending) | VPM (Main portion) | Face area of postcentral gyrus (SI) |
| **Gustation (Taste)** | Nuclei of the tractus solitarius | VPMpc (Parvocellular) | Lower tip of postcentral gyrus & opercular insular area |

### Mnemonic
To easily remember the functions of the **VPM**:
**VPM** stands for **V**ery **P**retty **M**akeup and **M**eals!
*   **M**akeup goes on the **Face** (Trigeminal somatosensory relay for the face/head).
*   **M**eals bring **Taste** (Gustatory relay from the NTS).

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
