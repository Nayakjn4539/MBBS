---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 308
---

# Lower Triangular Spaces

## Lower Triangular Space

### Definition and Topography
The lower triangular space (often referred to as the triangular interval) is a critical intermuscular space located in the scapular region and the posterior compartment of the arm. It acts as a major anatomical gateway for neurovascular structures leaving the [[axilla]] to enter the posterior aspect of the arm.

> [!warning] Diagram Alert
> boundaries and contents of the lower triangular space along with the quadrangular space and upper triangular space in the scapular region

### Boundaries
The space is diagonally opposite to the upper triangular space and is bounded by the following muscular and bony structures:

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Superior** | Lower border of the teres major muscle |
| **Medial** | Lateral border of the long head of the triceps brachii muscle |
| **Lateral** | Medial border of the shaft of the [[humerus]] |

### Contents
The lower triangular space transmits essential neurovascular structures descending to supply the posterior compartment of the upper limb:
1. **[[Radial nerve]]**: The thickest branch of the posterior cord of the brachial plexus, responsible for the motor innervation of the extensor muscles of the arm and forearm.
2. **Profunda brachii vessels**: Consists of the [[profunda brachii artery]] (the deep artery of the arm) and its accompanying veins.

*Mnemonic to remember the contents of the Lower Triangular Space:*
**"Really Profound!"**
*   **R**eally = **Radial nerve**
*   **Profound** = **Profunda brachii vessels**

### Clinical Anatomy and Applied Aspects
*   **Relationship to the Humerus:** As the radial nerve and profunda brachii vessels traverse the lower triangular space, they immediately enter the radial groove (spiral groove) situated on the posterior surface of the humerus.
*   **Vulnerability in Fractures:** Because these neurovascular structures lie directly against the bone, a fracture of the middle one-third of the humerus (mid-shaft fracture) can severely crush, stretch, or transect the radial nerve and the profunda brachii artery.
*   **Wrist Drop:** A lesion to the radial nerve within this space or the radial groove paralyzes the extensor muscles of the forearm. The cardinal clinical sign of this nerve damage is **wrist drop**, characterized by an inability to actively extend the wrist joint and the [[metacarpophalangeal joints]].
*   **Sensory Deficits:** Due to the level of the injury, the patient will also experience anesthesia or paraesthesia over the lateral aspect of the dorsum of the hand and the dorsal surface of the lateral three-and-a-half digits.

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
