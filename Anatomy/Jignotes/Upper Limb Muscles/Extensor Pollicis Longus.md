---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 406
---

# Extensor Pollicis Longus

The extensor pollicis longus is a deep muscle of the posterior compartment of the forearm. It is one of the "outcropping muscles" that emerge from the deep layer of the forearm to act upon the thumb (pollex). 

> [!warning] Diagram Alert
> posterior view of the forearm showing the origin, course, and insertion of the extensor pollicis longus muscle and its relation to listers tubercle and the anatomical snuffbox

#### Muscle Attachments and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Middle third of the posterior surface of the [[ulna]] and the adjacent interosseous membrane. |
| **Insertion** | Dorsal surface of the base of the distal phalanx of the thumb. |
| **Nerve Supply** | [[Posterior interosseous nerve]] (a deep branch of the [[radial nerve]]), root values C7, C8. |
| **Blood Supply** | [[Posterior interosseous artery]] and anterior interosseous artery. |

#### Actions
*   **Primary Action:** Extends the distal phalanx of the thumb at the interphalangeal joint.
*   **Secondary Actions:** Assists in extending the metacarpophalangeal joint and the carpometacarpal joint of the thumb. 

#### Anatomical Course and Relations
The extensor pollicis longus has a highly specific topographical course as it transitions from the forearm into the hand:
*   **Pulley Mechanism:** As the tendon descends towards the wrist, it hooks around the medial aspect of the dorsal tubercle of radius (Lister's tubercle). This tubercle acts as a mechanical pulley, changing the line of pull of the tendon toward the thumb.
*   **Extensor Retinaculum:** The tendon passes through the **third compartment** beneath the [[extensor retinaculum]], enclosed within its own synovial sheath.
*   **Anatomical Snuffbox:** Distal to the wrist, the tendon of the extensor pollicis longus forms the prominent medial (ulnar) boundary of the anatomical snuffbox. 

#### Clinical Anatomy
*   **Tendon Rupture:** Because the tendon takes a sharp turn around the dorsal tubercle of radius, it is subject to friction and mechanical attrition. It is particularly vulnerable to rupture following a Colles' fracture (fracture of the distal radius) or in patients suffering from [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]. 
*   **Radial Nerve Lesions:** Injury to the radial nerve or the posterior interosseous nerve (e.g., from a mid-shaft humeral fracture or proximal radius fracture) results in the loss of thumb extension, contributing to the classic clinical presentation of wrist drop.

#### Mnemonics
*   **"Brevis is Brief, Longus is Long"**: 
    *   [[Extensor pollicis brevis]] stops early (inserts on the proximal phalanx).
    *   Extensor pollicis longus goes the distance (inserts on the distal phalanx).
*   **Anatomical Snuffbox Borders**: **EPL** (Extensor Pollicis Longus) forms the **M**edial border, while the **A**bductor **P**ollicis **L**ongus and **E**xtensor **P**ollicis **B**revis form the **L**ateral border (**"APPLES"** -> **AP**L & **EP**B = **L**ateral; **E**PL = Medial).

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
