---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1120
---
# Scalene Triangle

### Interscalene Triangle (Scalene Fissure)

The interscalene triangle is a critical anatomical space situated in the lateral region of the neck. It serves as a major passageway for neurovascular structures exiting the neck to enter the upper limb. 

**Boundaries**
*   **Anterior boundary:** Formed by the [[Scalenus anterior]] muscle.
*   **Posterior boundary:** Formed by the [[Scalenus medius]] muscle.
*   **Inferior boundary (Base):** Superior surface of the first rib.

**Contents**
*   **Nervous structures:** Roots and trunks of the Brachial plexus.
*   **Vascular structures:** Second part of the Subclavian artery.

**Clinical Anatomy**
*   **Thoracic Outlet Syndrome / Scalene Syndrome:** Pathologies causing impingement on either the brachial plexus or the subclavian artery as they pass through this narrow triangle may present clinically as an upper limb compression syndrome. 
*   **Cervical Rib:** The presence of an accessory cervical rib can compress the subclavian artery and the lower trunk of the brachial plexus against the scalene muscles, leading to diminished radial pulse and neurogenic symptoms in the upper limb.

### Scalenovertebral Triangle

The scalenovertebral triangle (often referred to as the triangle of the vertebral artery) is an inverted V-shaped interval located deep in the root of the neck. 

**Boundaries**
*   **Medial boundary:** Lower oblique part of the longus colli muscle.
*   **Lateral boundary:** Medial border of the scalenus anterior muscle.
*   **Apex:** Transverse process of the C6 vertebra.
*   **Base:** First part of the subclavian artery.
*   **Posterior wall (Floor):** Formed by the transverse process of the C7 vertebra, the ventral ramus of the C8 nerve, the neck of the first rib, and the cupola of the pleurae.

**Contents**
*   First part of the [[Vertebral artery]].
*   Cervical part of the sympathetic trunk.

---

### Summary of Neck Triangles Related to Scalene Muscles

| Feature | Interscalene Triangle | Scalenovertebral Triangle |
| :--- | :--- | :--- |
| **Location** | Lateral aspect of the neck | Deep prevertebral root of the neck |
| **Anterior/Lateral Boundary** | Scalenus anterior | Scalenus anterior (lateral boundary) |
| **Posterior/Medial Boundary** | Scalenus medius (posterior boundary) | Longus colli (medial boundary) |
| **Base** | First rib | First part of the subclavian artery |
| **Key Contents** | Brachial plexus and second part of subclavian artery | First part of vertebral artery and sympathetic trunk |

> [!warning] Diagram Alert
> Boundaries and contents of the interscalene and scalenovertebral triangles in the root of the neck

### Mnemonic for Structures Related to the Scalenovertebral Triangle Floor
The posterior wall of the scalenovertebral triangle includes the neck of the first rib. To remember the immediate anterior relations of the neck of the first rib from medial to lateral, use the mnemonic **"chain pulling a VAN"**:
*   Sympathetic **chain**
*   Posterior intercostal **V**ein
*   Superior intercostal **A**rtery
*   Ventral ramus of the first thoracic **N**erve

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
