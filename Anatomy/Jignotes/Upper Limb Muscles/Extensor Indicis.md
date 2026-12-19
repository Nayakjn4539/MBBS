---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 407
---

# Extensor Indicis

The extensor indicis is a narrow, elongated muscle belonging to the deep layer of the posterior compartment of the forearm. It functions as an accessory extensor specifically dedicated to the index finger, allowing it to point independently. 

#### Origin and Insertion
*   **Origin:** It arises from the posterior surface of the distal third of the [[ulna]] (distal to the origin of the [[extensor pollicis longus]]) and the adjacent interosseous membrane.
*   **Insertion:** The muscle travels distally to form a tendon just proximal to the wrist joint. It joins the ulnar (medial) side of the extensor digitorum tendon destined for the index finger and ultimately inserts into the extensor expansion (also known as the [[dorsal digital expansion]]) of the proximal phalanx of the index finger.

#### Nerve and Blood Supply
*   **Innervation:** It is innervated by the [[posterior interosseous nerve]] (with root values **C7 and C8**), which is a continuation of the deep branch of the [[radial nerve]].
*   **Arterial Supply:** Primarily supplied by the [[posterior interosseous artery]] and the perforating branches of the anterior interosseous artery.

#### Actions
*   **Primary Action:** It extends the index finger at the metacarpophalangeal joint and the [[interphalangeal joints]]. It allows the index finger to remain completely extended while the other fingers are flexed (e.g., the pointing gesture).
*   **Secondary Action:** Because it crosses the wrist, it can weakly assist in the extension of the wrist joint.

#### Anatomical Relations and Course
*   **Compartment:** The tendon of the extensor indicis passes deep to the [[extensor retinaculum]] through the **fourth extensor compartment** of the wrist.
*   **Synovial Sheath:** Within this fourth compartment, it shares a common synovial sheath with the four tendons of the [[extensor digitorum]].
*   **Topography:** In the distal forearm, it lies medial and parallel to the extensor pollicis longus. On the dorsum of the hand, its tendon reliably lies on the ulnar side of the corresponding extensor digitorum tendon.

#### Anatomical Variations
*   The extensor indicis occasionally sends accessory tendinous slips to the extensor tendons of other adjacent digits.
*   **Extensor Indicis Brevis Manus:** Rarely, the tendon may be interrupted on the dorsum of the hand by the presence of an additional, anomalous muscle belly known as the extensor indicis brevis manus.

> [!warning] Diagram Alert
> schematic drawing showing the origin of the extensor indicis on the posterior ulna and its tendon passing through the fourth extensor compartment to join the extensor hood of the index finger

#### Summary Table: Extensor Indicis Muscle

| Feature | Description |
| :--- | :--- |
| **Compartment** | Deep layer of the posterior compartment of the forearm |
| **Origin** | Posterior surface of the ulna and adjacent interosseous membrane |
| **Insertion** | extensor expansion (dorsal digital expansion) of the index finger |
| **Nerve Supply** | posterior interosseous nerve (C7, C8) |
| **Primary Action** | Extends the index finger |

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
