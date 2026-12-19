---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 301
---

# Metacarpophalangeal Joints

The metacarpophalangeal joints are [[synovial joints]] of the ellipsoid variety that connect the metacarpal bones to the [[phalanges]] of the digits. 

### Articulating Surfaces
* **Proximal surface:** The rounded metacarpal heads. The articular surfaces extend further on the palmar aspect than on the dorsal aspect, which allows for greater ranges of flexion.
* **Distal surface:** The shallow cavities on the bases of the proximal phalanges.

> [!warning] Diagram Alert
> diagram showing the articulating surfaces and ligaments of a metacarpophalangeal joint

### Ligaments
Each metacarpophalangeal joint is supported by a specific set of ligaments:

* **[[Capsular ligament]] (Fibrous capsule):** Surrounds the joint; it is distinctly thick in the front and thin behind.
* **Palmar ligament (Volar plate):** A strong fibrocartilaginous plate that replaces the anterior part of the capsule. It is more firmly attached to the phalanx than to the metacarpal bone. The deep surfaces of the volar plates increase the articular contact area for the metacarpal heads. The various palmar ligaments of adjacent digits are joined to one another by the deep transverse metacarpal ligament.
* **Collateral ligaments (Medial and Lateral):** These are oblique bands situated at the sides of the joint. 
    * **Course:** They run downwards and forwards from the posterior tubercle on the lateral/medial aspect of the metacarpal heads to the palmar portion of the base of the proximal phalanges.
    * **Biomechanics:** These ligaments are **taut in flexion** and **relaxed in extension**.

### Movements and Muscle Actions
Because the first metacarpal bone is rotated medially through 90 degrees relative to the others, the movements of the thumb occur at right angles to the other digits. 

#### Movements at Second to Fifth Digits
| Movement | Primary Muscles Responsible |
| :--- | :--- |
| **Flexion** | [[Lumbricals]] and [[interossei]], assisted by the [[flexor digitorum superficialis]] and [[flexor digitorum profundus]]. |
| **Extension** | [[Extensor digitorum]], [[extensor indicis]], and [[extensor digiti minimi]]. |
| **Abduction** | Dorsal interossei (moves digits away from the midline of the middle finger). |
| **Adduction** | Palmar interossei (moves digits toward the midline of the middle finger). |
| **Circumduction** | A sequential combination of flexion, extension, abduction, and adduction. |

*Mnemonic for Interossei Actions:* **PAD** and **DAB**
* **P**almar interossei **AD**duct.
* **D**orsal interossei **AB**duct.

#### Movements of the Thumb (First Metacarpophalangeal Joint)
| Movement | Primary Muscles Responsible |
| :--- | :--- |
| **Flexion** | [[Flexor pollicis longus]] and [[flexor pollicis brevis]]. |
| **Extension** | [[Extensor pollicis longus]] and [[extensor pollicis brevis]]. |

### Clinical Anatomy

#### Rheumatoid Arthritis
The metacarpophalangeal joints and [[interphalangeal joints]] are frequently involved in [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], leading to severe chronic inflammation, joint destruction, and characteristic deformities.

#### Ulnar Collateral Ligament Injury (Skier's Thumb / Gamekeeper's Thumb)
* **Mechanism of Injury:** The ulnar collateral ligament of the thumb's metacarpophalangeal joint can be avulsed from its distal attachment at the base of the proximal phalanx by forced extension and radial deviation. 
* **Stener lesion:** The ulnar collateral ligament is normally covered by the aponeurotic fibers of the [[adductor pollicis]] tendon. Following avulsion, the proximal end of the ligament may become superficially displaced around the free edge of this aponeurosis, a condition known as a Stener lesion.
* **Clinical Consequence:** This soft tissue interposition prevents the torn ends of the ligament from healing naturally against the bone, often necessitating surgical repair.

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
