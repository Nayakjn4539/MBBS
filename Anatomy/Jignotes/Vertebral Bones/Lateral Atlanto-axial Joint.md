---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1072
---
# Lateral Atlanto-axial Joint

**Joint Type**
The lateral atlanto-axial joint is a paired **plane variety** of a synovial joint. It is situated on either side of the median atlanto-axial joint (which is a pivot joint) and forms a critical part of the craniovertebral articulations connecting the first two cervical vertebrae.

**Articulating Surfaces**
The joint is formed by the articulation of two specific bony landmarks on the upper cervical spine:
*   **Superiorly**: The inferior articular facet of the lateral mass of the atlas (C1). This facet is nearly circular, relatively flat, and directed downwards, medially, and backwards.
*   **Inferiorly**: The superior articular facet of the axis vertebra (C2). This large, flat, circular facet is directed upwards and laterally, and it overhangs the foramen transversarium.

| Bone | Articulating Facet | Direction of Facet |
| :--- | :--- | :--- |
| **Atlas (C1)** | Inferior articular facet of the lateral mass | Downwards, medially, and backwards |
| **Axis (C2)** | Superior articular facet | Upwards and laterally |

**Capsule and Ligaments**
*   **Capsular Ligament**: A loose fibrous capsule surrounds the joint margins of the articulating facets. Its laxity is essential to allow for a wide range of rotational and gliding movements without tearing.
*   **Accessory Support**: While not exclusively part of the lateral joints, the overall stability of the C1-C2 complex relies heavily on the anterior and posterior atlanto-axial membranes that connect the arches of the atlas and axis, as well as the transverse ligament which prevents anterior displacement of the atlas.

> [!warning] Diagram Alert
> diagram showing the superior view of the axis vertebra articulating with the lateral masses of the atlas highlighting the lateral atlanto axial joints and the median dens articulation

**Movements and Biomechanics**
*   **Primary Movement**: The lateral atlanto-axial joints exclusively permit **gliding movements**.
*   **Functional Role**: These gliding movements are highly synchronized with the pivoting motion of the median atlanto-axial joint. Together, they allow the skull and atlas to rotate as a single unit around the dens of the axis.
*   This articulation is responsible for the rotary **"No" movement** of the head. As the head turns to one side, the lateral mass of the atlas on that side glides backwards on the superior facet of the axis, while the contralateral mass glides forwards. 

**Muscles Producing Movement**
Rotation at the atlanto-axial joints is achieved by the coordinated action of several neck and suboccipital muscles.

| Movement | Primary Muscles |
| :--- | :--- |
| **Rotation (Turning head to the same side)** | *Splenius capitis*, *Obliquus capitis inferior*, *Rectus capitis posterior major*, *Longus capitis* |
| **Rotation (Turning head to the opposite side)** | *Sternocleidomastoid*, *Semispinalis capitis* |

*Mnemonic to remember the function of the atlanto-axial joints:*
**A**tlas and **A**xis **A**llow **A**gitation (Shaking head "No").

**Clinical Anatomy**
*   **Rheumatoid Arthritis**: The atlanto-axial joints (both median and lateral) are frequently involved in rheumatoid arthritis. Inflammatory pannus formation can destroy the stabilizing ligaments and articular cartilage, leading to severe craniocervical instability.
*   **Trauma**: Severe axial loads or hyperextension injuries can cause fractures or dislocations in this region. Displacement or widening of the C1 lateral masses (e.g., Jefferson fracture) can destabilize the lateral joints and place the [[spinal cord]] at critical risk of compression.
*   **"At Risk" Structures**: The vertebral artery passes through the foramen transversarium immediately lateral to this joint and arches over the posterior arch of the atlas. Severe subluxation or osteophyte formation at the lateral atlanto-axial joint can stretch or compress the vertebral artery, leading to vertebrobasilar insufficiency (compromised posterior cerebral circulation leading to dizziness or vertigo).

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
