---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 198
---

# Development of Ribs

### Origin and Embryological Precursors
The development of the [[ribs]] is intimately tied to the formation of the axial skeleton. They are derived from the [[paraxial mesoderm]], which segments into block-like structures called somites along the cranial-caudal axis of the embryo. 
*   The ventromedial portion of each somite differentiates into the sclerotome.
*   The cells of the sclerotome undergo an epithelial-to-mesenchymal transition, migrating medially to surround the [[neural tube]] and the [[notochord]] to form the vertebral column and the ribs.

### Formation of the Ribs
The ribs develop directly from the ventral extensions of the sclerotomic mesenchyme that forms the vertebral arches.
*   These ventral mesenchymal extensions are known as costal elements (or costal processes).
*   The costal elements initially lie ventral to the mesenchymal basis of the transverse processes with which they are continuous.
*   Cellular contributions: 
    *   The **proximal ribs** arise from the somitocoele cells (which remain mesenchymal throughout somite formation).
    *   The **distal ribs** are formed by the lateral sclerotomal cells.
*   During the embryonic period (specifically stages 15–23), there is a significant lengthening and medial growth of these costal elements.
*   In the thoracic region, these elements grow extensively ventrolaterally to form the bony thoracic cage and eventually articulate with the [[sternum]] anteriorly.

> [!warning] Diagram Alert
> Transverse section of an embryo showing the sclerotome, neural tube, notochord, and the ventral extension of mesenchymal cells forming the costal element and transverse process

### Fate of Costal Elements in Different Vertebral Regions
While costal elements are present in all vertebral regions (cervical, thoracic, lumbar, and sacral), they only elongate into independent ribs within the thoracic region. In all other regions, they fuse with the corresponding vertebrae.

| Vertebral Region | Fate of the Costal Element |
| :--- | :--- |
| **Cervical** | Forms the anterior root, anterior tubercle, and the costotransverse bar of the cervical transverse process |
| **Thoracic** | Elongates to form the definitive ribs (True, False, and Floating ribs) |
| **Lumbar** | Forms the anterior part of the transverse process of the lumbar vertebra |
| **Sacral** | Forms the anterior 2/3rd of the lateral mass of sacrum |

### Ossification of Ribs
The ribs develop via endochondral ossification (a process where a pre-existing cartilaginous model is replaced by bone).
*   **Primary Center of Ossification**: Appears near the angle of the rib at approximately the **8th week of intrauterine life (IUL)**.
*   **Secondary Centers of Ossification**: Three secondary centers appear at **puberty**:
    *   One for the head of rib
    *   Two for the tubercle of rib
*   **Fusion**: These secondary centers unite with the shaft of the rib after **20 years** of age.

> **Mnemonic for Rib Development Origin:**
> **S**uper **S**cholars **C**reate **R**ibs
> **S**omites ➔ **S**clerotome ➔ **C**ostal elements ➔ **R**ibs

### Congenital Anomalies
Abnormalities in the development, segmentation, or growth of the costal elements can lead to several clinical conditions:
*   **Accessory Ribs**: Extra ribs can develop if costal elements in non-thoracic regions abnormally elongate.
    *   **Cervical rib**: An accessory rib attached to the 7th cervical vertebra. It can compress the lower trunk of the brachial plexus or the subclavian artery, leading to Thoracic Outlet Syndrome.
    *   **Lumbar rib**: An accessory rib attached to the 1st lumbar vertebra.
*   **Missing Ribs**: One or more ribs that are normally present may be absent. Unilateral absence of a rib is often associated with the presence of a hemivertebra.
*   **Fused or Bifid Ribs**: Occurs due to faulty segmentation of the sclerotome or abnormal splitting of the mesenchymal costal extensions.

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
