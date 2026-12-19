---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 803
---

# Cuboid

### Cuboid bone

The cuboid is a short, cube-shaped tarsal bone located on the lateral aspect of the foot. It is positioned in the distal row of the tarsal bones, interposed between the calcaneum proximally and the fourth and fifth metatarsal bones distally. It serves as a keystone structure in forming and supporting the [[lateral longitudinal arch]] of the foot.

#### Anatomical Position and Side Determination
To hold the cuboid in its correct anatomical position, the bone must be oriented anteroposteriorly. You can determine the side of the bone by identifying the following features:
*   The **proximal surface** is concavoconvex and articulates with the Calcaneum.
*   The **plantar surface** is marked by a prominent oblique groove situated anteriorly.
*   The **dorsal surface** is rough, flat, and directed upwards and laterally.
*   The **lateral surface** is notably short and notched.

#### Surfaces and Bony Features
The cuboid presents six distinct surfaces, each carrying specific anatomical landmarks.

| Surface | Features and Articulations |
| :--- | :--- |
| **Proximal** | Presents a concavoconvex articular facet for articulation with the anterior surface of the calcaneum. |
| **Distal** | Articular surface divided by a vertical bony ridge into two distinct facets for the bases of the fourth and fifth metatarsal bones. |
| **Dorsal** | Rough and non-articular, directed upwards and laterally; provides attachment for various dorsal tarsal ligaments. |
| **Plantar** | Characterized by a deep anterior oblique groove, which is bounded posteriorly by a prominent bony ridge. |
| **Lateral** | Short and notched, accommodating the passage of tendons wrapping around the lateral border of the foot. |
| **Medial** | Extensive and partly articular; features a large facet for the lateral cuneiform and occasionally a smaller facet for the navicular bone. |

> [!warning] Diagram Alert
> anatomical views of the right cuboid bone highlighting its six surfaces articular facets and the plantar oblique groove

#### Articulations and Joints
The cuboid articulates with four (and occasionally five) bones to form several key joints of the foot:
*   **Calcaneocuboid Joint:** Formed by the proximal concavoconvex surface of the cuboid and the anterior aspect of the calcaneum. This is a *saddle variety* of synovial joint.
*   **Tarsometatarsal Joints:** The distal surface articulates with the bases of the **fourth and fifth metatarsals**.
*   **Cuneocuboid Joint:** The medial surface articulates with the **lateral cuneiform** bone.
*   **Cuboideonavicular Joint:** Occasionally, a small facet on the medial surface articulates with the **navicular bone**.

#### Tendon and Ligament Attachments
*   **[[Peroneus longus]] tendon:** The oblique groove on the plantar surface of the cuboid safely lodges the tendon of the peroneus longus muscle as it crosses the sole of the foot from lateral to medial.
*   **Ligaments:** The rough dorsal and plantar surfaces provide attachments for strong ligaments that support the foot arches, including the plantar calcaneocuboid (short plantar) ligament and the long plantar ligament.

#### Mnemonic for the Distal Row of Tarsal Bones
To easily remember the medial-to-lateral arrangement of the distal row of tarsal bones, you can use the mnemonic **"MILC"**:
*   **M**edial cuneiform
*   **I**ntermediate cuneiform
*   **L**ateral cuneiform
*   **C**uboid
*(Remember: The Cuboid is the most lateral bone in this row!)*.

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
