---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 907
---

# Fibularis Longus

### Fibularis Longus (Peroneus Longus)

**Overview**
The fibularis longus, also historically referred to as the peroneus longus, is an elongated, superficial muscle located within the lateral compartment of the leg. It is functionally significant for everting the foot and balancing the leg on the foot during standing and walking. 

> [!warning] Diagram Alert
> lateral view of the leg and plantar surface of the foot showing the origin course and insertion of the fibularis longus muscle

**Muscle Attachments**

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the upper two-thirds of the lateral surface of the shaft of the fibula, the head of the fibula, and the lateral tibial condyle. |
| **Insertion** | The tendon crosses the sole of the foot from the lateral side to the medial side and inserts into the plantar surface of the medial cuneiform and the base of the first metatarsal bone. |

**Course and Relations**
*   The muscle belly descends vertically in the lateral aspect of the leg.
*   Its tendon passes posterior to the lateral malleolus, where it lies superficial and slightly posterior to the tendon of the fibularis brevis.
*   It is firmly held in place behind the lateral malleolus by the superior and inferior fibular (peroneal) retinacula.
*   Upon reaching the lateral margin of the foot, the tendon runs through a distinct oblique groove on the inferior (plantar) surface of the cuboid bone.
*   It then traverses the sole of the foot obliquely from lateral to medial to reach its medial insertion points, acting as a supportive sling for the foot.

**Nerve and Blood Supply**
*   **Nerve Supply:** Innervated by the Superficial fibular nerve (superficial peroneal nerve), containing fibers from spinal segments L5 and S1.
*   **Blood Supply:** The lateral compartment of the leg derives its arterial supply primarily from perforating branches of the fibular (peroneal) artery that pierce the intermuscular septum.

**Actions**
1.  **Eversion:** It is a powerful evertor of the foot at the subtalar and transverse tarsal joints.
2.  **Plantar Flexion:** It acts as an accessory plantar flexor of the foot at the ankle joint.
3.  **Arch Support:** Because its tendon travels completely across the sole from lateral to medial, it provides vital dynamic support to the transverse arch and the lateral and medial longitudinal arches of the foot.

**Clinical Anatomy**
*   **Nerve Injury:** Trauma to the superficial fibular nerve results in paralysis of the fibularis longus and brevis muscles. Clinically, this presents as a loss of eversion of foot, causing the foot to rest in an inverted position.
*   **Tenosynovitis:** The tendon is enclosed within a synovial sheath as it passes beneath the fibular retinacula behind the lateral malleolus. Inflammation of this sheath (tenosynovitis) can cause marked localized pain, swelling, and tenderness.

**Mnemonic**
To remember the insertion of the Fibularis **Long**us versus the Fibularis Brevis:
*   The **Long**us travels a **LONG** way (it goes all the way across the sole of the foot to reach the 1st metatarsal and medial cuneiform).
*   The Brevis is **Brief** (it stops short on the lateral side at the base of the 5th metatarsal).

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
