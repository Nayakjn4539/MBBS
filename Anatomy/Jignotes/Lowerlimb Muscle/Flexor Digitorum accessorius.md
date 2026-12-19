---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 917
---

### Flexor Digitorum Accessorius 
**Synonym:** Quadratus Plantae
**Location:** It is a prominent intrinsic muscle located in the second layer of the sole of foot.

> [!warning] Diagram Alert
> Origin and insertion of flexor digitorum accessorius in the second layer of the sole of the foot

#### Origin, Insertion, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises by two distinct heads from the calcaneum: <br>• *Medial head:* Large and fleshy; arises from the medial concave surface of the calcaneum, situated just below the groove for the tendon of flexor hallucis longus.<br>• *Lateral head:* Smaller and flat/tendinous; arises from the calcaneum distal to the lateral process of the calcaneal tuberosity. |
| **Insertion** | The two heads unite at an acute angle and insert into the lateral margin of the tendon of the flexor digitorum longus (specifically at the point where it divides into its four individual tendons for the toes). |
| **Nerve Supply** | Main trunk of the [[lateral plantar nerve]] (S2, S3). |
| **Action** | • *Primary:* Straightens the oblique pull of the long flexor tendons. <br>• *Secondary:* Flexes the lateral four toes through the long tendons, allowing flexion to occur in any position of the ankle joint. |

#### Important Anatomical Relations
*   **Deep Relations:** The long plantar ligament is situated deeply in the V-shaped interval between the medial and lateral heads of origin.
*   **Nerve Relations:** 
    *   The *medial plantar nerve* passes medial to the muscle.
    *   The *lateral plantar nerve* passes superficial to the muscle.

#### Mnemonic
**A**ccessorius **A**djusts the **A**ngle!
*(This simple phrase helps you remember its primary biomechanical function: it corrects and adjusts the oblique pull of the flexor digitorum longus tendon, aligning the force to pull straight back along the long axis of the toes).*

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
