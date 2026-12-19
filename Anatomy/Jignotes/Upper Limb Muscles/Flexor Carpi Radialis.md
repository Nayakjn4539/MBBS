---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 388
---

# Flexor Carpi Radialis

The flexor carpi radialis is a prominent, superficial muscle located in the anterior compartment of the forearm. It acts primarily as a powerful flexor and abductor of the hand at the wrist.

#### Anatomical Profile

| Feature | Description |
| :--- | :--- |
| **Origin** | Medial epicondyle of humerus (via the common flexor origin) |
| **Insertion** | Bases of the second metacarpal and third metacarpal bones |
| **Nerve Supply** | [[Median nerve]] (Root values: C6, C7) |
| **Primary Actions** | Flexion and abduction (radial deviation) of the wrist joint |

> [!warning] Diagram Alert
> anterior view of the forearm highlighting the origin, course, and insertion of the flexor carpi radialis muscle along with its relation to the radial artery and flexor retinaculum

#### Structural Relations and Topography
*   **Compartment:** It belongs to the superficial layer of the flexor muscles of the forearm, situated between the [[pronator teres]] (laterally) and the [[palmaris longus]] (medially).
*   **Relation to the Flexor Retinaculum:** At the wrist, the tendon of the flexor carpi radialis does *not* pass through the main [[carpal tunnel]]. Instead, it passes through a separate distinct compartment formed by the [[flexor retinaculum]]. Specifically, it runs deep to the superficial slip of the retinaculum and superficial to the deep slip.
*   **Relation to the Radial Artery:** The tendon is a critical surgical and clinical landmark. In the distal forearm, the radial artery lies immediately lateral to the tendon of the flexor carpi radialis, making this the standard site for palpating the radial pulse.

#### Clinical and Surgical Significance
*   **Pulse Palpation:** Because the tendon is easily visible and palpable when the wrist is actively flexed, it serves as the most reliable anatomical guide to locating the radial artery for checking the radial pulse or performing an arterial blood gas puncture.
*   **Tendon Reflexes:** The muscle is a major contributor to wrist flexion, making its tendon a useful landmark during neurological examinations of the median nerve and the C6-C7 spinal segments.
*   **Surgical Landmark:** It is frequently used as a landmark in orthopedic procedures (like the volar approach of Henry to the radius) to safely navigate the anterior forearm without injuring the median nerve.

#### Mnemonic for Superficial Forearm Flexors
To remember the superficial muscles of the anterior forearm from lateral to medial, use the following mnemonic: 
*   ***"Pretti Found Pamela for Fight"***
    *   **P**retti: Pronator teres
    *   **F**ound: Flexor carpi radialis
    *   **P**amela: Palmaris longus
    *   **F**or: [[Flexor carpi ulnaris]]
    *   **F**ight: [[Flexor digitorum superficialis]]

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
