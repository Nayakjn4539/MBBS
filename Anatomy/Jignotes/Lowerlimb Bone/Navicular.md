---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 802
---

# Navicular

### Navicular Bone of the Foot

The navicular bone is a boat-shaped tarsal bone situated on the medial side of the foot. It is interposed between the proximal and distal rows of tarsal bones, lying anterior to the head of the [[talus]] and posterior to the three cuneiform bones. 

> [!warning] Diagram Alert
> anatomical position and six surfaces of the navicular bone showing articular facets and the medial tuberosity

#### Anatomical Position and Side Determination
*   To determine the side of the bone, hold it mediolaterally.
*   The large concave oval articular surface should face posteriorly (towards the heel).
*   The convex surface with three facets should face anteriorly (towards the toes).
*   The prominent, blunt tuberosity should be directed medially and downwards.

#### Features and Surfaces
The navicular bone presents six distinct surfaces with specific anatomical and articular features.

| Surface | Anatomical Features & Articulations |
| :--- | :--- |
| **Anterior (Distal)** | Convex surface divided into three facets that articulate with the medial, intermediate, and lateral cuneiform bones. The medial facet is the largest of the three. |
| **Posterior (Proximal)** | Presents an oval, concave facet for articulation with the head of the talus. |
| **Dorsal** | Broad, convex from side to side, and rough to accommodate the attachment of dorsal ligaments. |
| **Plantar** | Small, slightly concave from side to side, and features a rough, non-articular surface. |
| **Medial** | Projects proximally as a prominent, blunt **tuberosity** directed downwards. A groove separates this tuberosity from the plantar surface. |
| **Lateral** | Irregular in shape; frequently bears a small articular facet for the [[cuboid]] bone. |

#### Muscular and Ligamentous Attachments
The navicular bone provides critical anchor points for muscles and ligaments that support the foot's arches.

*   **Muscle Attachments:**
    *   The principal insertion of the **tibialis posterior** tendon is firmly attached to the tuberosity of the navicular.
*   **Ligamentous Attachments:**
    *   **Plantar calcaneonavicular (spring) ligament:** Attaches to the plantar surface of the bone, playing a vital role in supporting the head of the talus and the medial longitudinal arch.
    *   **Bifurcate ligament:** The calcaneonavicular part of this ligament attaches to the rough portion of the lateral surface.
    *   **Dorsal ligaments:** Various dorsal ligaments, including the dorsal talonavicular, dorsal cuneonavicular, and dorsal cuboidonavicular ligaments, attach to the rough dorsal surface.

#### Blood Supply
*   **Dorsal aspect:** Supplied by the dorsalis pedis artery directly or via a branch.
*   **Plantar aspect:** Supplied by the medial plantar artery.
*   **Tuberosity:** Receives a rich blood supply from an anastomosis between the dorsalis pedis and medial plantar arteries.

#### Ossification
The navicular bone ossifies from a single primary center of ossification, which typically appears during the third year of life.

#### Clinical Anatomy
*   **Palpable Landmark:** The tuberosity of the navicular is a prominent, palpable bony landmark located approximately 2.5 to 3.75 cm anteroinferior to the medial malleolus, midway between the back of the heel and the root of the big toe. It is a useful guide for surgical approaches to the ankle and foot.
*   **Arch Support:** The navicular is the "keystone" component of the anterior pillar of the medial longitudinal arch of the foot. 
*   **Rocker-Bottom Foot Deformity:** In the condition known as convex pes planovalgus (vertical talus), the navicular bone may subluxate dorsally to articulate with the talar neck instead of the head, creating a characteristic "rocker-bottom" deformity.

> **Mnemonic for Tarsal Bones:**
> *Tiger Cubs Need MILC* 
> **T**alus, **C**alcaneus, **N**avicular, **M**edial cuneiform, **I**ntermediate cuneiform, **L**ateral cuneiform, **C**uboid.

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
