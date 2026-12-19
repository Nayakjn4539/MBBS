---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 410
---

# Abductor Pollicis Brevis

The abductor pollicis brevis is a prominent, superficial muscle located in the hand. It is one of the three short muscles that make up the fleshy thenar eminence at the base of the thumb (alongside the [[flexor pollicis brevis]] and the [[opponens pollicis]]). 

#### Origin and Insertion
*   **Origin:** It arises from the tubercle of the scaphoid bone, the crest of the trapezium, and the superficial surface of the [[flexor retinaculum]].
*   **Insertion:** The muscle fibers converge distally and insert into the lateral side of the base of the proximal phalanx of the thumb. It also frequently sends a slip to the lateral side of the extensor hood of the thumb.

> [!warning] Diagram Alert
> anterior view of the palm showing the superficial muscles of the thenar eminence including the abductor pollicis brevis

#### Nerve Supply
*   It is exclusively innervated by the recurrent branch of the median nerve (Root value: C8, T1).

#### Actions
*   **Primary Action:** It draws the thumb anteriorly, abducting it away from the plane of the palm at the carpometacarpal joint and the metacarpophalangeal joint.
*   **Secondary Action:** By positioning the thumb anteriorly and rotating it slightly, it assists in the initial stages of thumb opposition.

#### Summary Table: Abductor Pollicis Brevis
| Feature | Description |
| :--- | :--- |
| **Origin** | Tubercle of the scaphoid bone, crest of the trapezium, and flexor retinaculum |
| **Insertion** | Lateral side of the base of the proximal phalanx of the thumb |
| **Nerve Supply** | Recurrent branch of the median nerve (C8, T1) |
| **Action** | Abduction of the thumb |

#### Clinical Anatomy and Testing
*   **Clinical Testing (Pen Test):** To evaluate the integrity of the abductor pollicis brevis, the patient lays their hand flat on a table with the palm facing upwards. The physician holds a pen or pencil horizontally above the palm. The patient is asked to touch the pen with the tip of their thumb against resistance. If the muscle is paralyzed, the patient cannot lift the thumb vertically to touch the pen.

> [!warning] Diagram Alert
> demonstrating the pen test for the abductor pollicis brevis with a hand flat on a table attempting to touch a pen

*   **Carpal Tunnel Syndrome:** Because the [[median nerve]] passes through the carpal tunnel before giving off its recurrent branch, compression of the nerve in [[carpal tunnel syndrome]] leads to severe motor deficits in the hand. This presents clinically as wasting (atrophy) of the thenar eminence and weakness in thumb abduction and opposition.
*   **Ape Thumb Deformity:** Prolonged paralysis and wasting of the thenar muscles (including the abductor pollicis brevis) result in the thumb falling back into the plane of the other fingers, pulled by the unopposed action of the [[adductor pollicis]] (which is supplied by the [[ulnar nerve]]). This characteristic presentation is known as an ape thumb deformity or ape-like hand.
*   **Trauma Susceptibility:** The recurrent branch of the median nerve lies very superficially as it crosses the base of the thenar eminence, making it highly susceptible to severance in superficial lacerations or knife wounds to the palm.

#### Mnemonic
To easily remember the intrinsic muscles of the hand innervated by the median nerve, use the mnemonic **"The LOAF muscles"**:
*   **L** - [[Lumbricals]] (1st and 2nd)
*   **O** - Opponens pollicis
*   **A** - **Abductor pollicis brevis**
*   **F** - Flexor pollicis brevis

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
