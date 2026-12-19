---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 199
---

# Development of Sternum

### Embryological Origin
The [[sternum]] develops primarily from the [[lateral plate mesoderm]]. The structural formation happens independently in the ventral body wall before making connections with the developing [[ribs]] and costal cartilages.

### Stages of Morphogenesis
The morphological development of the sternum is characterized by the appearance, migration, and fusion of paired mesenchymal structures:
*   **Formation of Sternal Bars:** Development begins with the condensation of mesenchyme to form two vertical bands known as the sternal bars (or sternal bands), which appear on each side of the ventral midline.
*   **Cranial Fusion:** As development proceeds, the two sternal bars migrate medially toward the midline. They first meet and begin to fuse with each other at their cranial (superior) ends.
*   **Caudal Progression:** The fusion of the sternal bars progressively zips downwards in a craniocaudal direction (from top to bottom).
*   **Cartilage Model Formation:** As the fusion completes, the unified mesenchymal mass undergoes chondrification to form the cartilaginous models of the manubrium, the body of the sternum (sternebrae), and the xiphoid process.

> [!warning] Diagram Alert
> Stages of sternum development showing two separate sternal bars migrating medially and fusing craniocaudally to form the cartilaginous sternum

### Mnemonic
To remember the direction of sternal fusion:
**S**ternal **B**ars **F**use **C**raniocaudally
*(**S**uper **B**odies **F**orm **C**hests)*

### Congenital Anomalies of the Sternum
Errors in the migration, fusion, or surrounding structural development can lead to a spectrum of congenital defects of the anterior thoracic wall. 

| Congenital Anomaly | Embryological Basis & Clinical Features |
| :--- | :--- |
| **Midline Cleft Sternum** | Arises from faulty fusion or complete failure of fusion of the two sternal bars. The body of the sternum exhibits a partial or complete midline cleft. |
| **Bifid Xiphoid Process** | A minor degree of nonfusion at the caudal-most aspect of the sternal bars results in a split or bifurcated xiphoid process. |
| **Sternal Foramina** | Minor degrees of localized nonfusion leave small midline foramina (holes) within the body of the sternum. These are usually asymptomatic but clinically important to note to avoid misinterpreting them as destructive lesions. |
| **Transverse Clefts** | Anomalies in the segmentation process can occasionally result in transverse clefts across the sternum. |
| **Funnel Chest (Pectus Excavatum)** | The lower part of the sternum and the attached ribs are drawn inward into the thorax. The primary defect responsible for this inward traction is an abnormally short central tendon of the diaphragm. |
| **Pigeon Breast (Pectus Carinatum)** | The upper part of the sternum and its related costal cartilages project abnormally forward, resembling a bird's chest or the keel of a boat. |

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
