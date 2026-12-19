---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 374
---

# Supraspinatus

### Supraspinatus Muscle

The supraspinatus is a relatively small but crucially important muscle located in the upper back and shoulder region. It occupies the supraspinous fossa of the [[scapula]] and represents a key component of the [[shoulder joint]]'s dynamic stabilization system.

#### Morphological Details and Attachments

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the medial two-thirds of the supraspinous fossa of the scapula. |
| **Insertion** | The muscle fibers converge into a tendon that passes laterally beneath the coracoacromial arch and inserts into the superior/upper impression (facet) on the greater tubercle of the [[humerus]]. |
| **Nerve Supply** | Suprascapular nerve (Root value: C5, C6). |
| **Blood Supply** | Suprascapular artery (a branch of the [[thyrocervical trunk]]). |
| **Primary Action** | Initiates abduction of the arm (from 0° to 15°) and assists the deltoid muscle thereafter. |

> [!warning] Diagram Alert
> diagram showing the posterior view of the scapula and humerus highlighting the origin and insertion of the supraspinatus muscle

#### Anatomical Relations and Structural Context

*   **Tendon Course:** The tendon of the supraspinatus passes directly over the superior aspect of the shoulder joint (glenohumeral joint). It blends intimately with the fibrous capsule of the joint, reinforcing it superiorly.
*   **Bursal Relationship:** As the tendon passes beneath the coracoacromial arch, it is separated from the arch by the subacromial bursa (also known as the subdeltoid bursa). This bursa is critical for reducing friction during shoulder movements.
*   **Innervation Pathway:** The suprascapular nerve passes through the suprascapular notch (under the superior transverse scapular ligament) to innervate the muscle. The suprascapular artery typically passes *over* the ligament.

> **Mnemonic for Suprascapular Vessels and Nerve:**
> *Army (Artery) goes over the bridge; Navy (Nerve) goes under the bridge.*
> (The "bridge" is the superior transverse scapular ligament).

#### Functional Biomechanics

**1. Rotator Cuff Mechanism**
The supraspinatus forms the superior component of the [[rotator cuff]] (or musculotendinous cuff). Along with its counterparts, it works as a dynamic stabilizer of the highly mobile but unstable shoulder joint. 
*   It pulls the head of the humerus medially toward the glenoid cavity, steadying it securely during movements of the upper limb.

> **Mnemonic for the Rotator Cuff Muscles (SITS):**
> *   **S** – Supraspinatus
> *   **I** – [[Infraspinatus]]
> *   **T** – [[Teres minor]]
> *   **S** – [[Subscapularis]]

**2. Initiation of Abduction**
The supraspinatus is responsible for the initial phase of shoulder abduction (the first 0 to 15 degrees). It stabilizes the humeral head against the upward pull of the deltoid muscle, allowing the deltoid to effectively abduct the arm from 15 degrees up to 90 degrees.

> [!warning] Diagram Alert
> flowchart showing the sequence of shoulder abduction with corresponding muscles: supraspinatus (0-15 degrees), deltoid (15-90 degrees), and trapezius/serratus anterior (beyond 90 degrees)

#### Clinical Anatomy and Pathology

*   **Supraspinatus Tendinitis and Rupture:** 
    Because the supraspinatus tendon is subjected to immense friction and mechanical stress beneath the coracoacromial arch, it frequently undergoes degenerative changes. This can lead to localized calcification and, in severe cases, spontaneous rupture of the tendon. 
*   **Subacromial Bursitis:** 
    Inflammation of the supraspinatus tendon often spreads to the overlying subacromial bursa, causing subacromial bursitis (or subdeltoid bursitis). 
    *   *Dawbarn’s sign:* Pressure over the deltoid muscle just below the acromion process elicits pain when the arm is resting by the side. However, when the arm is abducted, the bursa slips underneath the acromion, and the pain upon pressure disappears.
*   **Suprascapular Nerve Entrapment:** 
    A complete lesion or entrapment of the suprascapular nerve at the suprascapular foramen (notch) results in paralysis of the supraspinatus and infraspinatus muscles. The hallmark clinical presentation is an **inability to initiate abduction** of the arm and weakened lateral rotation. 
*   **Clinical Testing:**
    To isolate and test the function of the supraspinatus, the patient is asked to actively initiate abduction of the arm against resistance applied by the physician during the first 15 degrees of movement.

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
