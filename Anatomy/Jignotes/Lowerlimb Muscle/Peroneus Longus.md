---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 904
---

# Peroneus Longus

### Origin and Insertion

| Muscle | Origin | Insertion |
| :--- | :--- | :--- |
| **Peroneus Longus** *(Fibularis longus)* | • Head of the fibula<br>• Upper two-thirds (and posterior half of the middle one-third) of the lateral surface of the shaft of the fibula | • Lateral side of the base of the first metatarsal bone<br>• Adjoining part of the medial cuneiform bone |

*Note: The tendon passes deep to the peroneal retinacula, runs through a tunnel in the cuboid bone, and crosses the sole of the foot from the lateral to the medial side. A sesamoid bone is frequently present in the tendon as it changes direction over the cuboid.*

### Nerve and Blood Supply

*   **Nerve Supply:** Innervated by the [[superficial peroneal nerve]] (Root value: L5, S1).
*   **Arterial Supply:** Branches from the fibular (peroneal) artery and anterior tibial artery.

### Actions

*   **Eversion:** It is the primary evertor of the foot at the subtalar and transverse tarsal joints.
*   **Plantar Flexion:** Acts as an accessory plantar flexor of the foot at the ankle joint.
*   **Arch Maintenance:** By traversing the sole of the foot from lateral to medial, it functions as a crucial "tie-beam" to dynamically support both the transverse and lateral longitudinal arches of the foot.

### Course and Relations

*   **In the Leg:** Situated in the lateral (peroneal) compartment of the leg, lying superficial to the [[fibularis brevis]] muscle. 
*   **At the Ankle:** The tendon descends and passes posterior to the lateral malleolus, lying superficial and posterior to the tendon of the peroneus brevis. Both tendons share a common synovial sheath here and are held tightly against the bone by the **superior peroneal retinaculum**.
*   **In the Foot:** Below the lateral malleolus, the tendon turns forward and downward on the lateral surface of the calcaneus, passing inferior to the peroneal trochlea, secured by the **inferior peroneal retinaculum**. It then dives into the sole, running obliquely through the osseofibrous tunnel formed by the cuboid groove and the long plantar ligament.

> [!warning] Diagram Alert
> Origin, course, and insertion of the peroneus longus muscle on the lateral aspect of the leg and plantar surface of the foot

### Clinical Anatomy

*   **Paralysis and Nerve Injury:** The common peroneal nerve winds around the neck of the fibula just deep to the origin of the peroneus longus, making it highly susceptible to impact or compression injuries. Damage to its branch, the superficial peroneal nerve, paralyzes the peroneus longus and brevis, leading to a loss of the ability to evert the foot. 
*   **Tenosynovitis:** The common synovial sheath of the peroneal muscles can become inflamed (tenosynovitis) due to repetitive friction, inversion injuries, or trauma. This presents as localized pain and swelling behind and below the lateral malleolus.
*   **Postural Deformity:** If the evertors are paralyzed, the unopposed action of the invertors (tibialis anterior and posterior) will pull the foot into a permanently inverted posture.

> **Mnemonic for distinguishing Peroneal muscles insertion:**
> **L**ongus is the **L**ongest: It has the longest tendon that travels all the way across the plantar surface to the medial side of the foot. Brevis is brief (inserts laterally on the 5th metatarsal).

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
