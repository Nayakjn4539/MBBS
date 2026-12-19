---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 359
---

# Superficial Radial Nerve

The Superficial Radial Nerve is the smaller, purely sensory terminal division of the [[Radial Nerve]]. It is responsible for the cutaneous innervation of the lateral dorsum of the hand and the articular supply to several joints of the wrist and hand.

#### Root Value
*   Derived from the ventral rami of **C6** and **C7** segments of the spinal cord.

#### Origin and Course
*   **Origin:** It arises in the lateral part of the [[Cubital Fossa]], just below the level of the lateral epicondyle of the humerus, where the main Radial Nerve bifurcates into the superficial branch and the deep branch ([[Posterior Interosseous Nerve]]). 
*   **In the Forearm:** 
    *   It descends vertically in the anterior compartment of the forearm, passing under the cover of the [[Brachioradialis]] muscle.
    *   It is closely related to the lateral side of the Radial Artery, but only in the middle one-third of the forearm.
*   **Transition to the Dorsum:** 
    *   At the junction of the upper two-thirds and lower one-third of the lateral border of the forearm (approximately 4-5 cm proximal to the Radial Styloid Process), the nerve inclines backwards. 
    *   It emerges from between the tendons of the Brachioradialis and [[Extensor Carpi Radialis Longus]].
*   **In the Hand:** 
    *   It curves around the lateral aspect of the wrist, passing over the tendons of the [[Abductor Pollicis Longus]] and [[Extensor Pollicis Brevis]].
    *   It runs through the roof of the Anatomical Snuffbox and then divides into its terminal Dorsal Digital Branches.

> [!warning] Diagram Alert
> Course and distribution of the superficial branch of the radial nerve in the forearm and dorsum of the hand

#### Branches and Distribution
The branches of the Superficial Radial Nerve can be divided into cutaneous, articular, and vascular components. 

| Branch Type | Distribution Area |
| :--- | :--- |
| **Cutaneous** | Skin over the lateral side of the forearm.<br>Skin over the Anatomical Snuffbox.<br>Lateral half of the Dorsum of the Hand. |
| **Dorsal Digital (Sensory)** | Proximal and middle phalanges of the lateral 2½ digits (thumb, index, and radial half of the middle finger). *Note: The dorsal skin of the distal phalanges and nail beds of these digits is supplied by the [[Median Nerve]]*. |
| **Articular** | Wrist Joint and 1st Carpometacarpal Joint.<br>[[Metacarpophalangeal Joints]] and [[Interphalangeal Joints]] of the thumb, index, and middle fingers. |
| **Vascular** | Supplies the Radial Vessels. |

*Mnemonics:* 
To remember the distribution of the superficial radial nerve vs. median nerve on the dorsum of the hand, remember: **"Radial roots the fingers, Median meets the nails"** (The Superficial Radial Nerve supplies the proximal/middle phalanges, while the Median Nerve wraps around to supply the distal phalanges and nail beds of the lateral 3½ digits).

#### Pattern of Dorsal Digital Branches
The superficial branch divides into four specific Dorsal Digital Branches to supply the digits:
1.  **First branch:** Supplies the lateral side of the thumb.
2.  **Second branch:** Supplies the medial side of the thumb.
3.  **Third branch:** Supplies the lateral side of the index finger.
4.  **Fourth branch:** A common digital branch that divides to supply the contiguous (adjacent) sides of the index and middle fingers.

#### Clinical Anatomy
*   **Sensory Loss:** A lesion of the Superficial Radial Nerve results in the loss of cutaneous innervation over the lateral side of the dorsal surface of the hand and over the Thenar Eminence. Because of overlapping nerve supplies from the Lateral Cutaneous Nerve of the Forearm and the dorsal branch of the [[Ulnar Nerve]], the actual area of total sensory loss may be smaller than the anatomical distribution.
*   **Motor Function:** The Superficial Radial Nerve does **not** supply any of the intrinsic muscles of the hand; it is purely a sensory and articular nerve in this region. Therefore, an isolated injury to this branch will not cause Wrist Drop or muscle paralysis (unlike an injury to the main Radial Nerve or Posterior Interosseous Nerve).
*   **Wartenberg’s Disease (Cheiralgia Paresthetica):** Entrapment or compression of the Superficial Radial Nerve, often where it pierces the deep fascia or crosses the wrist, leading to pain, numbness, and tingling over the radial dorsum of the hand. 
*   **Surgical Vulnerability:** The nerve is highly vulnerable to iatrogenic injury during surgical approaches to the Radial Styloid Process or when placing arthroscopic portals due to its superficial position near the Anatomical Snuffbox.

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
