---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 541
---

# L4 Lumbar Vertebrae

### General Features of the L4 Vertebra
The fourth Lumbar Vertebrae (L4) is a typical lumbar vertebra. It is characterized by its large size and the absence of both costal facets and foramina transversaria. Being situated in the lower back, it is heavily built to bear and transmit the weight of the upper body.

*   **Vertebral Body:** Massive and kidney-shaped. It is wider from side-to-side than from anterior to posterior. 
*   **Vertebral Foramen:** Triangular in shape, larger than in the thoracic region but smaller than in the cervical region.
*   **Pedicles:** Short and strong, directed backwards and laterally from the upper part of the body.
*   **Laminae:** Short, thick, and broad, directing backwards and medially.
*   **Spinous Process:** Quadrilateral, thick, and hatchet-shaped. It projects almost horizontally backwards and is thickened at its posterior and inferior borders.
*   **Transverse Processes:** Thin and tapering, projecting laterally and slightly backwards. Each features a small rough elevation at its posteroinferior root called the *accessory process*.
*   **Articular Processes:** 
    *   *Superior articular facets:* Concave, facing medially and backwards. The posterior border of each superior articular process bears a rough elevation called the *mammillary process*.
    *   *Inferior articular facets:* Convex, facing laterally and forwards to articulate with the superior articular facets of the L5 vertebra.

> [!warning] Diagram Alert
> Superior and lateral view of a typical lumbar vertebra showing the kidney-shaped body, pedicles, spinous process, and mammillary/accessory processes

### Important Anatomical Relations and Landmarks at L4
The L4 vertebra serves as a highly significant anatomical landmark in the abdominal region due to its relationship with major neurovascular structures and surface planes.

| Structure / Feature | Relationship to L4 |
| :--- | :--- |
| **[[Abdominal aorta]]** | Bifurcates into the right and left common iliac arteries in front of the lower part of the body of L4, approximately 1.25 cm to the left of the median plane. |
| **Supracristal plane** | An imaginary horizontal line connecting the highest points of the iliac crests (Tuffier's line). It typically intersects the L4 spinous process or the L4-L5 intervertebral disc. |
| **Umbilicus** | In a healthy, supine adult, the umbilicus normally lies at the horizontal level of the L4 vertebral body. |
| **Vertebral Canal Contents** | Contains the *cauda equina* (lumbar and sacral nerve roots), the *filum terminale*, and the meninges (dura, arachnoid, and pia mater). The [[spinal cord]] itself terminates higher up at the L1-L2 level. |

**Mnemonic for L4 Landmarks:**
Remember **B-I-U at L4**:
*   **B**ifurcation of Aorta
*   **I**liac crests (Supracristal plane)
*   **U**mbilicus

### Muscle and Ligamentous Attachments
*   **Anterior and Posterior Longitudinal Ligaments:** Attached to the anterior and posterior surfaces of the vertebral body, respectively.
*   **Ligamenta Flava:** Attach to the laminae of L4 and the adjacent vertebrae.
*   **Interspinous and Supraspinous Ligaments:** Attach to the spinous process.
*   **Psoas Major:** Arises from the anterolateral surface of the body, the intervertebral discs, and the anterior surfaces of the transverse processes.
*   **Quadratus Lumborum:** Attaches to the anterior surface of the transverse processes.
*   **Erector Spinae:** Attaches to the spinous process and the accessory/mammillary processes.

### Clinical Importance

#### Lumbar Puncture (Spinal Tap)
Because the spinal cord typically terminates at the lower border of L1 or the L1-L2 intervertebral disc in adults, introducing a needle below this level avoids spinal cord injury. The **L3-L4** or **L4-L5 interspinous spaces** are the preferred sites for a [[lumbar puncture]] to withdraw cerebrospinal fluid (CSF) or inject spinal anesthesia. The L4 spinous process, easily located via the supracristal plane, is the primary palpable landmark for this procedure.

#### L4-L5 Intervertebral Disc Prolapse
Herniation of the nucleus pulposus is extremely common at the L4-L5 level due to the high mechanical stress in the lower lumbar spine. 
*   A posterolateral disc herniation at the L4-L5 level usually spares the L4 exiting nerve root but compresses the **traversing L5 nerve root**. 
*   This compression presents clinically as sciatica, characterized by radiating pain down the posterolateral leg, weakness in ankle dorsiflexion or big toe extension, and numbness along the L5 dermatome.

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
