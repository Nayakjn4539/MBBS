---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 540
---
# L3 Lumbar Vertebrae

### General Features of the L3 Lumbar Vertebra
The **L3 vertebra** is a typical lumbar vertebra, positioned in the middle of the lumbar spine. It plays a critical role in weight-bearing and forms the apex of the anterior convexity (lumbar lordosis) of the lower spine.

*   **Vertebral Body:** Massive, kidney-shaped, and wider from side-to-side than from anteroposteriorly. The anterior height is slightly greater than the posterior height, which contributes to the characteristic lumbar lordosis.
*   **Vertebral Foramen:** Triangular in shape; it is larger than in the thoracic region but smaller than in the cervical region.
*   **Pedicles:** Short, strong, and directed backwards and laterally. 
*   **Laminae:** Thick, short, and broad.
*   **Spinous Process:** Quadrilateral in shape, projecting horizontally backwards. 
*   **Transverse Processes:** Long and slender. They possess a small rough elevation on their posteroinferior aspect called the accessory process.
*   **Articular Processes:** The superior articular facets face medially and slightly backwards, while the inferior articular facets face laterally and slightly forwards. A distinct rounded elevation, the mammillary process, is located on the posterior border of each superior articular process.

> [!warning] Diagram Alert
> Anterior, lateral, and superior views of a typical L3 lumbar vertebra showing the kidney-shaped body, triangular vertebral foramen, and horizontal spinous process

---

### Important Anatomical Planes and Landmarks at L3
The L3 vertebra serves as a crucial radiological and surface anatomy landmark for several abdominal planes and structures.

*   **Subcostal Plane:** A transverse plane passing through the lowest limit of the costal margin (10th rib) lies at the upper border of the L3 vertebra.
*   **Morrison's Parallelogram:** The lower horizontal line of Morrison's parallelogram (used for surface marking of the kidneys on the back) is drawn at the level of the L3 spine.
*   **Umbilicus:** In a healthy, supine adult, the umbilicus typically lies at the level of the L3/L4 [[intervertebral disc]] or the L4 vertebra.

---

### Visceral and Vascular Relations

| Structure | Relationship to L3 Vertebra |
| :--- | :--- |
| **[[Inferior mesenteric artery]] (IMA)** | Arises from the anterior surface of the abdominal aorta at the level of the L3 vertebra. |
| **Duodenum** | The third (horizontal) part of the duodenum crosses the midline anterior to the aorta and IVC, roughly at the subcostal plane (L3 level). |
| **Abdominal Aorta & IVC** | The aorta descends anterior to the left half of the vertebral body, while the Inferior Vena Cava (IVC) ascends anterior to the right half. |
| **Kidneys** | The lower pole of the left kidney typically reaches the level of the subcostal plane (L3). |

---

### Nervous System Relations
*   **Spinal Cord Termination (Children):** While the adult spinal cord ends at the lower border of L1, in children, the spinal cord extends further down, terminating at the upper border of the L3 vertebra.
*   **Lumbar Puncture:** The L3-L4 intervertebral space (or L4-L5) is the ideal and safe site to perform a [[lumbar puncture]] in adults to extract cerebrospinal fluid from the subarachnoid space without damaging the spinal cord.

---

### Muscular and Ligamentous Attachments
The L3 vertebra serves as an anchor for the core musculature of the posterior abdominal wall and back.

| Muscle/Ligament | Attachment Site on L3 | Function/Note |
| :--- | :--- | :--- |
| **[[Psoas major]]** | Anterolateral aspect of the vertebral body, intervertebral discs, and anterior surfaces of transverse processes. | Chief flexor of the hip. |
| **Quadratus Lumborum** | Anterior surface of the transverse processes. | Lateral flexion of the vertebral column. |
| **Erector Spinae** | Spinous processes and accessory processes. | Extends and maintains posture of the spine. |
| **Thoracolumbar Fascia** | Anterior layer attaches to the anterior surface of transverse processes; middle layer to the tips of transverse processes. | Encloses deep muscles of the back. |
| **Anterior & Posterior Longitudinal Ligaments** | Anterior and posterior surfaces of the vertebral body, respectively. | Stabilize the vertebral column. |

---

### Clinical Anatomy
*   **Disc Prolapse:** Herniation of the nucleus pulposus is extremely common in the lower lumbar region. A prolapse of the L3-L4 disc will typically compress the traversing L4 spinal nerve root, leading to pain radiating down the leg.
*   **Spondylolisthesis & Osteophytes:** Degenerative changes at the L3 level can cause osteophyte formation (bone spurs) which may encroach upon the intervertebral foramina, compressing exiting spinal nerves and leading to radiculopathy. 

> **💡 Mnemonic for L3 Landmarks:** 
> **"3 D's of L3"**
> 1. **D**uodenum (3rd / horizontal part crosses here)
> 2. **D**escending colon's artery (Inferior Mesenteric Artery arises here)
> 3. **D**raw CSF here (Lumbar puncture safely done below L3 at the L3-L4 space)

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
