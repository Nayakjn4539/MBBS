---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 997
---

# Corpus Striatum

The corpus striatum is a prominent subcortical mass of grey matter situated at the base of each cerebral hemisphere, forming a vital component of the [[Basal ganglia]]. It is primarily responsible for the planning, integration, and subconscious execution of learned voluntary movements, and it is a major part of the Extrapyramidal system.

The corpus striatum derives its name (Latin for "striped body") from the striated appearance created by bands of grey matter that connect its two constituent nuclei across the white matter of the [[Internal capsule]]. 

> [!warning] Diagram Alert
> Transverse and coronal section of the brain showing the relations of the caudate nucleus, lentiform nucleus, and internal capsule

### Morphological and Functional Divisions

The corpus striatum is anatomically and phylogenetically divided into distinct components based on cellular architecture and functional pathways. 

| Anatomical Structure | Morphological Division | Functional / Phylogenetic Classification |
| :--- | :--- | :--- |
| **Caudate Nucleus** | Part of the Corpus Striatum | **Neostriatum** (Striatum) |
| **Putamen** | Lateral part of the Lentiform Nucleus | **Neostriatum** (Striatum) |
| **Globus Pallidus** | Medial part of the Lentiform Nucleus | **Paleostriatum** (Pallidum) |

*Mnemonic for Phylogenetic classification:* 
**N**ew **C**ats **P**urr -> **N**eostriatum = **C**audate + **P**utamen
**P**ale **G**hosts -> **P**aleostriatum = **G**lobus pallidus

---

### Anatomical Features of the Corpus Striatum

#### 1. Caudate Nucleus
The caudate nucleus is a highly curved, C-shaped or comma-shaped mass of grey matter that closely follows the curvature of the lateral ventricle and surrounds the thalamus and internal capsule. It is divided into three parts:
*   **Head:** Large and rounded; forms the floor of the anterior horn of the lateral ventricle and the medial wall of the anterior limb of the internal capsule. 
*   **Body:** Extends posteriorly, forming the floor of the central part (body) of the lateral ventricle. It lies medial to the posterior limb of the internal capsule.
*   **Tail:** A long, slender extension that curves downwards and forwards in the roof of the inferior horn of the lateral ventricle. It terminates anteriorly by joining the amygdaloid nucleus.

#### 2. Lentiform Nucleus
The lentiform nucleus is a wedge-shaped or biconvex mass of grey matter situated lateral to the internal capsule. It is divided by a thin vertical lamina of white matter into two distinct parts:
*   **Putamen:** The larger, outer, and darker portion of the nucleus. It is structurally similar to the caudate nucleus, consisting mainly of small cells.
*   **Globus Pallidus:** The smaller, inner, and paler portion (due to a high density of myelinated nerve fibers). It is composed primarily of large motor cells.

---

### Connections of the Corpus Striatum

The corpus striatum operates through complex neuronal circuits. The **neostriatum** (caudate and putamen) serves as the primary *receiving* (afferent) station, whereas the **paleostriatum** (globus pallidus) serves as the primary *output* (efferent) station.

#### Afferent Connections (Input)
| Target | Source | Pathway / Neurotransmitter |
| :--- | :--- | :--- |
| **Striatum** (Caudate & Putamen) | Cerebral Cortex | Corticostriate fibers (mainly from motor areas 4 and 6); predominantly uncrossed. |
| **Striatum** | Thalamus | Thalamostriate fibers (from medial, intralaminar, and midline nuclei). |
| **Striatum** | [[Substantia nigra]] | Nigrostriate fibers; **Dopamine** is the key inhibitory neurotransmitter. |
| **Globus Pallidus** | Striatum | Striatopallidal fibers; **GABA** is the primary inhibitory neurotransmitter. |

#### Efferent Connections (Output)
The main efferents leave from the **Globus Pallidus** to influence motor activity via the thalamus and brainstem. The efferent fibers form three prominent bundles:
1.  **Ansa lenticularis:** Loops ventrally under the internal capsule.
2.  **Fasciculus lenticularis:** Passes dorsally through the internal capsule.
3.  **Subthalamic fasciculus:** Passes from the middle part of the globus pallidus.

*These bundles eventually terminate in the:*
*   Thalamus and Hypothalamus
*   Subthalamic nucleus and Red nucleus
*   Olivary nucleus and Reticular nuclei

---

### Functions of the Corpus Striatum
*   **Subconscious Motor Control:** Along with the cerebellum and motor cortex, the corpus striatum integrates, plans, and programs purposeful, voluntary movements.
*   **Associated Movements:** It executes subconsciously learned patterns of movement and automatic associated movements (e.g., swinging of the arms while walking).
*   **Modulation of Muscle Tone:** It adjusts motor commands and harmonizes voluntary muscle tone without having a direct, uninterrupted pathway to lower motor neurons. 

---

### Clinical Anatomy 

Lesions in the corpus striatum or its interconnected pathways do not produce true paralysis (loss of power) but instead cause profound disturbances in muscle tone, posture, and the manifestation of abnormal involuntary movements.

*   **[[Parkinson's disease]] (Paralysis Agitans):** Caused by the degeneration of dopamine-secreting neurons in the substantia nigra, leading to dopamine depletion in the neostriatum. It typically presents with:
    *   *Lead-pipe or cogwheel rigidity* (hypertonicity).
    *   *Resting tremor* (pill-rolling movements of the hands).
    *   *Bradykinesia* (slow movements) and mask-like, expressionless face due to loss of automatic associated movements.
*   **Chorea:** Characterized by involuntary, rapid, jerky, and purposeless movements. Examples include Huntington's chorea (a fatal genetic disorder affecting the striatum) and Sydenham's chorea.
*   **Athetosis:** Manifests as spontaneous, slow, writhing, and twisting movements, particularly involving the distal segments of the limbs (hands and fingers).
*   **Hemiballismus:** Characterized by violent, flinging, uncoordinated movements of the axial and proximal limb muscles on one side of the body. It is typically caused by a vascular lesion (hemorrhage or occlusion) in the *contralateral* subthalamic nucleus. 

# Corpus Striatum # Neuroanatomy # Basal Nuclei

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
