---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 998
---
# Caudate Nucleus

### Anatomical Features of the Caudate Nucleus

The caudate nucleus is a large, C-shaped or comma-shaped mass of gray matter that forms a crucial component of the [[basal ganglia]]. It is topographically and functionally associated with the extrapyramidal motor system, aiding in the planning and execution of subconscious movements. 

*   **Corpus Striatum & Neostriatum:** Together with the putamen (the lateral portion of the lentiform nucleus), the caudate nucleus forms the neostriatum, which is often simply referred to as the striatum. 
*   **Structural Connections:** The caudate nucleus is partially separated from the lentiform nucleus by the V-shaped [[internal capsule]]. However, strands of gray matter cross the anterior limb of the internal capsule to connect the head of the caudate nucleus to the putamen. This striated (striped) appearance gives this collective region the name "corpus striatum".

> [!warning] Diagram Alert
> sagittal and coronal views of the brain showing the c shaped caudate nucleus and its relationship with the lateral ventricle thalamus and internal capsule

### Gross Anatomy and Parts
The concavity of the C-shaped caudate nucleus wraps around the thalamus and the internal capsule. The nucleus is anatomically divided into three continuous segments: the head, the body, and the tail.

#### 1. Head of the Caudate Nucleus
*   The head is the large, rounded, and expanded anterior portion.
*   It forms the lateral wall of the anterior horn of the lateral ventricle.
*   It forms the medial boundary of the anterior limb of the internal capsule.
*   Inferiorly, the head is directly continuous with the putamen of the lentiform nucleus.

#### 2. Body of the Caudate Nucleus
*   The body is the middle, tapering segment that arches backwards.
*   It forms the floor of the central part (or body) of the lateral ventricle.
*   It is situated medial to the posterior limb of the internal capsule.
*   The body is separated from the underlying thalamus by a groove that contains the stria terminalis and the thalamostriate vein.
*   Superiorly, the body is closely related to the fronto-occipital bundle and the corpus callosum.

#### 3. Tail of the Caudate Nucleus
*   The tail is the narrowest, most distal segment that curves downward and forward into the temporal lobe.
*   It forms the roof of the inferior horn of the lateral ventricle.
*   The tail courses anteriorly and ultimately terminates by joining the amygdaloid nucleus (amygdala), which is a key structure of the limbic system.

### Summary of Regional Relations

| Segment | Relation to Lateral Ventricle | Relation to Internal Capsule | Additional Anatomical Relations |
| :--- | :--- | :--- | :--- |
| **Head** | Lateral wall of the anterior horn. | Medial wall of the anterior limb. | Fuses inferiorly with the putamen. |
| **Body** | Floor of the central part. | Medial to the posterior limb. | Separated from the thalamus by the stria terminalis and thalamostriate vein. |
| **Tail** | Roof of the inferior horn. | - | Merges anteriorly into the amygdaloid body. |

### Clinical Anatomy

*   **Huntington's Disease:** This is an autosomal dominant condition in which the striatal neurons (specifically within the caudate nucleus and putamen) undergo progressive degeneration. This loss of neurons in the cerebral cortex and striatum leads to choreiform (jerky, involuntary) movements and progressive dementia. 
*   **[[Parkinson's disease]]:** Also known as Paralysis Agitans, this disease is characterized by a loss of dopaminergic input from the substantia nigra to the caudate nucleus and putamen via the nigrostriatal pathway. This results in resting tremors, lead-pipe rigidity, and akinesia (paucity of movement). 

> **Mnemonic:** 
> To remember the components of the Striatum, think: **C**ats **P**refer **S**almon!
> **C**audate + **P**utamen = **S**triatum 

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
