---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 849
---

# Medial Plantar Artery

### Origin and Beginning
The **medial plantar artery** is the smaller terminal branch of the [[posterior tibial artery]]. It arises deep to the [[flexor retinaculum]] of the ankle, midway between the medial malleolus and the medial tubercle of the calcaneus. 

### Course and Relations
As the artery travels through the plantar aspect of the foot, it follows a specific anatomical pathway:
*   **Initial Segment:** It passes distally along the medial side of the foot, positioned *medial* to the medial plantar nerve.
*   **Muscular Relations:** Initially, it lies deep to the [[abductor hallucis]] muscle. As it courses distally, it emerges to run in the interval between the abductor hallucis and the [[flexor digitorum brevis]] muscle, supplying both of these muscles.
*   **Termination:** Near the base of the first metatarsal bone, its caliber is significantly reduced due to numerous muscular branches being given off. It becomes a superficial stem that divides into three superficial digital branches. The main trunk continues along the medial border of the big toe (hallux).

> [!warning] Diagram Alert
> course and branches of the medial plantar artery in the sole of the foot

### Branches and Distribution
The medial plantar artery provides blood supply to the medial compartment of the sole, including muscles, joints, skin, and fasciae.

| Branch Type | Distribution / Path |
| :--- | :--- |
| **Muscular branches** | Supply the adjoining muscles on the medial side of the foot, primarily the abductor hallucis and flexor digitorum brevis (muscles of the 1st layer of the sole). |
| **Cutaneous branches** | Pierce the plantar fascia to supply the skin and superficial fascia of the medial aspect of the sole. |
| **Superficial digital branches** | Three branches that accompany the digital branches of the medial plantar nerve and join the first, second, and third plantar metatarsal arteries. |
| **Terminal trunk** | Reaches the medial border of the hallux, where it anastomoses with a branch of the first plantar metatarsal artery to supply the medial side of the big toe. |
| **Anastomotic branches** | Reach the medial border of the foot to anastomose with branches of the dorsal arteries of the foot. |
| **Calcanean branch** | An occasional branch that supplies the skin and fat of the heel pad. |
| **Articular branches** | Supply the local tarsal and tarsometatarsal joints of the medial foot. |

*Mnemonic to remember the branches of the Medial Plantar Artery:*
**M**y **C**ute **S**paniel **T**ries **A**ll **C**ommands
*   **M**uscular
*   **C**utaneous
*   **S**uperficial digital
*   **T**erminal trunk
*   **A**nastomotic
*   **C**alcanean

### Surface Marking
To locate and project the medial plantar artery on the surface of the foot, two points are joined:
1.  **Point 1:** Located midway between the medial malleolus and the prominent heel (calcaneal tuberosity). 
2.  **Point 2:** Located on the navicular bone, which lies midway between the back of the heel and the root of the big toe. 
*   **Direction:** From Point 2, the line of the artery continues distally, pointing toward the first interdigital cleft.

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
