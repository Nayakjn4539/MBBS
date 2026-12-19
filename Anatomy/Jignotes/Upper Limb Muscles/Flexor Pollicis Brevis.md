---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 411
---

# Flexor Pollicis Brevis

> [!warning] Diagram Alert
> Anatomical illustration of the palmar aspect of the hand showing the flexor retinaculum, median nerve, and the distinct muscles of the thenar eminence including the flexor pollicis brevis

#### Anatomical Attachments and Function
| Feature | Description |
| :--- | :--- |
| **Origin** | Arises primarily from the [[flexor retinaculum]] and the tubercle of the trapezium. |
| **Insertion** | Inserts into the lateral side of the base of the proximal phalanx of the thumb and provides attachments to the lateral side of the extensor hood. A sesamoid bone is frequently present within the inserting tendon at the metacarpophalangeal joint. |
| **Nerve Supply** | The superficial part is innervated by the recurrent branch of the median nerve (C8, T1). The deep head is frequently supplied by the deep branch of the ulnar nerve. |
| **Action** | Powerfully flexes the thumb at the metacarpophalangeal joint and the carpometacarpal joint. It plays a crucial role in gripping and opposing the thumb against the other digits. |

#### Clinical Anatomy

*   **[[Carpal Tunnel Syndrome]] (CTS)**: The [[median nerve]] passes through the [[carpal tunnel]] deep to the flexor retinaculum. Compression of the nerve in this confined space directly affects the recurrent branch of the median nerve, causing weakness, motor loss, and marked atrophy of the thenar eminence, which prominently includes the flexor pollicis brevis.
*   **Ape Thumb Deformity**: A characteristic anatomical presentation resulting from severe median nerve paralysis. The wasting of the [[thenar muscles]] causes the thumb to fall flat and align in the same plane as the rest of the fingers, leading to a profound loss of thumb opposition and flexion.
*   **Vulnerability to Lacerations**: The recurrent branch of the median nerve is located very superficially near the base of the thenar eminence. It can be easily severed in superficial knife wounds or glass cuts to the palm, leading to immediate denervation and paralysis of the flexor pollicis brevis.

#### Helpful Mnemonics

**LOAF** (Intrinsic hand muscles supplied by the median nerve):
*   **L** - [[Lumbricals]] (1st and 2nd)
*   **O** - [[Opponens pollicis]]
*   **A** - [[Abductor pollicis brevis]]
*   **F** - **Flexor pollicis brevis**

**A OF A** (Muscles of the thumb region from superficial/lateral to deep/medial):
*   **A** - Abductor pollicis brevis
*   **O** - Opponens pollicis
*   **F** - **Flexor pollicis brevis**
*   **A** - [[Adductor pollicis]] (Notably, this last muscle is supplied by the [[ulnar nerve]])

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
