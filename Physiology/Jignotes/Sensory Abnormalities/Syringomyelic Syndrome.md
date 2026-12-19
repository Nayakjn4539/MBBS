---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1212
---

# Syringomyelic Syndrome

*Please note: While the provided sources mention [[syringomyelia]] as a cause of autonomic neuropathy and reference [[dissociated anesthesia]] as a key sensory abnormality, the detailed pathophysiology and specific clinical features of this syndrome described below are drawn from outside medical knowledge to provide a complete, exam-ready response. You may want to independently verify this external information.*

### Syringomyelic Syndrome

**Definition and Overview**
Syringomyelic syndrome (also known as syringomyelia) is a chronic, progressive neurological disorder. It is characterized by the development of a fluid-filled cavity, known as a syrinx, within the central region of the spinal cord. Over time, the cyst expands and elongates, compressing and damaging adjacent neural tissue, leading to a highly characteristic pattern of neurological deficits. 

> [!warning] Diagram Alert
> cross section of the spinal cord showing a central syrinx expanding and compressing the decussating fibers of the anterior white commissure and spinothalamic tracts

### Pathophysiology
*   **Syrinx Formation**: The condition is most commonly associated with an [[Hydrocephalus|Arnold-Chiari malformation]], spinal trauma, or spinal tumors. The fluid-filled cyst typically begins in the cervical region of the spinal cord.
*   **Compression of the Anterior White Commissure**: As the syrinx expands centrally, it first compresses the crossing fibers of the spinothalamic tract at the anterior white commissure.
*   **Preservation of the Dorsal Columns**: Because the cyst starts centrally and expands outward, the posteriorly located dorsal column-medial lemniscus pathway remains completely unaffected in the early and intermediate stages of the disease.

### Classic Clinical Findings

#### 1. Dissociated Anesthesia
This is the hallmark sensory finding in syringomyelic syndrome, which is frequently tested in medical examinations. It is defined as the selective loss of some sensory modalities with the preservation of others.
*   **Lost Modalities**: Pain sensation and temperature sensation are bilaterally lost due to the destruction of the decussating spinothalamic fibers.
*   **Preserved Modalities**: Fine touch, proprioception, and vibratory sense are preserved because the dorsal columns remain intact.
*   **Distribution**: This typically produces a characteristic "cape-like" or "shawl-like" distribution of sensory loss over the shoulders, arms, and upper back.

#### 2. Motor Deficits
As the syrinx expands laterally and anteriorly, it compresses other tracts and nuclei, causing distinct motor problems:
*   **Lower Motor Neuron Lesions**: Anterior expansion compresses the anterior horn cells, causing flaccid paralysis, [[Remodeling of Muscle#Muscle Atrophy|muscle atrophy]], and fasciculations at the level of the lesion (typically in the hands and upper extremities).
*   **Upper Motor Neuron Lesions**: Further lateral expansion can compress the [[lateral corticospinal tract]], leading to spastic paralysis, hyperreflexia, and a positive Babinski sign below the level of the lesion (affecting the lower extremities).

#### 3. Autonomic Neuropathy
Syringomyelia can damage descending autonomic pathways or the intermediolateral cell column, leading to varying signs of autonomic neuropathy. 
*   This may present as impaired sweating, trophic skin changes, or [[Horner's Syndrome|Horner syndrome]] (if the ciliospinal center of Budge at C8-T2 is compressed, causing [[ptosis]], miosis, and [[anhidrosis]]).

### Summary of Spinal Tract Involvement

| Tract / Structure | Normal Function | Status in Early Syringomyelia | Resulting Clinical Deficit |
| :--- | :--- | :--- | :--- |
| **Anterior White Commissure** | Decussation of spinothalamic tract | **Destroyed** | Bilateral loss of pain & temperature |
| **Dorsal Columns** | Proprioception, vibratory sense, fine touch | **Preserved** | None (Dissociated anesthesia) |
| **Anterior Horn Cells** | Lower motor neuron innervation | Compressed late | Upper limb weakness and atrophy |
| **Corticospinal Tract** | Upper motor neuron innervation | Compressed late | Lower limb spasticity and hyperreflexia |

### Medical Mnemonic

To easily remember the progression and features of syringomyelia, think of the word **CAPE**:
*   **C** - **C**entral cord expansion (the syrinx starts in the center).
*   **A** - **A**nterior white commissure is compressed first.
*   **P** - **P**ain and temperature loss (Dissociated anesthesia).
*   **E** - **E**xtremities (Upper) show a "cape-like" distribution of symptoms.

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
