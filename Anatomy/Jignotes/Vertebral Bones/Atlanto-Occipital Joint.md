---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1069
---
# Atlanto-Occipital Joint

**1. Type of Joint**
The atlanto-occipital joint is a bilateral, paired Synovial joint of the ellipsoid (condylar) variety. It forms a specialized craniovertebral articulation that connects the cranium to the cervical spine, functioning essentially as a universal joint to provide scanning movements of the head. 

**2. Articular Surfaces**
Each joint consists of two reciprocally curved articular surfaces:
*   **Superior Surface:** The convex, oval-shaped Occipital condyles located on either side of the anterior part of the foramen magnum. Their long axis is directed forwards and medially.
*   **Inferior Surface:** The superior articular facets of the Atlas vertebra (C1). These facets are concave, elongated, and directed upwards and medially. 

**3. Capsule and Ligaments**
The joint is supported and enclosed by a fibrous capsule and two primary membranes that span the distance between the skull and the first cervical vertebra.

*   **Fibrous Capsule (Capsular Ligament):** Surrounds the occipital condyles and the superior atlantal articular facets. It is thicker posterolaterally and thinner anteromedially. In some instances, the capsule is deficient laterally and posteriorly, allowing communication with the joint cavity between the dens and the transverse atlantal ligament.
*   **Anterior Atlanto-Occipital Membrane:** A broad, dense, and strong fibrous structure. 
    *   *Attachments:* It connects the anterior margin of the Foramen magnum to the upper border of the anterior arch of the atlas. 
    *   *Features:* It blends laterally with the articular capsules and is strengthened medially by a thick median cord, which is the upward continuation of the anterior longitudinal ligament extending to the basilar occipital bone.
*   **Posterior Atlanto-Occipital Membrane:** A relatively thin membrane spanning the posterior aspect of the joint.
    *   *Attachments:* Connects the posterior margin of the foramen magnum to the upper border of the posterior arch of the atlas.
    *   *Features:* Laterally, it forms a free arch that covers the vertebral artery and the first cervical spinal nerve as they pass over the posterior arch of the atlas.

> [!warning] Diagram Alert
> sagittal and posterior views of the atlanto-occipital joint showing the articular surfaces and connecting membranes

**4. Relations and 'At-Risk' Structures**
*   **Vascular:** The posterior aspect of the joint is intimately related to the [[Vertebral artery]] as it courses from the foramen transversarium of the atlas, travels over the posterior arch, and pierces the posterior atlanto-occipital membrane to enter the foramen magnum.
*   **Neurological:** The dorsal primary ramus of the first cervical nerve (suboccipital nerve) exits between the posterior arch of the atlas and the vertebral artery.
*   **Muscular:** Rectus capitis posterior major is positioned posteromedially, while rectus capitis anterior lies directly anterior to the joint.

**5. Movements**
The ellipsoid nature of the joint primarily allows movement around two axes:
1.  **Transverse Axis:** Permits flexion and extension of the head against the neck. 
2.  **Anteroposterior Axis:** Permits slight lateral flexion (bending the head to the side).

*Mnemonic:* To remember the primary movement of the **A**tlanto-**O**ccipital joint, think "**A**lways **O**kay", which corresponds to the **"Yes" movement** (nodding your head in flexion and extension). 

### Summary Table of the Atlanto-Occipital Joint

| Feature | Description |
| :--- | :--- |
| **Classification** | Synovial, ellipsoid (condylar) articulation |
| **Bones Involved** | Occipital bone (skull) and Atlas (C1) |
| **Articular Surfaces** | Convex occipital condyles superiorly; concave superior articular facets of the atlas inferiorly |
| **Primary Ligaments** | Fibrous capsule, anterior atlanto-occipital membrane, posterior atlanto-occipital membrane |
| **Key Movements** | Flexion, extension ("Yes" motion), and slight lateral flexion |
| **Critical Relations** | Vertebral artery and C1 spinal nerve (dorsal ramus) posteriorly |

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
