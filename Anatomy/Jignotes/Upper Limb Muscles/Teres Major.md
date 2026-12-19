---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 377
---

# Teres Major

### Teres Major Muscle

> [!warning] Diagram Alert
> posterior view of the scapula and humerus showing the origin and insertion of the teres major muscle

#### Origin and Insertion
*   **Origin:** The teres major originates from an oval area on the posterior surface of the inferior angle of the scapula and the lower part of the lateral border of the scapula.
*   **Insertion:** The muscle fibers travel anteriorly to insert into the medial lip of the intertubercular sulcus (also known as the bicipital groove) on the anterior surface of the [[humerus]].

*Mnemonic for the insertions at the intertubercular sulcus:* **"Lady between 2 majors"**. 
*   **Lateral lip:** [[Pectoralis major]].
*   **Floor:** [[Latissimus dorsi]] (the "Lady").
*   **Medial lip:** Teres major.

#### Nerve Supply
*   The teres major is innervated by the inferior subscapular nerve (also referred to as the lower subscapular nerve). 
*   This nerve carries fibers originating from spinal segments C5, C6, and C7.

#### Actions
The teres major acts directly on the glenohumeral joint (shoulder joint) to execute the following movements:
*   **Medial rotation** of the arm.
*   **Extension** of the arm.
*   **Adduction** of the arm.

#### Topographical and Clinical Importance
The teres major is a critical anatomical landmark in the upper limb, participating in the formation of several key regional boundaries:

**1. Posterior Wall of the Axilla**
*   Together with the [[subscapularis]] and the latissimus dorsi, the teres major forms the posterior wall and the posterior fold of the [[axilla]].

**2. Intermuscular Spaces of the Shoulder**
The teres major acts as a defining border for three vital anatomical spaces through which major neurovascular structures pass:

| Space | Boundary formed by Teres Major | Other Boundaries | Major Contents |
|---|---|---|---|
| **Quadrangular space** | Inferiorly | Superiorly: [[Teres minor]]; Medially: Long head of triceps brachii; Laterally: Surgical neck of humerus. | [[Axillary nerve]] and posterior circumflex humeral vessels. |
| **Upper triangular space** | Inferiorly | Superiorly: Teres minor; Base (Laterally): Long head of triceps brachii. | Circumflex scapular vessels. |
| **Lower triangular space** | Superiorly | Medially: Long head of triceps brachii; Laterally: Medial border of humerus. | [[Radial nerve]] and profunda brachii vessels. |

**3. Vascular Landmark**
*   The lower border of the teres major muscle serves as a major transition landmark for the vascular system of the upper limb; it marks the termination of the [[axillary artery]] and its direct continuation as the [[brachial artery]].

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
