---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1000
---

# Corpus Striatum 1

# Corpus Striatum

The corpus striatum is a large, subcortical, intracerebral mass of gray matter situated at the base of the forebrain. It is the major component of the [[Basal ganglia]] and plays an essential role in the extrapyramidal motor system, functioning in the planning and modulation of movement.

It derives its name ("striped body") from the striated appearance created by bands of gray matter connecting its two main parts across the white matter of the anterior limb of the [[internal capsule]]. 

### Anatomical Subdivisions
Based on phylogenetic and functional characteristics, the corpus striatum is divided into distinct nuclear masses:

1. **Neostriatum (Striatum):** Composed of the **Caudate nucleus** and the **Putamen**. It represents the newer phylogenetic part and serves as the major receiving area (afferent center) of the corpus striatum. 
2. **Paleostriatum (Pallidum):** Composed of the **Globus pallidus**. It is the older phylogenetic part and serves as the primary efferent (output) center. 

> [!warning] Diagram Alert
> Horizontal section of the cerebrum showing the relations of the caudate nucleus, lentiform nucleus, thalamus, and internal capsule

---

### Caudate Nucleus
The caudate nucleus is a large, C-shaped or comma-shaped mass of gray matter that closely follows the curvature of the lateral ventricle and wraps around the thalamus and internal capsule. It is structurally divided into three parts:

*   **Head:** 
    *   Forms the floor and lateral wall of the anterior horn of the lateral ventricle.
    *   Situated medial to the anterior limb of the internal capsule.
    *   Anteriorly and inferiorly, it is continuous with the putamen. 
*   **Body:**
    *   Forms the floor of the central part (body) of the lateral ventricle. 
    *   Lies medial to the posterior limb of the internal capsule.
    *   Separated from the thalamus by the stria terminalis and the thalamostriate vein.
*   **Tail:**
    *   Long, slender extension that curves downward and forward in the roof of the inferior horn of the lateral ventricle.
    *   Terminates anteriorly by fusing with the amygdaloid body (amygdala).

### Lentiform Nucleus
The lentiform nucleus is a biconvex, wedge-shaped or lens-shaped mass of gray matter situated lateral to the internal capsule. It is separated from the insular cortex laterally by the external capsule, claustrum, and extreme capsule. A thin vertical lamina of white matter divides it into two segments:

*   **Putamen:** The larger, darker, and more lateral portion. It shares a common histological structure and function with the caudate nucleus (containing small cells). 
*   **Globus Pallidus:** The smaller, paler, and more medial portion. It is rich in myelinated fibers (giving it a pale appearance) and contains large motor cells. It is further subdivided into external (lateral) and internal (medial) segments. 

---

### Connections of the Corpus Striatum
The corpus striatum receives extensive afferent input, integrates the information, and sends efferent projections to influence motor pathways. It *does not* send direct descending fibers to the spinal cord; instead, it modifies muscle activity via the cerebral cortex and brainstem.

#### Table: Afferent and Efferent Connections
| Nucleus | Afferent Connections (Inputs) | Efferent Connections (Outputs) |
| :--- | :--- | :--- |
| **Striatum (Caudate & Putamen)** | **Corticostriate fibers:** From widespread areas of the cerebral cortex (mostly excitatory/glutamate).<br>**Thalamostriate fibers:** From intralaminar and medial thalamic nuclei.<br>**Nigrostriate fibers:** From the [[substantia nigra]] (dopaminergic, modulates striatal activity). | **Striatopallidal fibers:** To the globus pallidus (inhibitory, GABAergic).<br>**Striatonigral fibers:** To the substantia nigra. |
| **Globus Pallidus (Pallidum)** | **Striatopallidal fibers:** Main input from the caudate and putamen.<br>Also receives minor inputs from the subthalamic nucleus and substantia nigra. | **Ansa lenticularis:** Loops ventrally under the internal capsule.<br>**Fasciculus lenticularis:** Pierces the internal capsule dorsally.<br>**Subthalamic fasciculus:** To the subthalamic nucleus.<br>*(These tracts terminate mainly in the ventral anterior (VA) and ventral lateral (VL) nuclei of the thalamus, red nucleus, and reticular formation).* |

---

### Functions of the Corpus Striatum
*   **Voluntary Movement Control:** Integrates sensory and motor information to subconsciously assist the cerebral cortex in planning, programming, and executing learned patterns of movement.
*   **Muscle Tone:** Modulates resting muscle tone to allow smooth, coordinated motions.
*   **Automatic Associated Movements:** Controls subconscious accessory movements, such as the natural swinging of the arms during walking.
*   **Action Smoothing:** Ensures smooth transition of motor activity from proximal to distal muscle groups by inhibiting unwanted or unnecessary movements.

---

### Clinical Anatomy
Lesions of the corpus striatum do not produce direct paralysis (which is an upper/lower motor neuron sign). Instead, they result in extrapyramidal syndromes characterized by abnormal involuntary movements, posture, and muscle tone. 

1. **Parkinsonism (Paralysis Agitans):**
    *   *Pathology:* Progressive degeneration of the dopaminergic nigrostriate neurons from the pars compacta of the substantia nigra to the corpus striatum. 
    *   *Features:* Lead-pipe or cogwheel rigidity (hypertonia), resting (pill-rolling) tremors, bradykinesia (paucity of movement), mask-like expressionless face, and shuffling gait with a loss of automatic associated movements.
2. **Chorea:**
    *   *Pathology:* Often involves lesions of the neostriatum (e.g., Huntington's disease involves atrophy of the caudate nucleus and putamen).
    *   *Features:* Brief, rapid, jerky, and purposeless involuntary movements (like a "dance"), often affecting the limbs and face. 
3. **Athetosis:**
    *   *Pathology:* Lesions typically involving the putamen and globus pallidus.
    *   *Features:* Slow, continuous, writhing, and twisting involuntary movements, most prominent in the distal segments of the limbs (hands and fingers). 

---

### Mnemonic
To remember the components of the Striatum and their relationships:
**C**ops **P**atrol the **N**eostriatum, while the **G**lobe is **P**ale!
*   **C**audate + **P**utamen = **N**eostriatum
*   **G**lobus **P**allidus = **Pale**ostriatum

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
