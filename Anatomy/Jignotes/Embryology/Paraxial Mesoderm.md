---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 170
---
# Paraxial Mesoderm

### Paraxial Mesoderm: Origin and Organization

The [[intraembryonic mesoderm]] is formed from the proliferation of cells in the [[primitive streak]] and undergoes subdivision into three distinct longitudinal columns: the paraxial mesoderm, the [[intermediate mesoderm]], and the [[lateral plate mesoderm]]. 

The paraxial mesoderm extends as a thickened, longitudinal column lying immediately on either side of the developing [[notochord]] and the [[neural tube]]. As development progresses, this continuous column of tissue undergoes cranial-to-caudal segmentation, separating into two distinct morphological categories: somitomeres and somites.

> [!warning] Diagram Alert
> Transverse section of the trilaminar embryonic disc showing the neural tube, notochord, and the medial-to-lateral arrangement of the paraxial, intermediate, and lateral plate mesoderm

### Cranial Segmentation: Somitomeres

In the preotic (cranial) region, the paraxial mesoderm remains relatively unsegmented and forms rounded structures known as somitomeres. 
*   **Quantity:** There are exactly seven pairs of somitomeres in the head region.
*   **Derivatives:** They contribute to the mesoderm and striated muscles of the head and jaw. Alongside migrating [[neural crest cells]], they also contribute to the formation of the chondrocranium (the base of the skull) and the membranous neurocranium.

### Caudal Segmentation: Somites

Caudal to the developing otic vesicle (postotic part), the paraxial mesoderm undergoes distinct and complete segmentation to form cubical bodies termed somites. 
*   **Timeline:** They appear sequentially from cranial to caudal between the 20th and 30th day of development, marking the somite period.
*   **Quantity:** Ultimately, approximately 44 pairs of somites are formed: 4 occipital, 8 cervical, 12 thoracic, 5 lumbar, 5 sacral, and 8–10 coccygeal pairs.
*   **Occipital Somites:** The first four somites give rise to the muscles of the tongue.

### Subdivisions of a Somite

Each somite differentiates into three distinct components, each destined to form highly specific structural frameworks of the body:

#### 1. Sclerotome (Ventromedial portion)
The cells of the sclerotome lose their epithelial arrangement, convert into loose [[mesenchyme]], and migrate medially to surround the neural tube and the notochord. 
*   **Derivatives:** They form the axial skeleton, primarily giving rise to the vertebral column and the [[ribs]].
*   **Resegmentation:** To allow mobility of the spine, the sclerotome undergoes a process of resegmentation. The caudal half of one sclerotome fuses with the cranial half of the subjacent sclerotome to form a single vertebra. This intersegmental position allows muscles to effectively span across the joints between vertebrae. 
*   **Intervertebral Discs:** The condensed mesenchymal region between the fused segments, known as the perichordal disc, develops into the [[intervertebral disc]].

#### 2. Myotome (Intermediate portion)
The myotome gives rise to the striated muscles of the body. It is further functionally subdivided into two masses:
*   **Epaxial muscles (Dorsal Mass):** Supplied by the posterior rami of spinal nerves. These cells form the erector spinae group, acting as the extensors of the vertebral column.
*   **Hypaxial muscles (Ventral Mass):** Supplied by the ventral rami of spinal nerves. They migrate ventrolaterally to form the flexors of the vertebral column, the muscles of thorax (intercostals), the anterior abdominal wall muscles, and the musculature of the limbs.

#### 3. [[Dermatome]] (Lateral portion)
The cells of the dermatome migrate outward to line the deep surface of the overlying ectoderm.
*   **Derivatives:** They exclusively form the [[dermis]] of the skin and the subcutaneous tissue covering the dorsal aspects (back) of the body. *(Note: the dermis of the limbs and ventral body wall is derived from the somatic lateral plate mesoderm)*.

### Summary of Paraxial Mesoderm Derivatives

| Embryonic Origin | Region | Derivatives |
| :--- | :--- | :--- |
| **Somitomeres** | Cranial | Muscles of the head and jaw, base of the skull (with neural crest cells) |
| **Sclerotome** | Trunk | Axial skeleton (vertebral column, ribs) |
| **Myotome** | Trunk | Striated muscles (epaxial muscles, hypaxial muscles, limb muscles) |
| **Dermatome** | Trunk | Dermis and subcutaneous tissue of the back |

> **Mnemonic for Somite Derivatives:**
> **S**omites **M**ake **S**keleton, **D**ermis, & **M**uscles! 
> (**S**clerotome = **S**keleton; **D**ermatome = **D**ermis; **M**yotome = **M**uscles)

### Clinical Correlation

*   **Spina Bifida:** A developmental defect of the axial skeleton resulting from the failure of the mesenchymal sclerotome halves to properly migrate and fuse dorsally in the midline. This leaves a gap in the neural arch. It ranges in severity from spina bifida occulta (a hidden bony defect) to meningomyelocele (protrusion of meninges and spinal cord).
*   **Hemivertebra / Scoliosis:** Occurs when a sclerotome on one side fails to develop or properly fuse during resegmentation, leaving an incomplete vertebra that wedges the spine laterally, precipitating congenital scoliosis.

---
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
