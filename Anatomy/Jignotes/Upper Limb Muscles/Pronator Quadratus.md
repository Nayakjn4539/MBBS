---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 394
---

# Pronator Quadratus

The pronator quadratus is a flat, quadrilateral-shaped muscle situated in the deep layer of the anterior (flexor) compartment of the forearm. 

> [!warning] Diagram Alert
> transverse section of the distal forearm showing the pronator quadratus connecting the distal radius and ulna

#### Anatomical Attachments
The muscle spans transversely across the distal parts of the [[radius]] and [[ulna]]. 
*   **Origin (Medial Attachment):** It arises from the oblique ridge on the lower one-fourth of the anterior surface of the shaft of the ulna, the area medial to it, and a strong aponeurosis that covers the medial third of the muscle.
*   **Insertion (Lateral Attachment):** 
    *   *Superficial fibres:* These fibres pass laterally and distally to insert into the lower one-fourth of the anterior surface and the anterior border of the radius. 
    *   *Deep fibres:* These fibres insert into the triangular area located above the ulnar notch of the radius.

#### Neurovascular Supply
*   **Nerve Supply:** The pronator quadratus is innervated by the [[anterior interosseous nerve]], which is a major branch of the [[median nerve]]. The specific spinal root values for this innervation are the C7 and C8 ventral rami.
*   **Blood Supply:** Its primary arterial supply is derived from the anterior interosseous artery as it passes through the interosseous membrane.

#### Actions and Functional Significance
The muscle performs dual functions based on its fibre arrangement:
1.  **Pronation:** The superficial fibres act as the primary pronator of the forearm.
2.  **Joint Stabilization:** The deep fibres effectively bind the lower ends of the radius and ulna together. In doing so, the muscle functions as a dynamic stabilizer of the distal radio-ulnar joint. These deeper fibres critically oppose the separation of the distal ends of the radius and ulna when an axial load is transmitted directly through the carpus.

#### Important Topographical Relations
*   **Space of Parona:** The forearm space of Parona is a rectangular fascial space situated immediately anterior to (in front of) the pronator quadratus and deep to the long flexor tendons of the forearm. 

#### Summary Table: Pronator Quadratus
| Feature | Description |
| :--- | :--- |
| **Origin** | Oblique ridge on the lower 1/4th of the anterior surface of the ulna and its medial area; strong aponeurosis. |
| **Insertion** | Superficial fibres: Lower 1/4th of anterior surface & border of radius. Deep fibres: Triangular area above ulnar notch. |
| **Innervation** | Anterior interosseous nerve (median nerve branch, C7, C8). |
| **Arterial Supply** | Anterior interosseous artery. |
| **Primary Action** | Pronation of the forearm; dynamic stabilization of the distal radio-ulnar joint. |

***

**Mnemonic for the Deep Muscles of the Anterior Forearm:**
**"P**rofessors **P**ronate **P**erfectly"
*   **P**rofessors = Flexor digitorum **p**rofundus (Lateral half supplied by anterior interosseous nerve)
*   **P**ronate = **P**ronator quadratus (Supplied by anterior interosseous nerve)
*   **P**erfectly = Flexor **p**ollicis longus (Supplied by anterior interosseous nerve)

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
