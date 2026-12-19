---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 375
---

# Infraspinatus

### Infraspinatus Muscle

The infraspinatus muscle is a thick, triangular muscle that occupies the chief part of the posterior surface of the [[scapula]]. It is a crucial component of the [[rotator cuff]] (or musculotendinous cuff), which provides dynamic stability to the [[shoulder joint]].

> [!warning] Diagram Alert
> origin and insertion of the infraspinatus muscle on the posterior aspect of scapula and humerus

#### Attachments, Innervation, and Action
The primary anatomical features of the infraspinatus are summarized below:

| Feature | Description |
| :--- | :--- |
| **Origin** | Medial two-thirds of the infraspinous fossa of the scapula. |
| **Insertion** | Middle impression on the greater tubercle of the [[humerus]]. |
| **Nerve Supply** | Suprascapular nerve (root value: C5, C6). |
| **Primary Actions** | • Powerful lateral rotation of the arm at the shoulder joint.<br>• Along with other short scapular muscles, it steadies the head of the humerus in the glenoid cavity during movements of the upper limb. |

#### Anatomical Relations and Key Features
*   **Rotator Cuff Contribution:** The tendon of the infraspinatus blends with the posterior aspect of the fibrous capsule of the shoulder joint, providing posterior stability and preventing superior or posterior dislocation of the humeral head.
*   **Arterial Supply & Anastomosis:** The muscle covers the infraspinous fossa where a rich arterial network is formed. The anastomosis around the scapula in this fossa is primarily formed by the suprascapular artery and the circumflex scapular artery.
*   **Bursae:** A [[bursa]] (the infraspinatus bursa) often separates the tendon of the infraspinatus from the neck of the scapula and the capsule of the shoulder joint.

#### Clinical Anatomy
*   **Rotator Cuff Tears:** The tendon of the infraspinatus can be torn (along with the [[supraspinatus]]) in severe rotator cuff injuries, leading to weakness in lateral rotation and pain around the greater tubercle.
*   **Suprascapular Nerve Entrapment:** Damage or compression of the suprascapular nerve (often at the suprascapular notch or spinoglenoid notch) leads to paralysis or atrophy of the infraspinatus and supraspinatus, severely limiting shoulder abduction and lateral rotation. 

#### Mnemonic
To remember the four muscles of the rotator cuff, use the mnemonic **SITS**:
*   **S** – Supraspinatus
*   **I** – **Infraspinatus**
*   **T** – [[Teres minor]]
*   **S** – [[Subscapularis]]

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
