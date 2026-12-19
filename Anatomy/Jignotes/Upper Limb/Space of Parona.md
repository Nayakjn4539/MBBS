---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 327
---

# Space of Parona

### Forearm Space of Parona

The forearm space of Parona is a rectangular fascial space situated deep in the lower part of the forearm, immediately proximal to the wrist joint. It acts as an important potential space that can harbor and transmit severe infections spreading from the hand to the forearm.

#### Boundaries and Extent
The physical limits of this fascial space are defined by the deep musculature and fascial structures of the distal forearm:
*   **Anterior (Superficial):** Formed by the long flexor tendons (specifically the tendons of the [[flexor digitorum superficialis]] and [[flexor digitorum profundus]]) and their surrounding [[synovial sheaths]].
*   **Posterior (Deep):** Formed by the [[pronator quadratus]] muscle and the distal part of the interosseous membrane.
*   **Superior (Proximal Extent):** Extends proximally up to the oblique origin of the flexor digitorum superficialis.
*   **Inferior (Distal Extent):** Extends distally to the proximal margin of the [[flexor retinaculum]].

> [!warning] Diagram Alert
> sagittal section of the distal forearm and wrist showing the boundaries of the forearm space of Parona and its distal communication with the midpalmar space

#### Anatomical Communications
*   **Distal Communication:** The space communicates directly with the [[midpalmar space]] of the hand deep to the flexor retinaculum. 
*   **Synovial Sheath Protrusion:** The proximal blind ends of the flexor synovial sheaths—most notably the ulnar bursa and the [[radial bursa]]—protrude upward into the forearm space of Parona.

#### Clinical Anatomy and Surgical Significance

| Clinical Condition | Pathological Mechanism & Presentation |
| :--- | :--- |
| **Proximal Spread of Infection** | Infections originating in the hand, particularly those involving the ulnar bursa (often secondary to an infection of the little finger), can rapidly track proximally along the tendon sheaths and rupture into the forearm space of Parona. |
| **Hour-glass Swelling (Compound palmar ganglion)** | Inflammation and fluid accumulation (such as in tuberculous tenosynovitis) within the ulnar bursa presents as an hour-glass swelling. There is one swelling in the palm and another in the distal forearm, joined by a tight constriction caused by the overlying, inextensible flexor retinaculum. |
| **Surgical Drainage** | When pus collects in the forearm space of Parona, it typically points at the margins of the distal forearm. It can be safely drained by making surgical incisions along the lateral margin of the forearm to avoid vital anterior neurovascular structures. |

**Mnemonic for Boundaries:**
To quickly remember the strict anterior and posterior boundaries of Parona's space, think of **FAP**:
*   **F**lexor tendons are **A**nterior
*   **P**ronator quadratus is Posterior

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
