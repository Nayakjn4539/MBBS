---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 417
---

# Lumbricals

### Lumbricals of the Hand

The lumbrical muscles are four small, worm-like intrinsic muscles of the hand. They are unique in the human body because they are **"link muscles"**—meaning they both originate from and insert into tendons, having no direct bony attachments. They act as a critical mechanical link between the long flexor tendons and the extensor mechanism of the digits.

> [!warning] Diagram Alert
> illustration showing the palmar view of the hand with the four lumbrical muscles originating from the flexor digitorum profundus tendons and inserting into the dorsal digital expansions

#### Morphology and Arrangement
*   There are four lumbrical muscles, numbered 1 to 4 from the lateral (radial) to the medial (ulnar) side.
*   **Pennate Architecture:** 
    *   The **1st and 2nd lumbricals** are *unipennate* (arising from a single tendon).
    *   The **3rd and 4th lumbricals** are *bipennate* (arising from adjacent sides of two tendons).
*   They course anterior to the deep transverse metacarpal ligaments and pass on the lateral (radial) side of the corresponding [[metacarpophalangeal joints]].

#### Origin, Insertion, and Nerve Supply

| Muscle | Origin | Insertion | Nerve Supply |
| :--- | :--- | :--- | :--- |
| **First Lumbrical** | Lateral (radial) side of the [[flexor digitorum profundus]] tendon of the index finger (2nd digit) | Lateral side of the [[dorsal digital expansion]] of the index finger | [[Median nerve]] (C8, T1) |
| **Second Lumbrical** | Lateral (radial) side of the flexor digitorum profundus tendon of the middle finger (3rd digit) | Lateral side of the dorsal digital expansion of the middle finger | Median nerve (C8, T1) |
| **Third Lumbrical** | Adjacent sides of the flexor digitorum profundus tendons of the middle and ring fingers (3rd & 4th digits) | Lateral side of the dorsal digital expansion of the ring finger | Deep branch of the [[ulnar nerve]] (C8, T1) |
| **Fourth Lumbrical** | Adjacent sides of the flexor digitorum profundus tendons of the ring and little fingers (4th & 5th digits) | Lateral side of the dorsal digital expansion of the little finger | Deep branch of the ulnar nerve (C8, T1) |

#### Actions of the Lumbricals
Because the lumbricals cross the palmar aspect of the metacarpophalangeal joints and insert onto the dorsal aspect of the [[interphalangeal joints]] via the dorsal digital expansion, their contraction produces a highly specific combined movement:
1.  **Flexion** of the metacarpophalangeal joints (MCP).
2.  **Extension** of the proximal and distal interphalangeal joints (PIP and DIP).

> **Mnemonic for Lumbrical Action:**
> The lumbricals' action is to hold a pea or hold a book. When you flex the MCP joints and extend the IP joints, your hand and fingers make an **"L" shape**—**L** is for **Lumbrical**.

> **Mnemonic for Median Nerve Supply in the Hand:**
> Remember the **LOAF** muscles innervated by the median nerve:
> *   **L** - Lumbrical muscles (1st and 2nd)
> *   **O** - [[Opponens pollicis]]
> *   **A** - [[Abductor pollicis brevis]]
> *   **F** - [[Flexor pollicis brevis]]
> *(All other intrinsic muscles of the hand, including the 3rd and 4th lumbricals, are supplied by the ulnar nerve).*

#### Clinical Anatomy

*   **Complete Claw Hand:** Loss of lumbrical and interosseous muscle function (typically due to combined median and ulnar nerve lesions, or a lower trunk brachial plexus injury like Klumpke's paralysis) results in a claw hand deformity. Because the lumbricals normally flex the MCP and extend the IP joints, their paralysis leads to the exact opposite: **hyperextension at the MCP joints** and **flexion at the IP joints**.
*   **Ulnar Claw Hand:** If only the ulnar nerve is injured, the 3rd and 4th lumbricals are paralyzed. This results in clawing restricted primarily to the ring and little fingers (ulnar paradox applies here depending on the level of the lesion).
*   **Surgical Spaces and Infection Spread:** The lumbrical tendons travel through anatomical tunnels known as **lumbrical canals**. 
    *   The first lumbrical canal communicates proximally with the [[thenar space]].
    *   The second, third, and fourth lumbrical canals communicate proximally with the [[midpalmar space]].
    *   Distally, these canals communicate with the fascial web spaces of the fingers. Infections in the web spaces (e.g., a localized abscess) can easily track proximally via the lumbrical canals and infect the deep palmar spaces of the hand.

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
