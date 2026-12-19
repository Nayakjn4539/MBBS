---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 376
---

# Teres Minor

The teres minor is a narrow, elongated muscle of the posterior scapular region. It is a crucial component of the [[rotator cuff]], playing an essential role in the stabilization and movement of the glenohumeral joint.

> [!warning] Diagram Alert
> posterior view of the scapula and proximal humerus showing the origin and insertion of the teres minor, along with the borders of the quadrangular and triangular spaces

#### Origin and Insertion

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Upper two-thirds of a flattened strip of bone on the posterior surface of the [[scapula]], immediately adjacent to the lateral border. |
| **Insertion** | Inferior facet on the posterior surface of the greater tubercle of the [[humerus]]. |

#### Nerve Supply
*   **Innervation:** [[Axillary nerve]] (root value: **C5, C6**). 
*   **Specific Branching:** It is supplied by the posterior branch of the axillary nerve.
*   **Clinical Pearl:** The branch of the axillary nerve supplying the teres minor bears a distinctive pseudoganglion (composed of fibrous tissue and fat, without any true neuronal cell bodies). 

#### Actions
*   **Primary Action:** Lateral rotation of the arm at the glenohumeral joint.
*   **Synergistic Action:** Acts in concert with the other rotator cuff muscles to hold the head of the humerus securely in the glenoid cavity, stabilizing the [[shoulder joint]] during movement.

#### Topographical Relations and Anatomical Spaces
The teres minor forms critical boundaries for several intermuscular spaces in the scapular region, which transmit important neurovascular structures:

*   **Quadrangular Space** 
    *   **Boundary:** The teres minor (along with the capsule of the shoulder joint) forms the **superior boundary**.
    *   **Other boundaries:** [[Teres major]] (inferior), long head of triceps brachii (medial), and surgical neck of humerus (lateral).
    *   **Transmitting Structures:** Axillary nerve and posterior circumflex humeral vessels.
*   **Upper Triangular Space**
    *   **Boundary:** The teres minor forms the **superior boundary**.
    *   **Other boundaries:** Teres major (inferior) and long head of triceps brachii (lateral).
    *   **Transmitting Structures:** Circumflex scapular vessels.
*   **Superficial Relations:** The muscle is largely covered by the [[deltoid]] muscle superficially.

#### Mnemonics
To remember the four muscles that form the rotator cuff and stabilize the shoulder joint, use the acronym **SITS**:
*   **S** - [[Supraspinatus]]
*   **I** - [[Infraspinatus]]
*   **T** - **Teres minor**
*   **S** - [[Subscapularis]]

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
