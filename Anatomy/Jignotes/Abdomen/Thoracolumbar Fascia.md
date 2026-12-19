---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 598
---
# Thoracolumbar Fascia

The **thoracolumbar fascia** (lumbar fascia) is a complex, multilayered aponeurotic sheet and fascial plane. It provides a strong fibrous covering for the deep muscles of the back and fundamentally separates the paraspinal muscles from the muscles of the posterior abdominal wall. 

In the lumbar region, it is distinctly divided into three layers that envelop the deep back muscles and the [[quadratus lumborum]]. 

#### Structural Layers and Relative Thickness
1. **Posterior Layer**: Thickest and strongest layer.
2. **Middle Layer**: Intermediate thickness.
3. **Anterior Layer**: Thinnest layer.

> [!warning] Diagram Alert
> Transverse section of the lumbar region showing the anterior, middle, and posterior layers of the thoracolumbar fascia enclosing the erector spinae and quadratus lumborum muscles

---

### Attachments of the Thoracolumbar Fascia

The attachments of the three layers confine the muscles into distinct compartments and provide broad origins for the anterolateral abdominal musculature.

#### 1. Posterior Layer
This layer covers the posterior aspect of the erector spinae muscles.
*   **Medial**: Tips of the lumbar and sacral spinous processes, supraspinous ligaments, and interspinous ligaments.
*   **Lateral**: Blends with the middle layer at the lateral border of the erector spinae to form a tough fascial raphe.
*   **Superior**: Continues cranially onto the back of the thorax, attaching to the thoracic vertebral spines and the angles of the ribs.
*   **Inferior**: Attached to the posterior superior iliac spine and the posterior segment of the iliac crest.

#### 2. Middle Layer
This layer is situated between the erector spinae (posteriorly) and the quadratus lumborum (anteriorly).
*   **Medial**: Tips of the lumbar transverse processes and the intertransverse ligaments.
*   **Lateral**: Blends with the posterior layer at the lateral margin of the erector spinae, and joins the anterior layer at the lateral border of the quadratus lumborum.
*   **Superior**: Lower border of the 12th rib and the lumbocostal ligament.
*   **Inferior**: Iliac crest.

#### 3. Anterior Layer
This layer covers the anterior surface of the quadratus lumborum.
*   **Medial**: Attached to vertical ridges on the anterior surfaces of the lumbar transverse processes, positioning itself just posterior to the lateral part of the psoas major muscle.
*   **Lateral**: Blends with the conjoined middle and posterior layers at the lateral border of the quadratus lumborum.
*   **Superior**: Thickens to form the **lateral arcuate ligament**, which extends from the tip of the L1 transverse process to the 12th rib.
*   **Inferior**: Attached to the inner lip of the iliac crest and the iliolumbar ligament.

---

### Formation of the Transversus Abdominis Aponeurosis

At the lateral margin of the quadratus lumborum, the anterior, middle, and posterior layers of the thoracolumbar fascia unite. This fibrous confluence creates a tough lateral raphe that serves as the aponeurotic origin for the **transversus abdominis** muscle. 

### Summary of Compartmentalization 
| Fascial Layer | Position relative to Muscles |
| :--- | :--- |
| **Posterior Layer** | Posterior to the Erector Spinae |
| **Middle Layer** | Anterior to Erector Spinae, Posterior to Quadratus Lumborum |
| **Anterior Layer** | Anterior to Quadratus Lumborum, Posterior to Psoas Major |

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
