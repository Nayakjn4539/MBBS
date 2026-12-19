---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1064
---
# First Cervical Vertebrae

### General Features of the First Cervical Vertebra
The first cervical vertebra (C1), universally known as the Atlas, supports the globe of the head, named after the Titan of Greek mythology who held up the heavens. It is completely ring-shaped and can be readily identified because it lacks two defining features of a typical vertebra:
*   **No body (centrum)**: The structural body of the atlas fuses with the axis (C2) during embryonic development to form the dens.
*   **No spinous process**: It possesses a small posterior tubercle instead.

The atlas consists of two thick lateral masses connected by a short anterior arch and a longer posterior arch.

### Major Structural Components

#### 1. Anterior Arch
*   Forms approximately one-fifth of the bony ring.
*   **Anterior tubercle**: A roughened midline projection on its anterior surface that provides attachment for the *anterior longitudinal ligament*.
*   **Facet for the dens**: A concave, nearly circular articular facet located on the posterior surface of the anterior arch. It articulates with the dens of the axis (C2).

#### 2. Posterior Arch
*   Forms about two-fifths of the bony ring.
*   **Posterior tubercle**: A rudimentary structure representing the spinous process, situated in the posterior midline. 
*   **Groove for the vertebral artery**: Located on the superior surface of the posterior arch, immediately posterior to the lateral masses. This groove accommodates the [[vertebral artery]] and the first cervical spinal nerve (C1).

#### 3. Lateral Masses
The two lateral masses are the thickest, most solid parts of the atlas, primarily responsible for supporting the weight of the skull.
*   **Superior articular facets**: These are large, concave, and kidney-shaped. They articulate with the occipital condyles of the skull to form the paired atlanto-occipital joints.
*   **Inferior articular facets**: These are circular and flat (or slightly convex). They articulate with the superior articular facets of the axis (C2).
*   **Tubercle for the transverse ligament**: Found on the medial aspect of each lateral mass. The transverse ligament spans between these tubercles, dividing the vertebral canal into a smaller anterior compartment for the dens and a larger posterior compartment for the spinal cord.

#### 4. Transverse Processes
*   They project remarkably further laterally than those of the other cervical vertebrae, acting as powerful levers for rotational muscle action.
*   They are pierced by the **foramen transversarium**, which transmits the vertebral artery and accompanying vertebral veins.

> [!warning] Diagram Alert
> superior and inferior views of the first cervical vertebra showing the anterior and posterior arches, lateral masses, and foramen transversarium

### Important Muscle Attachments
The atlas serves as an essential anchor point for various muscles moving the head and neck. 

| Bone Region | Muscle Attachment |
| :--- | :--- |
| **Lateral Mass (Anterior Surface)** | Rectus capitis anterior (origin) |
| **Transverse Process (Upper Surface - Anterior)** | Rectus capitis lateralis (origin) |
| **Transverse Process (Upper Surface - Posterior)** | Superior oblique (origin) |
| **Transverse Process (Lateral Margin and Lower Border)** | Levator scapulae (origin) |
| **Transverse Process (Lower Surface)** | Scalenus medius (origin) |
| **Transverse Process (Posterior Tubercle)** | Inferior oblique (insertion), Splenius cervicis (insertion) |

### Articulations
*   **Atlanto-occipital joint**: Formed between the superior articular facets of the atlas and the occipital condyles. It is an ellipsoid joint that permits the nodding "Yes" movement (flexion and extension of the head).
*   **Atlanto-axial joint**: A complex of three synovial joints (one median pivot joint and two lateral plane joints) between the atlas and axis, permitting the shaking "No" movement (rotation of the head).

### Mnemonics
To easily remember the key structures resting in the groove on the posterior arch of the atlas, remember **"V-1"**:
*   **V**ertebral artery
*   C**1** spinal nerve
*(Both rest side-by-side in the groove just behind the lateral mass!)*

To prevent confusing the first two cervical vertebrae:
*   **Atlas (C1)** holds up the world (the head), just like the Greek Titan.
*   **Axis (C2)** is the pivot point that the world (the head and Atlas) rotates around.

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
