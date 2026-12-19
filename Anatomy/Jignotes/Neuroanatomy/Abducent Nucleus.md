---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 962
---
# Abducent Nucleus

### Location and Topographical Anatomy
The **Abducent Nucleus** is a pure motor nucleus located in the brainstem. 
*   **Segmental Level:** It is situated in the lower part of the [[Pons]].
*   **Relation to Ventricular System:** It lies in the upper part of the floor of the fourth ventricle.
*   **Surface Landmark:** The nucleus is positioned directly beneath a surface elevation in the floor of the fourth ventricle known as the Facial colliculus. This elevation is formed by the motor fibers of the facial nerve (CN VII) winding around the posterior aspect of the abducent nucleus (forming the internal genu of the facial nerve) before exiting the brainstem.

> [!warning] Diagram Alert
> transverse section of the lower pons showing the abducent nucleus, the looping fibers of the facial nerve forming the facial colliculus, and the medial longitudinal fasciculus

### Functional Column
*   **General Somatic Efferent (GSE):** The abducent nucleus belongs to the GSE functional column, which supplies striated muscles derived from somatic myotomes (specifically, the pre-occipital somites for extraocular muscles).

### Anatomical Relations
*   **Medial/Ventromedial:** Closely related to the [[Medial longitudinal fasciculus]] (MLF), which connects it to other cranial nerve nuclei for the coordination of eye and head movements.
*   **Lateral:** The vestibular nuclei lie lateral to the abducent nucleus.
*   **Posterior (Dorsal):** Covered by the fibers of the facial nerve and the floor of the fourth ventricle.

### Afferent and Efferent Connections
| Connection Type | Source / Destination | Function / Pathway |
| :--- | :--- | :--- |
| **Afferent (Input)** | Contralateral Cerebral Cortex | Receives **only crossed** corticobulbar tracts for voluntary eye movements. |
| **Afferent (Input)** | Vestibular Nuclei & other cranial nuclei | Via the MLF to coordinate conjugated eye movements (e.g., vestibulo-ocular reflexes). |
| **Efferent (Output)** | Lateral rectus muscle | Axons pass ventrally through the pons to emerge at the ponto-medullary junction, innervating the lateral rectus for lateral deviation (abduction) of the eye. |

### Clinical Anatomy and Lesions
Lesions involving the abducent nucleus or its emerging fibers produce highly localizing neurological signs:

*   **Isolated Abducent Nerve Palsy:** 
    *   Results in the paralysis of the lateral rectus muscle.
    *   **Signs:** The affected eye turns medially (medial strabismus or squint) at rest due to the unopposed action of the medial rectus muscle.
    *   **Symptoms:** The patient experiences horizontal diplopia (double vision) and an inability to turn the affected eye laterally (abduction failure).
*   **Facial Colliculus Syndrome:** A lesion at the facial colliculus affects both the abducent nucleus and the looping fibers of the facial nerve.
    *   **Signs:** Ipsilateral lateral rectus palsy (failure of abduction) combined with ipsilateral lower motor neuron facial paralysis.
*   **Millard-Gubler Syndrome:** A vascular lesion in the lower pons involving the abducent nerve, facial nerve, and the descending corticospinal (pyramidal) tracts.
    *   **Signs:** Ipsilateral medial squint (VI nerve), ipsilateral facial paralysis (VII nerve), and contralateral hemiplegia (corticospinal tract).

> **Mnemonic for Cranial Nerves of the Eye:** 
> **LR6 SO4 Rest 3**
> *   **L**ateral **R**ectus is supplied by CN **6** (Abducent).
> *   **S**uperior **O**blique is supplied by CN **4** (Trochlear).
> *   The **Rest** of the extraocular muscles are supplied by CN **3** (Oculomotor).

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
