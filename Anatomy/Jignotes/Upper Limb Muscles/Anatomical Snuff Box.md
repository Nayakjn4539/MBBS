---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 420
---

# Anatomical Snuff Box

The anatomical snuff box is a distinct, small triangular depression located on the posterolateral aspect of the wrist. It becomes prominently visible and palpable when the thumb is fully extended.

> [!warning] Diagram Alert
> Boundaries and contents of the anatomical snuff box showing the tendons, radial artery, and floor bones

#### Boundaries
The boundaries of the anatomical snuff box are formed by the tendons of the prominent muscles of the thumb.

| Boundary | Associated Structures |
| :--- | :--- |
| **Anterior (Lateral)** | Tendon of the [[Abductor pollicis longus]] <br> Tendon of the [[Extensor pollicis brevis]] |
| **Posterior (Medial)** | Tendon of the [[Extensor pollicis longus]] |
| **Superior Limit** | Styloid process of radius |

*Mnemonic for the tendons forming the boundaries from lateral to medial:*
***A**pples **L**ook **E**xtra **B**eautiful, **E**specially **L**arge!*
*   **A**bductor pollicis **L**ongus
*   **E**xtensor pollicis **B**revis
*   **E**xtensor pollicis **L**ongus

#### Roof and Floor
The roof covers the depression superficially, while the floor consists of the underlying bony framework.

*   **Roof:** Formed by the skin and superficial fascia. The roof contains the superficial branch of the [[Radial nerve]] and the origin of the [[Cephalic vein]].
*   **Floor:** Formed sequentially from proximal to distal by the lower end of the [[radius]], the [[Scaphoid]] bone, the [[Trapezium]] bone, and the base of the first metacarpal bone. 

#### Contents
*   **Radial artery:** The primary structure coursing deep within the anatomical snuff box. It travels across the floor of the snuff box to reach the dorsum of the hand before piercing the first dorsal interosseous muscle.

#### Clinical Anatomy
*   **Fracture of scaphoid:** The Scaphoid is the most frequently fractured carpal bone. A fall on an outstretched hand often leads to a scaphoid fracture, which classically presents as severe, localized pain and point tenderness directly within the anatomical snuff box. Because of its retrograde blood supply, proximal fractures of the scaphoid are highly vulnerable to [[avascular necrosis]].
*   **Cephalic vein Cannulation:** The Cephalic vein originates in the anatomical snuff box on the dorsum of the hand and is a highly preferred site for establishing emergency intravenous infusions.
*   **Radial pulse Palpation:** Because the Radial artery lies directly against the hard bony floor of the snuff box (specifically the Scaphoid and Trapezium), a radial pulse can be distinctly palpated in this depression.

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
