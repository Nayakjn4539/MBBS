---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 290
---

# First Metacarpal

### General Features
The first metacarpal is a miniature long bone that forms the skeletal framework of the root of the thumb. It possesses several distinct structural peculiarities compared to the other four metacarpal bones of the hand:
*   It is the **shortest** and **stoutest** of all the metacarpals.
*   It is rotated medially through a 90° angle relative to the other metacarpals. Due to this rotation, the dorsal surface faces laterally, and the movements of the thumb (such as flexion and extension) take place at right angles to those of the other digits.
*   It sits at an anterior plane compared to the rest of the palm, which functionally permits the crucial movement of **opposition** (bringing the thumb across to meet the other fingers).
*   Unlike the 2nd to 5th metacarpals, it *does not* articulate with any adjacent metacarpal bone.

### Gross Anatomy and Bony Landmarks

#### 1. Base (Proximal End)
*   The base is irregularly expanded and features a concavoconvex (saddle-shaped) articular surface.
*   This surface articulates exclusively with the [[trapezium]].

#### 2. Shaft (Diaphysis)
*   **Dorsal surface:** Uniformly convex, flat, and broad. 
*   **Palmar surface:** Longitudinally concave and divided by a faint vertical ridge into a larger **anterolateral part** and a smaller **anteromedial part**.

#### 3. Head (Distal End)
*   The head is transversely broad and less convex than the heads of the other metacarpals.
*   Its palmar surface contains two distinct articular eminences (a radial and an ulnar corner) that accommodate the gliding of two sesamoid bones associated with the thumb.

> [!warning] Diagram Alert
> Anterior and posterior views of the first metacarpal bone highlighting the base, shaft, head, and areas of muscle attachments

### Side Determination
To determine the side to which the first metacarpal belongs, position the bone with its rounded head distally and the saddle-shaped base proximally.
*   The **dorsal surface** is convex and smooth.
*   On the palmar aspect, the **anterolateral surface** of the shaft is distinctly larger than the anteromedial surface. 

### Articulations
| Aspect | Articulating Bone | Joint Formed | Joint Type |
| :--- | :--- | :--- | :--- |
| **Proximal** | Trapezium | [[First carpometacarpal joint]] | Saddle joint (Synovial) |
| **Distal** | Base of the proximal phalanx of the thumb | Metacarpophalangeal joint | Condylar / Ellipsoid (Synovial) |

*Note: The first metacarpal does not articulate with the second metacarpal, granting the thumb its independent and wide range of mobility.*

### Muscle Attachments

#### Origins
| Muscle | Attachment Site | Function at Thumb |
| :--- | :--- | :--- |
| **First dorsal interosseous muscle** (radial head) | Ulnar border and adjacent palmar surface of the shaft | Abduction of the index finger; assists in thumb adduction |
| **First palmar interosseous muscle** (often considered the deep head of the [[flexor pollicis brevis]]) | Ulnar side of the base | Adduction of the thumb |

#### Insertions
| Muscle | Attachment Site | Function at Thumb |
| :--- | :--- | :--- |
| **[[Opponens pollicis]]** | Radial border and adjoining anterolateral surface of the shaft | Opposition of the thumb |
| **[[Abductor pollicis longus]]** | Lateral (palmar) side of the base | Abduction and extension of the thumb |

### Ossification
The first metacarpal defies the typical ossification pattern of the other metacarpals (which have their secondary centers at the head). 
*   **Primary center:** Appears in the shaft during the 8th to 9th week of intrauterine life.
*   **Secondary center (Epiphysis):** Appears in the **base** (proximal end) during the 2nd to 3rd year of life.
*   **Fusion:** The base fuses with the shaft around 16–18 years of age.

*Clinical Anomaly:* In cases of polydactyly where the thumb possesses three phalanges, the first metacarpal may aberrantly present two epiphyses—one at each end. 

### Clinical Anatomy

*   **Bennett's fracture**: This is an intra-articular fracture-dislocation occurring at the base of the first metacarpal. It is typically caused by an axial force applied along the shaft (e.g., punching a hard object) which forces the thumb into a semi-flexed position. The small medial fragment remains attached to the trapezium via ligaments, while the main shaft is pulled proximally, laterally, and backward by the abductor pollicis longus. This severely impairs thumb opposition and clenching of the fist.
*   **[[Osteoarthritis]] of the First Carpometacarpal Joint**: The joint between the base of the first metacarpal and the trapezium undergoes significant wear and tear with age, leading to a highly painful degenerative condition that restricts pinch grip and thumb mobility.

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
