---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 850
---

# Lateral Plantar Artery

### Origin and Beginning
*   The lateral plantar artery is the larger of the two terminal branches of the [[posterior tibial artery]].
*   It originates deep to the [[flexor retinaculum]], located approximately midway between the medial malleolus and the medial tubercle of the calcaneus.

### Course and Relations
The artery follows an oblique and curved path across the sole of the foot, which can be divided into distinct anatomical segments based on its relations to the muscular layers:
*   **Initial Segment:** From its origin, it passes distally and laterally towards the base of the fifth metatarsal bone. 
*   **Muscular Relations:** 
    *   It first travels between the calcaneus and the abductor hallucis.
    *   It then runs obliquely between the muscles of the first and second layers of the sole: specifically, between the flexor digitorum brevis (1st layer) and the flexor accessorius / quadratus plantae (2nd layer).
    *   As it continues distally to the fifth metatarsal base, it passes between the flexor digitorum brevis and the abductor digiti minimi.
*   **Superficial Relations:** Throughout this superficial part of its course, the artery is covered by the skin, superficial fascia, and the thick plantar aponeurosis.
*   **Nerve Relation:** It is accompanied by the [[lateral plantar nerve]], which lies *medial* to the artery. 

### Termination and the Deep Plantar Arch
*   Upon reaching the base of the fifth metatarsal bone, the artery abruptly changes direction, turning medially.
*   It dives deeply into the sole, accompanied by the deep branch of the lateral plantar nerve.
*   It travels across the sole towards the interval between the bases of the first and second metatarsals.
*   **Termination:** It ends by uniting with the deep plantar branch of the dorsalis pedis artery to complete the deep plantar arch. The arch lies deeply situated between the third and fourth muscular layers of the sole.

> [!warning] Diagram Alert
> course of the lateral plantar artery and the deep plantar arch in the sole of the foot

### Branches and Distribution
Before forming the deep plantar arch, the lateral plantar artery gives off several important branches:
1.  **Muscular branches:** Supply the adjoining muscles of the sole on the lateral aspect.
2.  **Superficial/Cutaneous branches:** Pierce the plantar aponeurosis along the intermuscular septum to supply the skin and subcutaneous fascia over the lateral part of the sole.
3.  **Anastomotic branches:** Run laterally to join branches of the lateral tarsal and arcuate arteries on the dorsum of the foot.
4.  **Calcaneal branch:** Occasionally pierces the abductor hallucis to supply the skin and fat of the heel.
5.  *Superficial Plantar Arch (Variant):* Occasionally, anastomosing branches from the medial and lateral plantar arteries meet superficial to the flexor digitorum brevis to form a superficial plantar arch.

### Surface Anatomy
The surface marking of the lateral plantar artery can be projected on the sole by joining two specific points:
*   **Point 1:** Midway between the medial malleolus and the prominence of the heel.
*   **Point 2:** 2.5 cm medial to the tuberosity of the fifth metatarsal bone.
*   *Path:* The line drawn between these points has a slight distal convexity, representing its course before it turns medially to the proximal end of the first intermetatarsal space to form the arch.

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Parent Artery** | Posterior tibial artery (larger terminal branch) |
| **Origin** | Deep to the flexor retinaculum, midway between medial malleolus and heel |
| **Path Route** | Distally and laterally between the 1st and 2nd layers of the sole |
| **Accompanying Nerve** | Lateral plantar nerve (lies medial to the artery) |
| **Termination** | Joins the deep plantar branch of dorsalis pedis to form the deep plantar arch |
| **Primary Supply** | Muscles, skin, and fascia of the lateral side of the sole |

> **Mnemonic for the Course of Lateral Plantar Artery:**
> *To remember the muscles it passes between sequentially:* 
> **C**ats **A**lways **B**ite **M**ice
> *   **C**alcaneus and abductor hallucis
> *   flexor **A**ccessorius and flexor digitorum brevis
> *   flexor digitorum **B**revis and abductor digiti **M**inimi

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
