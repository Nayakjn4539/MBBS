---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1011
---
# Hippocampal Formation

The hippocampal formation is a complex, curved elevation of gray matter that serves as a vital component of the [[Limbic system]]. It plays a critical role in the consolidation of recent memory, learning, and the visceral responses accompanying emotions. 

#### Components of the Hippocampal Formation
The hippocampal formation is structurally composed of the following interconnected regions:
1. **Hippocampus Proper (Cornu Ammonis):** A curved, C-shaped structure that resembles a sea horse in coronal section. Its expanded anterior extremity is termed the *pes hippocampi*. It is histologically divided into four subfields: CA1, CA2, CA3, and CA4.
2. **Dentate Gyrus:** A narrow, notched (tooth-like) band of gray matter lying between the fimbria and the parahippocampal gyrus. The tail of the dentate gyrus corresponds to the *band of Giacomini*.
3. **Subicular Complex:** A transitional cortical zone that includes the subiculum, presubiculum, and parasubiculum.
4. **Parahippocampal Gyrus:** The cortical region continuous with the hippocampus, terminating anteriorly at the uncus.

#### Location and Gross Relations
* **Location:** It extends throughout the entire length of the floor of the inferior horn of the lateral ventricle.
* **Ventricular Surface:** The convex ventricular surface of the hippocampus is covered by ependyma. 
* **Posterior Extent:** The hippocampus proper terminates posteriorly beneath the splenium of the corpus callosum.

> [!warning] Diagram Alert
> A coronal section of the medial temporal lobe showing the floor of the inferior horn of the lateral ventricle, detailing the interlocking C-shapes of the Cornu Ammonis and Dentate Gyrus

#### Efferent White Matter Pathway
The major output tract of the hippocampus follows a highly structured anatomical route:
* **Alveus:** Beneath the ependyma lies a thin layer of white matter known as the alveus, consisting of nerve fibers that originate from the large pyramidal cells of the hippocampus.
* **Fimbria:** The fibers of the alveus converge medially to form a thickened bundle called the fimbria (fimbria fornicis).
* **[[Fornix]]:** As the fimbria travels posteriorly, it separates from the hippocampus beneath the splenium of the corpus callosum to become the crus of the fornix. The two crura converge in the midline to form the body of the fornix, which runs anteriorly in the roof of the third ventricle. The body splits into anterior and posterior columns at the interventricular foramen, with the posterior columns terminating primarily in the mammillary bodies.

#### Histological Organization
Unlike the standard 6-layered neocortex, the hippocampus proper consists of a phylogenetically older 3-layered archicortex.
* **Layers of the Cornu Ammonis:** From deep to superficial, these are the *stratum oriens*, *stratum pyramidale*, and *stratum lacunosum-moleculare/radiatum*. 
* **Neural Circuitry:** A prominent intrinsic connection involves the *Schaffer collaterals*, which are projections from the pyramidal cells of the CA3 and CA2 fields terminating on the dendrites of CA1. 
* **Neurotransmitters:** The formation utilizes diverse neurotransmitter receptors including Glutamate (AMPA, NMDA, kainate), GABA, Acetylcholine (muscarinic M1), Noradrenaline, and Serotonin.

#### The Papez Circuit
The hippocampal formation is the primary origin point for the [[Papez circuit]], an interconnected loop critical for transforming recent memory into long-term permanent memory. 

| Sequence | Structure in the Pathway | Function / Pathway Note |
| :--- | :--- | :--- |
| **1** | Hippocampus | Origin of the circuit; sends efferents via the alveus/fimbria. |
| **2** | Fornix | Main efferent tract; posterior columns pass behind the anterior commissure. |
| **3** | Mammillary Bodies | Receives fibers from the fornix (medial nucleus). |
| **4** | Mammillothalamic Tract | Connects mammillary bodies to the thalamus. |
| **5** | Anterior Thalamic Nucleus | Relays signals to the cingulate gyrus. |
| **6** | Cingulate Gyrus | Integrates signals and projects back via the cingulum. |
| **7** | Parahippocampal Gyrus | Completes the loop by projecting back into the hippocampus. |

> **Mnemonic for the Papez Circuit:** 
> **H**ome **F**or **M**ammals **M**akes **A** **C**ozy **P**lace
> (**H**ippocampus ➔ **F**ornix ➔ **M**ammillary bodies ➔ **M**ammillothalamic tract ➔ **A**nterior thalamic nucleus ➔ **C**ingulate gyrus ➔ **P**arahippocampal gyrus)

> [!warning] Diagram Alert
> A cyclic flowchart illustrating the structures of the Papez Circuit, starting at the hippocampus and looping back via the cingulum and parahippocampal gyrus

#### Clinical Anatomy
* **Anterograde Amnesia:** Lesions of the hippocampal-amygdala complex result in a profound inability to store new recent memories (loss of memory for recent events), though past memories and general intelligence remain intact.
* **Alzheimer's Disease:** The hippocampus and temporal lobe are particularly vulnerable to the degenerative changes of aging, which are markedly accelerated and pronounced in Alzheimer's disease.
* **Epileptogenic Focus:** The temporal lobe, and specifically the hippocampal formation, is a highly epileptogenic region. Temporal lobe seizures often present with an olfactory aura (an unpleasant odor) preceding generalized tonic-clonic convulsions and loss of consciousness.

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
