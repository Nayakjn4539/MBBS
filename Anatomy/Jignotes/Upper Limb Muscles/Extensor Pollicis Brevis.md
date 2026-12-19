---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 405
---

# Extensor Pollicis Brevis

The extensor pollicis brevis is an outcropping muscle belonging to the deep layer of the posterior compartment of the forearm. It plays a crucial role in the movement of the thumb and forms important anatomical boundaries in the wrist region.

#### Origin, Insertion, Innervation, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the posterior surface of radius and the adjacent interosseous membrane. |
| **Insertion** | Attaches to the dorsal surface of the base of the proximal phalanx of thumb. |
| **Nerve Supply** | Innervated by the [[posterior interosseous nerve]] (C7, C8), which is a continuation of the deep branch of the [[radial nerve]]. |
| **Action** | Primarily extends the proximal phalanx of the thumb at the metacarpophalangeal joint. |

#### Anatomical Relations and Course
*   **Extensor Compartment:** The tendon of the extensor pollicis brevis travels alongside the tendon of the [[abductor pollicis longus]] through the **first compartment** deep to the [[extensor retinaculum]] of the wrist.
*   **Anatomical Snuffbox:** As the tendon emerges from the extensor retinaculum, it forms the anterior (lateral) boundary of the anatomical snuffbox, together with the tendon of the abductor pollicis longus.
*   **Outcropping Muscle:** It emerges from between the superficial and deep extensors of the forearm, grouping with the abductor pollicis longus and [[extensor pollicis longus]] to control the thumb.

> [!warning] Diagram Alert
> Posterior view of the forearm and hand highlighting the deep outcropping muscles and the boundaries of the anatomical snuffbox

#### Clinical Anatomy

*   **De Quervain's tenovaginitis (Stenosing Tenosynovitis):** 
    *   This condition involves the painful thickening and inflammation of the common synovial sheath that encloses the tendons of the extensor pollicis brevis and abductor pollicis longus. 
    *   It occurs within the first dorsal compartment at the level of the radial styloid.
    *   **Presentation:** Patients present with severe pain on the lateral side of the wrist during active extension or passive flexion of the thumb. 
    *   **Treatment:** Management ranges from splinting and corticosteroid injections to surgical division of the extensor retinaculum over the first compartment to release the constriction.

#### Mnemonic
To remember the contents of the **First Extensor Compartment** of the wrist:
*   **A**pple **P**eanut **B**utter:
    *   **AP**L (Abductor pollicis longus)
    *   **EPB** (Extensor pollicis brevis)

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
