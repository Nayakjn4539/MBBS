---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 939
---
# Prosencephalon

# Prosencephalon (Forebrain)

## Embryological Development 
The central nervous system begins its development from the neural tube. As the cranial part of the neural tube enlarges, it forms three primary brain vesicles. The most rostral (anterior) of these primary brain vesicles is the prosencephalon, commonly known as the forebrain. 

During further embryogenesis, the prosencephalon undergoes secondary division to form two distinct secondary brain vesicles:
1.  **Telencephalon** (Endbrain)
2.  **[[Diencephalon]]** (Interbrain)

> [!warning] Diagram Alert
> Flowchart demonstrating the embryological development of the neural tube into the primary and secondary brain vesicles, specifically highlighting the prosencephalon branch

## Subdivisions and Major Derivatives

The prosencephalon differentiates into highly complex adult structures that govern intelligence, memory, sensory correlation, and autonomic functions. The table below summarizes the adult brain structures and the specific cavities derived from the prosencephalon.

| Primary Vesicle | Secondary Vesicle | Adult Brain Derivatives | Ventricular Cavity |
| :--- | :--- | :--- | :--- |
| **Prosencephalon** | Telencephalon | Cerebrum (Cerebral hemispheres), Basal nuclei (Corpus striatum) | Lateral ventricles |
| | Diencephalon | Thalamus, Hypothalamus, Epithalamus, Subthalamus, Metathalamus, Pars nervosa (Posterior pituitary), Optic stalk (Retina & Optic nerve) | Third ventricle |

### 1. Telencephalon
The telencephalon constitutes the enlarged, anterior portion of the prosencephalon. It undergoes massive expansion to form the largest part of the human brain.
*   **Cerebral Hemispheres:** Consists of the cerebral cortex (gray matter) and underlying white matter. The two hemispheres are incompletely separated by the longitudinal fissure and remain connected by the corpus callosum and anterior commissure.
*   **Basal Nuclei:** Deep gray matter masses, notably the corpus striatum (comprising the caudate nucleus and putamen), are derived from the telencephalic vesicle. 
*   **Olfactory System:** Portions of the olfactory pathways, including the olfactory bulb and tract, develop from this region.

### 2. Diencephalon
The diencephalon is the central core of the forebrain, largely hidden from the surface view by the expansive cerebral hemispheres. It acts as the major relay station and autonomic integration center. 
*   **Thalamus:** The largest part of the diencephalon, serving as the main relay station for sensory impulses traveling to the cerebral cortex.
*   **Hypothalamus:** Situated below the thalamus, it controls autonomic nervous system functions, endocrine regulation, and fundamental survival behaviors.
*   **Epithalamus:** Comprises the pineal gland (pineal body) and habenular nuclei.
*   **Metathalamus:** Consists of the medial and lateral geniculate bodies, which act as relay centers for auditory and visual pathways respectively.
*   **Subthalamus:** Located ventrolateral to the thalamus; it contains the subthalamic nucleus and is functionally closely tied to the basal ganglia for motor control.
*   **Optic Stalk:** The diencephalon gives rise to the optic stalk, which eventually forms the retina and the optic nerve (CN II).
*   **Pituitary Gland (Partial):** The pars nervosa (posterior lobe of the pituitary) develops as a downward extension from the diencephalon.

> **Mnemonic for Diencephalon Derivatives:**
> *To remember the parts of the Diencephalon, use the acronym **THE MS**:*
> * **T**halamus
> * **H**ypothalamus
> * **E**pithalamus
> * **M**etathalamus
> * **S**ubthalamus

## Ventricular System of the Prosencephalon
The primitive cavity within the neural tube persists and differentiates into specific fluid-filled spaces within the forebrain:
*   **Lateral ventricle:** As the telencephalon expands into two cerebral hemispheres, its cavity follows suit, forming paired C-shaped lateral ventricles (one in each hemisphere).
*   **[[Third ventricle]]:** The central cavity of the diencephalon remains as a midline, slit-like space called the third ventricle.
*   **Interventricular Foramen (of Monro):** This channel maintains the communication between the lateral ventricles of the telencephalon and the third ventricle of the diencephalon, allowing for the continuous circulation of cerebrospinal fluid.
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
