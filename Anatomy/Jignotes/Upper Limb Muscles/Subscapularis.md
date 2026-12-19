---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 378
---

# Subscapularis

### Subscapularis Muscle

> [!warning] Diagram Alert
> Anterior view of the scapula showing the origin of the subscapularis muscle and its insertion on the proximal humerus

The subscapularis is a large, triangular, and multipennate muscle that fills the subscapular fossa of the [[scapula]]. It is a crucial component of the upper limb musculature and serves as the largest and strongest muscle of the [[rotator cuff]].

#### Attachments, Innervation, and Blood Supply

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the medial two-thirds of the subscapular fossa on the costal (anterior) surface of the scapula. |
| **Insertion** | The fibers converge to form a tendon that inserts into the lesser tubercle of the [[humerus]]. A portion of the tendon blends with the anterior capsule of the [[shoulder joint]]. |
| **Nerve Supply** | Upper subscapular nerve and lower subscapular nerve. These are branches from the posterior cord of the brachial plexus (root values: C5, C6, and sometimes C7). |
| **Arterial Supply** | Primarily supplied by the subscapular artery, which is the largest branch of the third part of the [[axillary artery]]. |

#### Actions
*   **Primary Action:** It is the chief medial rotator (internal rotator) of the arm at the glenohumeral joint.
*   **Joint Stabilization:** As a vital rotator cuff muscle, it provides dynamic stability to the shoulder joint. It actively holds the head of humerus securely within the shallow glenoid cavity during upper limb movements, preventing anterior and superior displacement.
*   **Secondary Actions:** It assists in adduction and extension of the arm at the shoulder joint.

#### Important Anatomical Relations
*   **Boundaries of the [[Axilla]]:** The subscapularis forms the major superior portion of the posterior wall of the axilla. It sits directly above the [[teres major]] and the [[latissimus dorsi]], which form the inferior portion of this wall. 
*   **Subscapular Bursa:** A large bursa, known as the subtendinous bursa of subscapularis, separates the muscle's tendon from the neck of the scapula. This bursa frequently communicates directly with the synovial cavity of the shoulder joint via a natural opening in the anterior aspect of the fibrous joint capsule.
*   **Intermuscular Spaces:** When viewed from the anterior aspect, the inferior border of the subscapularis forms the superior boundary of both the quadrangular space and the upper triangular space.

#### Clinical Anatomy
*   **Rotator Cuff Injury:** While the [[supraspinatus]] is the most frequently torn muscle of the rotator cuff, the subscapularis tendon can also be torn, typically due to traumatic anterior shoulder dislocations, forceful external rotation against resistance, or heavy lifting. 
*   **Clinical Testing:** The integrity and strength of the subscapularis are clinically evaluated using specific orthopedic tests such as the **"Lift-off test"** (Gerber's test) or the **"Belly-press test"**, which isolate and assess the power of medial rotation of the shoulder joint.

#### Mnemonic

To easily remember the four muscles that form the rotator cuff, use the acronym **SITS**:
*   **S** - Supraspinatus
*   **I** - [[Infraspinatus]]
*   **T** - [[Teres minor]]
*   **S** - **Subscapularis**

*(Note: The subscapularis is the only SITS muscle that attaches anteriorly to the lesser tubercle, whereas the other three attach posteriorly and superiorly to the greater tubercle).*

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
