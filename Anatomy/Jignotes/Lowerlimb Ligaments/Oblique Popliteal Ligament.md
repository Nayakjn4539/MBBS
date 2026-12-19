---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 822
---

# Oblique Popliteal Ligament

> [!warning] Diagram Alert
> Posterior view of the right knee joint showing the oblique popliteal ligament, its origin from the semimembranosus tendon, and the structures piercing it

**Definition and Formation**
*   The oblique popliteal ligament is a broad, fibrous expansion derived from the tendon of the [[semimembranosus]] muscle.
*   It serves a critical anatomical role in reinforcing the posterior aspect of the otherwise weak fibrous capsule of the knee joint.

**Attachments and Course**
*   **Distal Attachment (Origin):** It arises as an expansion from the tendon of the semimembranosus muscle on the posteromedial aspect of the joint.
*   **Course:** The ligament runs obliquely *upwards and laterally* across the posterior aspect of the knee joint, seamlessly blending with the posterior surface of the articular capsule.
*   **Proximal Attachment (Insertion):** It firmly attaches to the intercondylar line and the lateral condyle of the femur.

**Relations and Piercing Structures**
The oblique popliteal ligament forms an important structural layer in the region and is intimately related to several neurovascular structures descending through the back of the knee. 
*   **Vascular Relation:** It is closely related to the [[popliteal artery]], which courses superficial (posterior) to it in the popliteal fossa.
*   **Structures Piercing the Ligament:** To supply the deep articular structures of the knee joint, specific neurovascular elements must pierce this ligament.

| Category | Structures Piercing the Oblique Popliteal Ligament |
| :--- | :--- |
| **Vessels** | Middle genicular vessels |
| **Nerves** | Middle genicular nerve |
| **Nerves** | Terminal part of the posterior division of the [[obturator nerve]] |

**Function**
*   **Capsular Reinforcement:** It significantly strengthens the posterior portion of the knee joint capsule, bridging the gap between the tibia and femur.
*   **Joint Stability:** By spanning the posterior aspect of the knee from the medial to the lateral side, it resists posterior capsular stretching and actively contributes to the prevention of knee hyperextension.

**Mnemonic**
To easily remember the structures piercing the Oblique Popliteal Ligament, remember:
**"M & M's Pop Through"**
*   **M**iddle genicular vessels
*   **M**iddle genicular nerve
*   **P**osterior division (terminal part) of the obturator nerve
*   **T**hrough the Oblique Popliteal Ligament!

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
