---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1067
---
# Cervical Vertebral Joints

### Joints of the Lower Six Cervical Vertebrae (C2–C7)

The joints of the typical and atypical lower cervical vertebrae are designed to provide flexibility while supporting the weight of the head.

#### 1. Intervertebral (Body) Joints
*   **Type:** Secondary cartilaginous joints (Symphyses).
*   **Structure:** The bodies of adjacent cervical vertebrae are united by intervertebral discs. 
*   **Features:** The cervical intervertebral discs are thicker anteriorly than posteriorly, contributing to the normal cervical lordosis (anterior convexity).

#### 2. Uncovertebral joints of Luschka
*   **Type:** Small synovial joints.
*   **Location:** Situated at the lateral and posterolateral edges of the intervertebral discs.
*   **Articulating Surfaces:** Formed between the upward-projecting uncinate processes (lips) of the lower cervical vertebra and the bevelled inferolateral surfaces of the vertebral body above it.

#### 3. Zygapophyseal (Facet) Joints
*   **Type:** Plane synovial joints.
*   **Articulating Surfaces:** Formed between the superior and inferior articular processes of adjacent vertebrae.
*   **Orientation:** 
    *   **Superior articular facets:** Flat, directed backwards and upwards.
    *   **Inferior articular facets:** Flat, directed forwards and downwards.
*   **Function:** Their relatively horizontal orientation permits a wide range of flexion, extension, and rotation.

#### Supporting Ligaments of the Cervical Spine
| Ligament | Attachments & Features |
| :--- | :--- |
| **Anterior Longitudinal Ligament** | Broad, strong band running along the anterior aspect of the vertebral bodies and discs. Limits extension. |
| **Posterior Longitudinal Ligament** | Runs within the vertebral canal along the posterior aspect of the bodies. Limits flexion. |
| **Ligamenta Flava** | Elastic, yellowish ligaments connecting the laminae of adjacent vertebrae. |
| **Ligamentum Nuchae** | A thick, elastic, triangular fibrous sheet replacing the supraspinous and interspinous ligaments in the neck. Runs from the external occipital protuberance to the C7 spinous process. Separates the posterior neck muscles and supports the heavy head. |

---

### Craniovertebral Joints

The articulations between the skull and the upper cervical spine are highly specialized to allow extensive head movement. They lack intervertebral discs.

#### 1. [[Atlanto-occipital joint]]
*   **Type:** Synovial, ellipsoid joint.
*   **Articulating Surfaces:** Convex occipital condyles of the skull articulate with the concave superior articular facets of the lateral masses of the atlas (C1).
*   **Movements:** Primary movements are flexion and extension (nodding of the head, the **"Yes"** movement), along with slight lateral flexion.
*   **Associated Membranes:**
    *   *Anterior atlanto-occipital membrane:* Connects the anterior margin of the foramen magnum to the anterior arch of the atlas.
    *   *Posterior atlanto-occipital membrane:* Connects the posterior margin of the foramen magnum to the posterior arch of the atlas.

#### 2. Atlantoaxial joint
This joint complex consists of three separate synovial joints:
*   **Median Atlantoaxial Joint:**
    *   **Type:** Synovial, pivot joint.
    *   **Articulation:** Between the dens (odontoid process) of the axis (C2) and the anterior arch of the atlas (anteriorly) and the transverse ligament (posteriorly).
*   **Lateral Atlantoaxial Joints (Two):**
    *   **Type:** Synovial, plane joints.
    *   **Articulation:** Between the inferior articular facets of the atlas and the superior articular facets of the axis.
*   **Movements:** The atlas (carrying the skull) rotates around the dens of the axis, permitting lateral rotation of the head (the **"No"** movement).

---

### Internal Ligaments of the Craniovertebral Region

These highly specialized deep ligaments stabilize the dens and connect the axis directly to the occipital bone:

1.  **Cruciate ligament of the Atlas:** Cross-shaped ligament consisting of:
    *   *Transverse ligament of the atlas:* A strong band holding the dens securely against the anterior arch of the atlas.
    *   *Superior and inferior longitudinal bands:* Run from the transverse ligament upward to the basilar part of the occipital bone and downward to the body of the axis.
2.  **Alar Ligaments:** Two strong, rounded cords extending laterally from the sides of the dens to the medial aspects of the occipital condyles. They act as "check ligaments" to limit excessive rotation.
3.  **Apical Ligament of the Dens:** A slender band extending from the tip of the dens to the anterior margin of the foramen magnum. It is an embryological remnant of the notochord.
4.  **Membrana Tectoria:** A broad, strong upward continuation of the posterior longitudinal ligament. It covers the dens and cruciate ligaments, attaching superiorly to the basilar part of the occipital bone (clivus).

> [!warning] Diagram Alert
> Posterior view of the craniovertebral junction with the posterior neural arches removed, showing the membrana tectoria reflected to expose the cruciate, alar, and apical ligaments anchoring the dens to the occipital bone

---

### Clinical Anatomy

*   **Vertebrobasilar Insufficiency:** Osteophyte formation (bony outgrowths) at the uncovertebral joints of Luschka can compress the vertebral artery as it travels through the foramina transversaria, causing dizziness or fainting when turning the head.
*   **Nerve Root Compression:** Arthritic changes in the Luschka joints or the facet joints can narrow the intervertebral foramina, leading to compression of cervical spinal nerves (causing radiating pain, tingling, or weakness in the upper limb).
*   **Rupture of the Transverse Ligament:** Sudden, forceful trauma can rupture the transverse ligament of the atlas, releasing the dens. The dens can be driven backward into the medulla oblongata, leading to immediate death (as historically seen in judicial hanging). 
*   **Hangman’s Fracture:** A bilateral fracture of the pars interarticularis (or pedicles) of the axis (C2), typically resulting from severe hyperextension of the neck. 

***

**Mnemonics:**
*   **"A-O = N-O-D"**: The **A**tlanto-**O**ccipital joint is for **Nod**ding (Yes).
*   **"A-X-I-S"**: The Atlanto-a**X**ial joint is the a**X**is of rotation (No). 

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
