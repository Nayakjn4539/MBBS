---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 321
---

# Guyon's Canal

> [!warning] Diagram Alert
> boundaries and contents of guyons canal at the wrist

The Guyon's canal, also known as the ulnar canal, is a fibro-osseous canal located on the anteromedial aspect of the wrist. In an adult, it measures approximately 4 cm in length and serves as a critical anatomical passageway allowing the ulnar neurovascular bundle to transit from the forearm into the palm of the hand.

#### Boundaries
The architectural framework of Guyon's canal is defined by specific osseous landmarks of the carpal bones and local fascial thickenings.

| Boundary | Anatomical Structures Forming the Boundary |
| :--- | :--- |
| **Roof (Superficial)** | Superficial part of the [[flexor retinaculum]], [[palmaris brevis]] |
| **Floor (Deep)** | transverse carpal ligament, pisohamate ligament, and distally by the flexor digiti minimi |
| **Ulnar (Medial) Wall** | [[flexor carpi ulnaris]], pisiform bone, [[abductor digiti minimi]] |
| **Radial (Lateral) Wall** | Extrinsic flexor tendons, transverse carpal ligament, hook of hamate |

*Note: The fibrous arcade at the origin of the hypothenar muscles forms the distal limit of the canal.*

#### Contents
The canal exclusively transmits the terminal portions of the ulnar neurovascular bundle. These structures pass superficial to the deep slip of the flexor retinaculum.

*   **[[Ulnar nerve]]**: Travels through the canal and divides into a superficial sensory branch and a deep motor branch at the wrist.
*   **Ulnar artery**: Runs alongside the nerve and contributes to the formation of the [[superficial palmar arch]]. 
*   **Venae comitantes**: The accompanying ulnar veins traveling with the artery.

*Mnemonic for Contents of Guyon's Canal:* **U**ncle **A**rthur **N**eeds **V**acation (**U**lnar **A**rtery, **N**erve, and **V**eins).

#### Clinical Anatomy
> [!warning] Diagram Alert
> sensory loss and clawing deformity in ulnar nerve entrapment at the wrist

Compression or entrapment of the ulnar nerve within this space leads to **Guyon's canal syndrome**. It commonly occurs due to repetitive trauma (such as cycling or using jackhammers), ganglion cysts, or fractures of the hook of hamate or pisiform bone. 

**Key Clinical Features of Ulnar Nerve Injury at the Wrist:**
1.  **Motor Deficits**:
    *   Wasting and loss of the hypothenar eminence.
    *   Paralysis of the palmar interossei and dorsal interossei, resulting in the loss of abduction and adduction of the digits.
    *   **Ulnar claw hand**: Clawing posture affecting primarily the 4th and 5th digits, caused by unopposed extension at the [[metacarpophalangeal joints]] and flexion at the [[interphalangeal joints]].
2.  **Sensory Deficits**:
    *   Sensory loss or paresthesia over the palmar aspect of the medial 1½ digits (the little finger and the medial half of the ring finger).
    *   *Note*: The dorsal aspect of the medial hand is typically spared because the dorsal cutaneous branch of the ulnar nerve branches off in the forearm proximal to Guyon's canal.
3.  **Spared Functions**: 
    *   Flexion of the wrist and the distal interphalangeal joints of the 4th and 5th digits remain completely intact because the flexor carpi ulnaris and the medial half of the [[flexor digitorum profundus]] are innervated by the ulnar nerve proximal to the wrist.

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
