---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 197
---

# Development of Vertebral Column

### Embryological Origins of the Vertebral Column

The Vertebral column is a segmented axial structure derived primarily from the [[Paraxial mesoderm]]. During the 3rd to 4th week of intrauterine life, the Paraxial mesoderm segments into cubical blocks known as Somites. 

Each somite differentiates into three components:
*   **[[Dermatome]]**: Forms the dermis of the skin.
*   **Myotome**: Forms the skeletal musculature.
*   **Sclerotome**: The ventromedial portion of the somite that differentiates into loose mesenchyme, forming the skeletal elements of the Vertebral column and [[Ribs]].

### Stages of Vertebral Development

The development of the Vertebral column occurs in three overlapping phases: the mesenchymal (blastemal) stage, the cartilaginous stage, and the bony (ossification) stage.

#### 1. Mesenchymal (Blastemal) Stage (4th to 5th week)
During this stage, mesenchymal cells from the Sclerotome migrate in three primary directions:
1.  **Medially**: To surround the [[Notochord]] and form the Vertebral centrum (body).
2.  **Dorsally**: To surround the [[Neural tube]] and form the Neural arch (pedicles and laminae).
3.  **Ventrolaterally**: To form the Costal processes (which develop into ribs in the thoracic region and transverse processes elsewhere).

**The Process of Resegmentation:**
*   This is the hallmark of vertebral development. Each Sclerotome is divided by an intrasegmental boundary called von Ebner's fissure into a loosely packed cranial half and a densely packed caudal half.
*   The **caudal half** of one sclerotome fuses with the **cranial half** of the immediate underlying (subsequent) sclerotome to form a single Vertebral centrum.
*   Because of this resegmentation, the developing vertebrae become **intersegmental** in position, allowing the associated Myotome to bridge the intervertebral joints and effectively move the spine.

*Mnemonic for Resegmentation:*
**C**razy **C**ats **C**atch **M**ice 
**C**audal half of upper sclerotome + **C**ranial half of lower sclerotome = **C**entrum of a **M**ature vertebra.

> [!warning] Diagram Alert
> schematic representation of somite resegmentation forming the vertebral body and intervertebral disc

#### 2. Cartilaginous Stage (6th week)
The mesenchymal models of the vertebrae undergo chondrification. 
*   Chondrification centers appear in each mesenchymal vertebra: two in the Centrum (which quickly fuse into one) and one in each half of the Neural arch.
*   These centers expand and fuse to form a complete cartilaginous model of the vertebra.

#### 3. Bony Stage (Ossification) (8th week to adulthood)
Ossification proceeds in a craniocaudal sequence and is completed well after birth.
*   **Primary Centers of Ossification**: Appear around the 8th week of intrauterine life. A typical vertebra has three primary centers:
    *   One for the Centrum (forming the bulk of the vertebral body).
    *   Two for the halves of the Neural arch.
*   **Neurocentral Joints**: At birth, the vertebra consists of three bony parts united by [[Hyaline cartilage]]. The halves of the neural arch fuse posteriorly in the midline between 3 to 5 years of age. The neural arches fuse with the centrum at the Neurocentral synchondroses between 3 to 6 years of age.
*   **Secondary Centers of Ossification**: Appear at puberty (around 15 years) and fuse by the age of 25. There are five secondary centers in a typical vertebra:
    *   One for the tip of the Spinous process.
    *   Two for the tips of the Transverse processes.
    *   Two annular epiphyses (one on the superior and one on the inferior surface of the Vertebral body).

### Development of the Intervertebral Disc

The [[Intervertebral disc]] has a dual embryonic origin and forms simultaneously with the vertebral bodies.

*   **Anulus fibrosus**: Formed from the condensed mesenchyme of the Perichordal disc that remains at the site of the original splitting of the sclerotome (at the level of von Ebner's fissure).
*   **Nucleus pulposus**: Derived directly from the Notochord. While the notochord completely regresses and disappears within the developing vertebral bodies, it expands within the intervertebral discs to form the gelatinous central core.

### Regional Contributions to Adult Vertebrae

The embryonic components undergo regional modifications depending on the spinal level (Cervical, Thoracic, Lumbar, Sacral). 

| Embryonic Component | Cervical Region | Thoracic Region | Lumbar Region | Sacral Region |
| :--- | :--- | :--- | :--- | :--- |
| **Centrum** | Vertebral body | Vertebral body | Vertebral body | Central mass of sacrum |
| **Neural arch** | Pedicles, laminae, articular processes, posterior root of transverse process | Pedicles, laminae, articular processes, transverse process | Pedicles, laminae, articular processes, mammillary/accessory processes | Posterior neural arches |
| **Costal element** | Anterior root and tubercle of transverse process, costotransverse bar | Ribs | Anterior part of transverse process | Anterior 2/3rd of lateral mass |

### Clinical Anatomy & Congenital Anomalies

Defects in the complex orchestration of migration, resegmentation, and fusion of the Sclerotome components lead to various congenital spinal anomalies.

*   **Spina Bifida**: Failure of the two halves of the Neural arch to fuse dorsally in the midline. 
    *   *Spina bifida occulta*: The bony defect is covered by skin (often marked by a tuft of hair). Spinal cord and meninges are intact.
    *   *Meningocele*: The meninges herniate through the bony defect, forming a CSF-filled cyst.
    *   *Meningomyelocele*: Both meninges and the [[Spinal cord]]/nerve roots herniate through the defect, often leading to severe neurological deficits.
*   **Hemivertebra**: Failure of one of the two chondrification centers of the Centrum to appear, resulting in only half of the vertebral body forming. This acts as a bony wedge and is a common cause of **Congenital scoliosis**.
*   **Block Vertebra**: Failure of proper segmentation (separation) of adjacent sclerotomes, resulting in fused adjacent vertebrae. Commonly seen in the cervical spine as **[[Klippel-Feil syndrome]]**, which presents with a short neck, low hairline, and restricted neck mobility.
*   **[[Spondylolisthesis]]**: Commonly affects the L5-S1 junction. Often secondary to a developmental defect or stress fracture in the Pars interarticularis, causing the vertebral body to slip anteriorly over the sacrum.
*   **Chordoma**: A rare, slow-growing malignant tumor arising from persistent embryonic remnants of the Notochord, most frequently found at the cranial (clivus) or caudal (sacrococcygeal) ends of the spine.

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
