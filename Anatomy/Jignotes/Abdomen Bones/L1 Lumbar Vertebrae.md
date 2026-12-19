---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 538
---

# L1 Lumbar Vertebrae

### General Features of the First Lumbar Vertebra (L1)

The first lumbar vertebra represents the transition from the thoracic to the lumbar region. It possesses the characteristic anatomical hallmarks of typical lumbar vertebrae, customized for weight-bearing and stability. 

*   **Vertebral Body:** Large, kidney-shaped, and wider from side-to-side than anteroposteriorly. The height of the body is slightly greater anteriorly than posteriorly, contributing to the forward convexity (lordosis) of the lumbar spine.
*   **Vertebral Foramen:** Triangular in shape. It is larger than those in the thoracic region but smaller than those in the cervical region.
*   **Pedicles:** Short, strong, and directed backwards and laterally. 
*   **Laminae:** Short, thick, and broad.
*   **Spinous Process (Spine):** Quadrilateral in shape, projecting almost horizontally backwards.
*   **Transverse Processes:** Thin and tapering. In L1, the costal element may occasionally develop separately to form a short *lumbar rib*, which articulates with the transverse process but typically not the body.
*   **Articular Processes:** 
    *   *Superior articular facets* face medially and slightly backwards.
    *   *Inferior articular facets* face laterally and slightly forwards.
*   **Accessory and Mammillary Processes:**
    *   *Mammillary process:* A small elevation on the posterior border of the superior articular process.
    *   *Accessory process:* An elevation situated on the posteroinferior aspect of the root of the transverse process.

> [!warning] Diagram Alert
> superior and lateral views of the first lumbar vertebra showing the kidney-shaped body, triangular vertebral foramen, and mammillary processes

### Important Anatomical and Clinical Relations of L1

The L1 vertebra is a critical anatomical landmark in the abdomen. The lower border of the L1 vertebra corresponds to the [[transpyloric plane]] of Addison, a key horizontal reference plane.

| Anatomical Category | Structures Related to the L1 Vertebral Level |
| :--- | :--- |
| **Gastrointestinal** | Pylorus of the stomach, fundus of the gallbladder, duodenojejunal flexure. |
| **Vascular** | Origin of the [[superior mesenteric artery]] (arises from the abdominal aorta 1 cm below the coeliac trunk), renal veins. |
| **Renal** | Hilum of the kidneys (the left hilum is slightly above the transpyloric plane; the right is slightly below it). |
| **Neurological** | Termination of the adult [[spinal cord]] (conus medullaris) at the lower border of L1. |

*Mnemonic to remember the structures at the L1 level (Transpyloric plane):*
**S**mart **P**eople **K**eep **S**tudying
*   **S**uperior mesenteric artery origin
*   **P**ylorus of the stomach
*   **K**idney hila
*   **S**pinal cord termination

### Muscular and Ligamentous Attachments

*   **Crura of the Diaphragm:** The right crus of the diaphragm arises from the anterolateral surfaces of the upper three lumbar vertebrae (L1-L3), while the left crus arises from the upper two (L1-L2).
*   **Psoas Major:** Arises from the anterolateral aspects of the vertebral bodies, including L1, and the intervening intervertebral discs.
*   **Ligaments:** The anterior and posterior longitudinal ligaments attach to the vertebral body, while the ligamenta flava connect the laminae. 

### L1 Spinal Nerve and Lumbar Plexus

The L1 spinal nerve emerges from the intervertebral foramen below the L1 vertebra and plays a foundational role in the formation of the [[lumbar plexus]], which forms within the substance of the psoas major muscle. 
*   **Branches derived from L1:** 
    *   *Iliohypogastric nerve*
    *   *Ilioinguinal nerve*
    *   *Genitofemoral nerve* (receives contributions from L1 and L2).

### Ossification of a Lumbar Vertebra

The L1 vertebra undergoes endochondral ossification, progressing through membrane, cartilage, and bone stages. 

*   **Primary Centers:** Three primary centers appear (one for the centrum and two for each half of the neural arch). 
*   **Secondary Centers:** Seven secondary centers appear at puberty and fuse by 25 years of age:
    1.  Upper annular epiphyseal disc (for the upper surface of the body).
    2.  Lower annular epiphyseal disc (for the lower surface of the body).
    3.  Two centers for the tips of the transverse processes.
    4.  Two centers for the mammillary processes.
    5.  One center for the tip of the bifid spine.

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
