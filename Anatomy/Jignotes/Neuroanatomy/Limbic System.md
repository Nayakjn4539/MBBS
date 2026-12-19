---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1010
---
# Limbic System

The **limbic system** is a functioning group of interconnected cortical and subcortical structures located primarily on the medial surface of the cerebral hemisphere. The Latin word *limbus* translates to "border," describing the ring-like rim these structures form around the diencephalon. It acts as the neurological substrate for emotions, basic drives, and memory consolidation.

#### Core Functions
**Mnemonic:** Remember **HOME** for the primary functions of the limbic system:
*   **H**omeostasis (via connections to the hypothalamus and autonomic nervous system)
*   **O**lfaction (incorporating smell into memory and emotion)
*   **M**emory (consolidation of recent memory into long-term memory)
*   **E**motions (mediating fear, rage, pleasure, and anxiety)

#### Anatomical Components

**1. Cortical Structures (Limbic Lobe)**
*   **Cingulate Gyrus**: Regulates emotional responses to pain, maternal bonding, and aggressive behavior. It acts as a major association center for limbic processing.
*   **Parahippocampal Gyrus**: Lies in the medial temporal lobe, terminating anteriorly in the hook-like uncus.
*   **Subcallosal Gyrus**: Located anterior and inferior to the rostrum of the corpus callosum. 
*   **[[Hippocampus]]**: A curved, sea-horse shaped elevation of gray matter extending throughout the floor of the inferior horn of the lateral ventricle. Its anterior end expands to form the pes hippocampi. 

**2. Subcortical Nuclei**
*   **Amygdaloid nucleus** (Amygdala): An almond-shaped complex situated anterosuperior to the tip of the inferior horn of the lateral ventricle. It is fused with the tail of the caudate nucleus. It has a larger basolateral group and a smaller corticomedial group. It plays a prime role in evoking fear, anxiety, and rage.
*   **Mammillary Bodies**: Paired spherical masses extending from the posterior hypothalamus.
*   **Anterior Nucleus of the Thalamus**: Serves as a major relay station for the limbic pathways.
*   **Septal Nuclei**: Located anterior to the lamina terminalis, involved in reward and pleasure pathways.

**3. Connecting Pathways**
*   **[[Fornix]]**: The primary efferent pathway of the hippocampus. The sequence of fibers is: *Alveus $\rightarrow$ Fimbria $\rightarrow$ Crus of Fornix $\rightarrow$ Body of Fornix $\rightarrow$ Columns of Fornix*. 
*   **Mammillothalamic Tract**: Connects the mammillary bodies to the anterior nucleus of the thalamus.
*   **Stria Terminalis**: The major efferent pathway connecting the amygdaloid nucleus to the septal area and hypothalamus. 

#### The [[Papez circuit]]
The Papez circuit is a closed neural loop interconnecting key limbic structures. It is primarily responsible for the consolidation of recent memory into permanent long-term memory and the physical expression of emotion. 

> [!warning] Diagram Alert
> Papez circuit flowchart showing the neural pathways for emotion and memory

| Origin | Connecting Pathway / Tract | Destination |
| :--- | :--- | :--- |
| Hippocampal formation | Fornix | Mammillary body |
| Mammillary body | Mammillothalamic tract | Anterior nucleus of thalamus |
| Anterior nucleus of thalamus | Thalamocortical fibers (Internal capsule) | Cingulate gyrus |
| Cingulate gyrus | Cingulum | Parahippocampal gyrus |
| Parahippocampal gyrus | Perforant pathway | Hippocampal formation |

#### Rhinencephalon (Olfactory Connections)
The olfactory system is intricately linked with the limbic system, explaining the powerful emotional responses and sexual behaviors driven by smell. 
*   **Lateral olfactory root**: Ends in the pyriform lobe (comprising the uncus, the anterior part of the parahippocampal gyrus, and the amygdaloid nucleus).
*   **Medial olfactory root**: Ends in the subcallosal (parolfactory) gyrus.

#### Clinical Anatomy

*   **Lesions of the Hippocampus**: Bilateral damage to the hippocampal-amygdala complex severely impairs the ability to store new information, resulting in **anterograde amnesia**. However, the patient's general intelligence and memories formed before the lesion remain intact.
*   **Klüver-Bucy Syndrome**: Caused by bilateral destruction of the anterior temporal lobes, obliterating the amygdaloid complex and hippocampus. It is characterized by:
    *   *Placidity*: Total loss of fear and anger.
    *   *Hypersexuality*: Heightened, indiscriminate sexual drive.
    *   *Hyperorality*: A strong tendency to examine all objects by mouth.
    *   *Visual Agnosia*: Inability to visually recognize previously familiar objects. 
*   **Temporal Lobe Epilepsy (Uncinate Fits)**: Irritative lesions or seizures originating in the lateral olfactory area (uncus) can cause olfactory hallucinations (usually disagreeable odors), often accompanied by involuntary chewing or lip-smacking movements.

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
