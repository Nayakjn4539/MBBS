---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 996
---
# Basal Ganglia

### Anatomical Overview
The basal nuclei (ganglia) are large, subcortical, intracerebral masses of gray matter situated deep within the white matter of each cerebral hemisphere. They form an essential part of the extrapyramidal motor system. 

Functionally, the basal ganglia are intimately related to the subthalamic nuclei of the diencephalon, the [[substantia nigra]], and the red nucleus of the midbrain, although these latter structures are anatomically distinct.

### Terminology and Classifications
The terminology of the basal ganglia can be confusing due to varying anatomical and functional groupings. 

| Neurologic Structure | Anatomical Components |
| :--- | :--- |
| **[[Corpus striatum]]** | Caudate nucleus + Lentiform nucleus |
| **Lentiform Nucleus** | Putamen + Globus pallidus |
| **Neostriatum (Striatum)** | Caudate nucleus + Putamen |
| **Paleostriatum (Pallidum)** | Globus pallidus |
| **Amygdaloid Body** | Amygdaloid nucleus |

**Mnemonic for Lentiform Nucleus:** 
Remember **LPG** gas: **L**entiform = **P**utamen + **G**lobus pallidus.

### Major Anatomical Components

#### 1. Caudate Nucleus
The caudate nucleus is a large, C-shaped mass of gray matter that closely associates with the lateral ventricle.
*   **Head:** Large, rounded anterior portion. It lies medial to the anterior limb of the [[internal capsule]] and forms the floor of the anterior horn of the lateral ventricle.
*   **Body:** Long and narrow. It arches backward and forms the floor of the central part (body) of the lateral ventricle.
*   **Tail:** Slender, tapering posterior part. It curves downward and forward to lie in the roof of the inferior horn of the lateral ventricle. It terminates anteriorly at the amygdaloid body.

#### 2. Lentiform Nucleus
A wedge-shaped or lens-shaped mass of gray matter situated lateral to the internal capsule. The internal capsule separates it medially from the caudate nucleus and thalamus. 
*   **Putamen:** The larger, darker, lateral portion.
*   **Globus Pallidus:** The smaller, lighter, medial portion (pallidum).

#### 3. Claustrum
A thin, saucer-shaped sheet of gray matter located lateral to the putamen. It is separated from the lentiform nucleus by a layer of white matter known as the external capsule, and it lies deep to the insular cortex. Its exact function remains largely unknown.

#### 4. Amygdaloid Nucleus (Body)
An almond-shaped mass of gray matter situated in the temporal lobe, close to the uncus and the anterior end of the tail of the caudate nucleus. Though anatomically grouped with the basal ganglia, functionally it is a vital part of the limbic system, governing emotions and environmental responses.

> [!warning] Diagram Alert
> Horizontal section of the cerebrum showing the relative positions of the caudate nucleus, lentiform nucleus, internal capsule, thalamus, and claustrum

### Functional Connections and Pathways
The basal ganglia do not have direct input or output connections with the spinal cord. Instead, they control muscular movements indirectly by influencing the cerebral cortex via complex feedback loops. 
*   **Direct Pathway:** Stimulates and facilitates movement.
*   **Indirect Pathway:** Inhibits movement.
*   **Nigrostriatal Pathway:** Axons from the substantia nigra project to the putamen and caudate nucleus, releasing **dopamine** (which can be either excitatory or inhibitory depending on the receptor).
*   **Striatopallidal Fibers:** Project from the corpus striatum to the globus pallidus, primarily using **GABA** as an inhibitory neurotransmitter.

### Functions of the Basal Ganglia
*   **Motor Control:** Integration, planning, and programming of purposeful, voluntary movements (transforming abstract thoughts into action).
*   **Skill Execution:** Assists in the regulation and learning of motor skills, such as writing, drawing, and precise eye movements.
*   **Tone and Posture:** Modulates and controls background muscle tone and posture.

### Clinical Anatomy (Applied Aspects)
Lesions in the basal ganglia or its associated pathways do not typically cause true paralysis. Instead, they produce abnormal, involuntary movements, alterations in muscle tone (usually rigidity), and postural disturbances.

| Clinical Condition | Pathological Basis | Key Clinical Features |
| :--- | :--- | :--- |
| **[[Parkinson's disease]]** (Paralysis Agitans) | Degeneration of the dopaminergic neurons in the substantia nigra, leading to loss of input to the corpus striatum. | Resting (pill-rolling) tremors, lead-pipe or cogwheel rigidity, bradykinesia/akinesia, mask-like expressionless face, and a shuffling gait. |
| **Huntington's Chorea** | Inherited degeneration of the inhibitory GABAergic pathway between the corpus striatum and substantia nigra. | Rapid, jerky, involuntary movements (chorea) accompanied by progressive severe mental deterioration and personality changes. |
| **Athetosis** | Lesion involving the putamen or corpus striatum. | Spontaneous, slow, writhing (snake-like) movements, typically affecting the hands, arms, neck, and face. |
| **Hemiballismus** | Destructive lesion (e.g., vascular hemorrhage or occlusion) of the contralateral subthalamic nucleus. | Sudden, violent, and ballistic uncoordinated movements of the axial and proximal limb muscles on one side of the body. |
| **Wilson's Disease** | Autosomal recessive disorder of abnormal copper metabolism. | Copper deposition in the lentiform nucleus causing wing-beat tremors; deposition in the liver (cirrhosis) and cornea (Kayser-Fleischer rings). |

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
