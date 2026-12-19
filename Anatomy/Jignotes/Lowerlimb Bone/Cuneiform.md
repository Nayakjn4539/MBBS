---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 804
---

# Cuneiform

### Cuneiform Bones

The cuneiform bones are a set of three wedge-shaped tarsal bones located in the distal row of the foot's skeleton. Positioned between the navicular bone proximally and the first three metatarsals distally, they play a crucial role in weight transmission and in forming the transverse and [[medial longitudinal arch]] of the foot.

> [!warning] Diagram Alert
> superior and dorsal view of the bones of the foot highlighting the medial, intermediate, and lateral cuneiform bones in relation to the navicular and metatarsals

#### General Features
*   The name is derived from the Greek word *cuneus*, meaning "wedge".
*   There are three cuneiform bones: **medial, intermediate, and lateral**.
*   The **medial cuneiform** is the largest, while the **intermediate cuneiform** is the smallest.
*   *Formation of the Metatarsal Mortise:* Because the anterior (distal) parts of the medial and lateral cuneiforms project further forwards than the intermediate cuneiform, a deep recess is formed. This recess firmly houses the base of the second metatarsal bone, restricting its movement and contributing significantly to the structural stability of the foot.

#### Specific Bony Anatomy
**1. Medial Cuneiform**
*   **Size & Shape:** The largest of the three cuneiforms. Unlike the other two, the thin edge of its wedge shape forms the *dorsal surface*, while its broad base faces the plantar aspect.
*   **Articulations:** Articulates proximally with the navicular bone and distally with the base of the 1st metatarsal.

**2. Intermediate Cuneiform**
*   **Size & Shape:** The smallest cuneiform. The thin edge of its wedge forms the *plantar surface*, leaving the broad base on the dorsal side.

**3. Lateral Cuneiform**
*   **Shape:** Similar to the intermediate cuneiform, the thin edge of the wedge forms the *plantar surface*.
*   **Articulations:** The proximal surface has a triangular facet in its upper two-thirds for articulation with the navicular bone. The lateral surface is marked posterosuperiorly by a triangular or oval facet for articulation with the cuboid bone.

#### Muscular Attachments
The cuneiform bones serve as pivotal attachment points for several important muscles that invert, evert, and support the arches of the foot.

| Muscle | Attachment Site | Action |
| :--- | :--- | :--- |
| **[[Tibialis anterior]]** | Inferomedial surface of the medial cuneiform (and adjoining 1st metatarsal base) | Dorsiflexion and inversion of the foot |
| **Tibialis posterior** | Plantar surface of the medial cuneiform receives a strong tendinous slip | Plantar flexion and inversion of the foot |
| **Peroneus longus** (Fibularis longus) | Medial cuneiform (and base of 1st metatarsal) | Eversion and plantar flexion of the foot, supports arches |

#### Mnemonic for Tarsal Bones
To easily remember the arrangement of the tarsal bones, including the three cuneiforms, use this fun mnemonic:
> **T**iger **C**ubs **N**eed **M I L C**
> * **T**alus
> * **C**alcaneus
> * **N**avicular
> * **M**edial cuneiform
> * **I**ntermediate cuneiform
> * **L**ateral cuneiform
> * **C**uboid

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
