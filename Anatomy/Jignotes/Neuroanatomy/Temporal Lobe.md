---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 949
---
# Temporal Lobe

### Gross Anatomy of the Temporal Lobe

The temporal lobe is a major division of the cerebral hemisphere, located below the lateral sulcus. It features three distinct surfaces with specific sulci and gyri that maximize the cortical surface area. The anterior end of the temporal lobe forms the temporal pole.

*   **Superolateral Surface:**
    *   *Sulci:* The superior and inferior temporal sulci run parallel to the lateral fissure.
    *   *Gyri:* These sulci divide the lateral surface into the superior, middle, and inferior temporal gyri. 
*   **Inferior and Medial Surfaces:**
    *   *Sulci:* Key sulci include the occipitotemporal sulcus, the collateral sulcus, and the rhinal sulcus. 
    *   *Gyri:* Prominent gyri include the parahippocampal gyrus, the uncus (the hook-shaped anterior end of the parahippocampal gyrus), and the medial and lateral occipitotemporal gyri.

### Internal Structures

The temporal lobe houses several vital deep structures involved in memory, emotion, and cerebrospinal fluid circulation:
1.  **Lateral ventricle:** The inferior horn of this cavity extends forward and inferiorly directly into the temporal lobe.
2.  **Amygdaloid body:** A nuclear mass located anterosuperior to the inferior horn of the lateral ventricle. It is functionally connected to the limbic system and the stria terminalis.
3.  **Hippocampus:** Located in the floor of the inferior horn of the lateral ventricle, playing a critical role in the storage of recent memories.

### Functional Areas of the Temporal Cortex

The cerebral cortex of the temporal lobe contains highly specialized functional regions, predominantly mapped according to Brodmann areas (BA).

| Functional Area | Brodmann Area (BA) | Anatomical Location | Function | Effect of Lesion |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Auditory Cortex (Auditosensory)** | 41, 42 | Posterior part of the superior temporal gyrus and anterior transverse temporal gyrus (Heschl's gyrus), | Reception and perception of isolated auditory impressions of loudness, quality, and pitch. | Impaired hearing (unilateral lesion does not cause complete deafness). |
| **Secondary Auditory Cortex (Auditopsychic)** | 22 | Rest of the superior temporal gyrus. | Correlation of auditory impressions with past memory and identification of sounds. | Auditory agnosia (inability to interpret sounds). |
| **Sensory Speech Area** | 22, 39, 40 (parts) | Posterior part of the superior temporal gyrus in the dominant hemisphere. | Comprehension and formulation of language. Contains **Wernicke's area**. | Sensory (Wernicke's) aphasia. |
| **Temporopolar Area** | 38 | Temporal pole. | Integration of emotion, memory, and high-level sensory processing. | Emotional and behavioral disturbances. |

### White Matter Connections

The white matter within the temporal lobe facilitates complex communication across different cortical and subcortical regions:
*   **Uncinate Fasciculus:** A short association fiber bundle that connects the motor speech area and orbital cortex of the frontal lobe directly to the temporal lobe.
*   **Inferior Longitudinal Fasciculus:** A long association fiber bundle that connects the occipital lobe to the temporal lobe.
*   **Auditory Radiation:** Projection fibers that relay auditory signals from the medial geniculate body of the thalamus directly to the primary auditory cortex (BA 41, 42).

### Blood Supply

The temporal lobe relies on a dual arterial supply corresponding to its surfaces:
*   **Superolateral Surface:** Supplied by cortical branches of the **Middle cerebral artery**.
*   **Inferior and Medial Surfaces:** Supplied largely by the posterior cerebral artery. 

### Clinical Anatomy & Pathology

*   **Sensory Aphasia (Wernicke's Aphasia):** A lesion involving the dominant superior temporal gyrus (often due to a middle cerebral artery stroke) produces jargon aphasia. The patient's speech is fluent but unintelligible, and they replace intended words with unintended ones (e.g., "paper" becomes "pater").
*   **Temporal Lobe Epilepsy (Uncinate Fits):** Lesions irritating the lateral olfactory area or uncus can trigger seizures known as uncinate fits. These are characterized by olfactory hallucinations (imaginary, highly disagreeable odors) often accompanied by involuntary movements of the lips and tongue.
*   **Memory Deficits:** Damage to the hippocampal-amygdala complex results in profound anterograde amnesia, which is the loss of memory for recent events, leaving general intelligence unaltered. 
*   **Neoplasms:** The temporal lobe can be affected by specific tumors such as the Ganglioglioma, which consists of a mixed population of neoplastic astrocytes and abnormal ganglion cells.

> [!warning] Diagram Alert
> Coronal section of the cerebral hemisphere highlighting the superior middle and inferior temporal gyri alongside the inferior horn of the lateral ventricle

> **Mnemonic to remember the major Temporal Lobe functions!**
> Think of the word **L-E-A-R-N**:
> **L**anguage comprehension (Wernicke's area)
> **E**motion (Amygdala)
> **A**udition (Primary and secondary auditory cortex)
> **R**ecent memory (Hippocampus)
> **N**ose / Olfaction (Uncus and olfactory areas)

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
