---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 404
---

# Abductor Pollicis Longus

The abductor pollicis longus is a deep outcropping muscle located in the posterior compartment of the forearm. It plays a crucial role in the movement and stabilization of the thumb.

#### Origin and Insertion
*   **Origin:** It arises from the posterior surfaces of the [[ulna]], the [[radius]], and the adjacent interosseous membrane. It emerges just distal to the [[supinator]] muscle. 
*   **Insertion:** The muscle's tendon inserts into the lateral side of the base of the [[first metacarpal]] bone. 

#### Nerve Supply and Blood Supply
*   **Innervation:** Supplied by the [[posterior interosseous nerve]] (root value: C7, C8), which is a continuation of the deep branch of the radial nerve. 
*   **Arterial Supply:** Branches from the [[posterior interosseous artery]].

#### Actions
*   **Primary Action:** Abducts and extends the thumb at the carpometacarpal joint.

| Muscle Feature | Description |
| :--- | :--- |
| **Compartment** | Posterior compartment of the forearm (Deep layer) |
| **Origin** | Posterior surfaces of ulna, radius, and interosseous membrane |
| **Insertion** | Lateral side of the base of the first metacarpal |
| **Nerve Supply** | Posterior interosseous nerve (C7, C8) |
| **Action** | Abduction and extension of the thumb at the carpometacarpal joint |

#### Anatomical Relations
*   **Extensor Retinaculum:** The tendon of the abductor pollicis longus travels together with the tendon of the [[extensor pollicis brevis]] through the **first compartment** deep to the [[extensor retinaculum]] of the wrist.
*   **Anatomical Snuffbox:** The tendons of the abductor pollicis longus and the extensor pollicis brevis together form the lateral (radial) boundary of the anatomical snuffbox.

> [!warning] Diagram Alert
> A posterior view of the forearm showing the origin of the Abductor Pollicis Longus from the radius, ulna, and interosseous membrane, its descent through the first extensor compartment, and its insertion at the base of the first metacarpal bone

#### Clinical Anatomy
*   **de Quervain's Tenovaginitis (or de Quervain's Disease):** This is a stenosing tenovaginosis that affects the common extensor sheath in the first dorsal compartment at the level of the radial styloid. It involves the tendons of both the abductor pollicis longus and the extensor pollicis brevis. 
    *   **Presentation:** Patients present with palpable thickening of the tendon sheath, causing painful limitation during active extension and passive flexion of the thumb. 

**Mnemonic to remember the 1st Extensor Compartment contents / Lateral border of the anatomical snuffbox:**
**"A PLe on an E.P.B. (Apple on an EPB)"** 
*   **A P**ollicis **L**ongus (Abductor Pollicis Longus)
*   **E**xtensor **P**ollicis **B**revis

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
