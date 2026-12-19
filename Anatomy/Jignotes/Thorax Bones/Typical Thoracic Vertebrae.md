---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 434
---

# Typical Thoracic Vertebrae

The thoracic part of the vertebral column consists of twelve [[thoracic vertebrae]] (T1-T12). Out of these, the 2nd to 8th are considered **typical thoracic vertebrae**, while the 1st, 9th, 10th, 11th, and 12th possess unique features and are classified as atypical. These bones provide the structural framework for the posterior thoracic wall and articulate with the [[ribs]] to form the thoracic cage.

> [!warning] Diagram Alert
> A typical thoracic vertebra viewed from the superior and lateral aspects, demonstrating the heart-shaped body, costal demifacets, long oblique spinous process, and transverse processes with articular facets

#### Identification and Distinguishing Features
To distinguish a typical thoracic vertebra from cervical or lumbar vertebrae, look for the following defining hallmarks:
*   **Costal facets**: Present on the sides of the vertebral body and the transverse processes for articulation with the ribs.
*   **Vertebral body shape**: Heart-shaped.
*   **Spinous process**: Long, downward-pointing, and obliquely oriented.

> **Mnemonic for quick identification:** 
> *A **Thoracic** vertebra has a **heart-shaped body** (because your [[heart]] is in your thorax) and looks like a giraffe from the lateral view (long, downward oblique spine).*

#### Anatomical Features 

##### 1. Vertebral Body
*   **Shape & Size**: Heart-shaped with roughly equal side-to-side and antero-posterior measurements.
*   **Costal Demifacets**: Each side of the body bears two partial facets (demifacets) for rib articulation:
    *   **Superior costal demifacet**: Larger and placed on the upper border near the pedicle. It articulates with the head of the *numerically corresponding rib* (e.g., the T4 superior demifacet articulates with the 4th rib).
    *   **Inferior costal demifacet**: Smaller and placed on the lower border, just in front of the inferior vertebral notch. It articulates with the head of the *next lower rib* (e.g., the T4 inferior demifacet articulates with the 5th rib).

##### 2. Vertebral Arch
*   **Pedicles**: Much narrower in vertical diameter compared to the vertebral body and attach closer to its upper border. 
    *   **Inferior vertebral notch**: Large and deep, located below the pedicle.
    *   **Superior vertebral notch**: Much shallower, located above the pedicle.
    *   *Note*: The superior and inferior notches of adjacent vertebrae join to form the intervertebral foramen, which transmits the spinal nerves and [[blood vessels]].
*   **Laminae**: Short, thick, and broad plates. They are directed backwards and medially to complete the vertebral foramen. Overlapping between laminae of adjoining vertebrae is minimal.
*   **Vertebral Foramen**: Small and circular in shape (as opposed to the large triangular foramina of the cervical and lumbar regions).

##### 3. Processes
*   **Spinous Process (Spine)**: Long and oblique. It is directed downwards and backwards, overlapping the vertebra below it. 
*   **Transverse Processes**: Project laterally and slightly posteriorly. Each transverse process bears a **costotubercular facet** on its anterior surface that articulates with the tubercle of the numerically corresponding rib.
*   **Articular Processes**:
    *   **Superior articular facets**: Face mostly backwards, upwards, and laterally. They articulate with the inferior facets of the vertebra immediately above.
    *   **Inferior articular facets**: Face forwards, downwards, and medially. They articulate with the superior facets of the vertebra immediately below.

#### Articulations and Joints

| Joint Name | Articulating Structures | Joint Classification |
| :--- | :--- | :--- |
| **[[Intervertebral Joint]]** | Between adjacent vertebral bodies via the [[intervertebral disc]] | Secondary cartilaginous joint (symphysis) |
| **[[Costovertebral Joint]]** (Costocapitular) | Head of the rib articulating with the superior costal demifacet of the corresponding vertebra and the inferior costal demifacet of the vertebra above | Plane synovial joint |
| **[[Costotransverse Joint]]** | Tubercle of the rib articulating with the costotubercular facet on the transverse process of the corresponding vertebra | Plane synovial joint |
| **Zygapophysial Joint** (Facet Joint) | Between the superior articular facet and inferior articular facet of adjacent vertebrae | Plane synovial joint |

#### Ossification
The thoracic vertebrae ossify primarily via endochondral ossification (a cartilage model preceding bone formation).
*   **Primary Centers**: 3 (one for the centrum/vertebral body and two for the halves of the neural arch).
*   **Secondary Centers**: 5 appear at puberty (one for the tip of the spinous process, one for the tip of each transverse process, and two ring-like annular epiphyseal discs for the upper and lower surfaces of the vertebral body). These fuse with the rest of the bone by approximately 25 years of age.

#### Clinical Significance
*   **Vertebral Fractures**: The thoracic spine is relatively rigid due to the attached thoracic cage. Severe trauma can cause fracture-dislocations which, due to the small circular vertebral foramen, carry a high risk of severe spinal cord injury.
*   **[[Osteoarthritis]] and Spondylitis**: Bony spurs (osteophytes) can form around the vertebral body margins or facet joints, potentially compressing the thoracic spinal nerves within the intervertebral foramina, leading to radiating segmental pain. 
*   **Kyphosis**: Excessive backward curvature of the thoracic spine (humpback). Collapse of a thoracic vertebral body (e.g., secondary to [[tuberculosis]] or [[osteoporosis]]) can lead to pronounced kyphosis and compression of the exiting spinal nerve roots.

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
