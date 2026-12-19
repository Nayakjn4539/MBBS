---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 441
---
# Intervertebral Joint

### Intervertebral Joints

The vertebral column consists of a series of vertebrae connected by a complex system of joints. The articulations between any two typical adjacent vertebrae, including those in the thorax, are broadly classified into two distinct types:
1. **Joints between the vertebral bodies** 
2. **Joints between the articular processes** 

---

### 1. Joints Between Vertebral Bodies
These are the primary weight-bearing articulations of the vertebral column.

*   **Type of Joint:** Secondary cartilaginous joint (also known as a symphysis).
*   **Articulating Surfaces:** The superior and inferior surfaces of adjacent vertebral bodies.
*   **Connecting Structure:** The [[intervertebral disc]], which acts as a strong anatomical bond and a resilient shock absorber.

#### Structure of the Intervertebral Disc
The intervertebral disc accounts for roughly one-quarter of the length of the vertebral column. It is composed of three main parts:

*   **Annulus fibrosus:** 
    *   The peripheral, highly structured fibrous ring.
    *   Consists of a narrower outer zone of collagenous fibers and a wider inner zone of [[fibrocartilage]].
    *   The fibers are arranged in concentric lamellae that overlap and dovetail into one another at varying angles, providing immense strength against torsional and shearing forces.
    *   The outermost fibers blend intimately with the anterior longitudinal ligament and posterior longitudinal ligament.
*   **Nucleus pulposus:**
    *   The central, highly hydrated, gelatinous core.
    *   Derived embryologically from the [[notochord]].
    *   Acts as a fluid-like shock absorber (likened to a "coiled up spring") that distributes compressive loads across the vertebral end-plates.
    *   With advancing age, its water content decreases and it is progressively replaced by fibrocartilage.
*   **Vertebral end-plates (Cartilaginous plates):**
    *   Thin layers of [[hyaline cartilage]] that cover the superior and inferior surfaces of the bony vertebral bodies.
    *   They enclose the nucleus pulposus above and below.
    *   *Function:* Since the bulk of the healthy intervertebral disc is avascular, it relies on the diffusion of nutrients from the highly vascular [[cancellous bone]] of the vertebral body through these semi-permeable end-plates.

> [!warning] Diagram Alert
> sagittal section of two adjacent vertebral bodies showing the intervertebral disc with its central nucleus pulposus, surrounding annulus fibrosus, and the superior/inferior cartilaginous end-plates

---

### 2. Joints Between Articular Processes
These joints guide and constrain the movements of the vertebral column.

*   **Synonyms:** Zygapophysial joints or Facet joints.
*   **Type of Joint:** Plane synovial joint.
*   **Articulating Surfaces:** The superior articular facet of the lower vertebra articulates with the inferior articular facet of the upper vertebra.
*   **Structure:** They are completely enclosed by a fibrous joint capsule which is lined by a synovial membrane.
*   **Movement:** They permit simple gliding or sliding movements. In the thoracic region, the coronal orientation of the facets primarily permits rotation while restricting flexion and extension.

---

### Ligaments Supporting the Intervertebral Joints
A robust network of ligaments stabilizes the intervertebral joints across the vertebral column.

| Ligament | Location and Attachment | Function |
| :--- | :--- | :--- |
| **Anterior longitudinal ligament** | A broad, strong band running along the anterolateral surfaces of the vertebral bodies and discs. | Limits extension of the spine; prevents anterior disc protrusion. |
| **Posterior longitudinal ligament** | Runs within the vertebral canal along the posterior aspect of the vertebral bodies. | Limits flexion; narrower than the anterior ligament, leaving the posterolateral disc relatively unsupported. |
| **Ligamentum flavum** | Connects the laminae of adjacent vertebrae. Composed predominantly of yellow elastic fibers. | Preserves upright posture; assists in extending the column back to the anatomical position after flexion. |
| **Interspinous ligament** | Connects adjacent spinous processes along their lengths. | Limits flexion. |
| **Supraspinous ligament** | A strong, continuous cord connecting the tips of the spinous processes. | Limits flexion; continuous superiorly with the [[ligamentum nuchae]]. |
| **Intertransverse ligaments** | Weak bands connecting adjacent transverse processes. | Limit lateral flexion on the contralateral side. |

> **Mnemonic for major spinal ligaments (Anterior to Posterior):**
> **A**ll **P**eople **L**ove **I**ntact **S**pines 
> (**A**nterior longitudinal, **P**osterior longitudinal, **L**igamentum flavum, **I**nterspinous, **S**upraspinous)

---

### Clinical Anatomy and Pathologies

*   **Prolapsed intervertebral disc (Slipped Disc):**
    *   Occurs when the nucleus pulposus herniates through a tear or weakness in the annulus fibrosus.
    *   Because the posterior longitudinal ligament is narrow, herniations most commonly occur in the **posterolateral direction**.
    *   The protruding disc material often compresses the exiting spinal nerve roots within or near the intervertebral foramen, causing intense radiating pain, sensory deficits, and motor weakness (e.g., sciatica in the lumbar region).
*   **[[Osteoarthritis]] (Spondylosis):**
    *   Age-related degenerative changes primarily affecting the facet joints and the margins of the vertebral bodies.
    *   Leads to the formation of bony spurs (osteophytes) which can encroach upon the intervertebral foramen, compressing spinal nerves.
*   **[[Spondylolisthesis]]:**
    *   The forward displacement (slipping) of one vertebra over the one beneath it, often due to a bilateral defect or fracture in the pars interarticularis (the bony bridge between articular processes). 
    *   Can lead to severe pain and neurologic deficits including [[cauda equina syndrome]] in severe lumbar cases.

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
