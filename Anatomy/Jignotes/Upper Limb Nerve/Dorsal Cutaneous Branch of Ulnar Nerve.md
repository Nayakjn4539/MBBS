---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 360
---

# Dorsal Cutaneous Branch of Ulnar Nerve

#### Origin and Course
*   **Origin:** Arises from the main trunk of the [[ulnar nerve]] in the forearm, approximately 7.5 cm above the wrist.
*   **Root Value:** Contains sensory fibers primarily derived from the C8 spinal segment.
*   **Course:** The nerve continues distally and winds backwards (dorsally), passing deep to the [[flexor carpi ulnaris]] muscle. 
*   It then perforates the [[deep fascia]] and descends along the medial side of the back of the wrist and the dorsum of hand.

> [!warning] Diagram Alert
> course and cutaneous distribution of the dorsal cutaneous branch of the ulnar nerve on the dorsum of the hand and digits

#### Area of Innervation
The dorsal cutaneous branch is a purely sensory nerve responsible for providing cutaneous innervation to the ulnar aspect of the back of the hand and fingers:
*   **Dorsum of Hand:** Supplies the skin over the medial half (ulnar side) of the dorsum of hand.
*   **Digits:** Supplies the skin over the proximal and middle phalanges of the **medial 2½ digits**.

| Anatomical Region | Sensory Territory Supplied |
| :--- | :--- |
| **Dorsum of Hand** | Medial half (ulnar aspect) |
| **Digits** | Proximal and middle phalanges of the little finger, ring finger, and the ulnar half of the middle finger (medial 2½ digits) |

#### Branching Pattern
Upon reaching the dorsum of hand, the nerve divides into discrete digital branches to supply the fingers:
1.  **Proper digital branch:** Supplies the skin on the medial side of the little finger.
2.  **First common digital branch:** Supplies the adjacent (contiguous) sides of the little finger and the ring finger.
3.  **Second common digital branch:** Supplies the adjacent (contiguous) sides of the ring finger and the middle finger.

#### Important Anatomical Distinctions
*   While the dorsal cutaneous branch supplies the proximal and middle segments of the medial 2½ digits on the dorsum, it **does not** supply the distal tips of the fingers.
*   The nail beds and the skin over the dorsal aspect of the distal phalanges of the **medial 1½ digits** (the entire little finger and the ulnar half of the ring finger) are innervated by the palmar digital branches of the ulnar nerve, which wrap around from the palmar surface.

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
