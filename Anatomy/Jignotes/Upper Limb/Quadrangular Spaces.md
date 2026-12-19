---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 306
---

# Quadrangular Spaces

### Quadrangular Space of the Upper Limb

The quadrangular space (also known as the space of Velpeau) is a critical anatomical, intermuscular gap located in the posterior scapular region. It serves as a vital neurovascular conduit allowing structures to pass from the anterior axillary region to the posterior aspect of the [[shoulder joint]] and arm.

#### Boundaries
The space is bounded by four distinct anatomical structures forming a quadrangle. 

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Superior** | Anteriorly: [[subscapularis]] <br> Posteriorly: Lower border of the [[teres minor]] <br> Capsular contribution: Inferior capsule of the shoulder joint |
| **Inferior** | Superior border of the [[teres major]] |
| **Medial** | Lateral border of the long head of triceps brachii |
| **Lateral** | Medial aspect of the surgical neck of humerus |

> [!warning] Diagram Alert
> boundaries and contents of the quadrangular space showing the related muscles and the traversing neurovascular bundle

#### Contents
The structures passing obliquely through this space are essential for the motor and sensory innervation, as well as the vascular supply, of the [[deltoid]] region.

*   **[[axillary nerve]]** (also called the circumflex nerve): A major branch of the posterior cord of the brachial plexus (root value C5, C6).
*   **posterior circumflex humeral artery**: A branch of the third part of the [[axillary artery]].
*   **posterior circumflex humeral vein**: A tributary that eventually drains into the [[axillary vein]].

***Mnemonic for the boundaries of the Quadrangular Space:***
*To remember the borders, think of **"Two Teres, a Triceps, and a Humerus"**:*
*   *Top:* **T**eres minor
*   *bo**TT**om:* **T**eres major
*   *Medial:* **T**riceps (Long head)
*   *Lateral:* **H**umerus (Surgical neck)

---

### Clinical Anatomy and Applied Aspects

#### 1. Vulnerability to Trauma
Due to its direct lateral relation to the bone, the neurovascular bundle within the quadrangular space is highly susceptible to injury. The two most common clinical scenarios include:
*   **Fracture** of the surgical neck of humerus.
*   **Inferior dislocation** of the head of humerus (often resulting from trauma to an abducted shoulder joint).

#### 2. [[Axillary Nerve Injury]]
Damage to the axillary nerve within this space yields classic clinical signs:
*   **Motor Deficit:** Paralysis of the deltoid and teres minor. The patient will present with an inability to initiate and maintain **abduction of the arm** beyond the first 15 degrees (up to 90 degrees). 
*   **Sensory Deficit:** Loss of cutaneous sensation over the lower half of the deltoid. This specific area of anesthesia is clinically referred to as the **regimental badge area** or **sergeant's patch**.
*   **Deformity:** Over time, loss of innervation leads to the atrophy of the deltoid, resulting in the loss of the normal rounded contour of the shoulder, giving it a flattened appearance.

#### 3. Quadrangular Space Syndrome
This is a rare condition characterized by the compression of the axillary nerve and the posterior circumflex humeral artery within the space.
*   **Causes:** Hypertrophy of the surrounding muscles (commonly seen in athletes like weightlifters or pitchers), fibrous bands, or cysts.
*   **Symptoms:** Intermittent, poorly localized shoulder pain, exacerbated by active abduction and external rotation, accompanied by point tenderness over the quadrangular space.

---

### High-Yield Comparison: Intermuscular Spaces of the Scapular Region

For exam readiness, it is crucial to differentiate the quadrangular space from its neighboring intermuscular spaces.

| Space | Key Boundaries | Major Contents |
| :--- | :--- | :--- |
| **Quadrangular space** | teres minor (sup), teres major (inf), long head of triceps brachii (med), surgical neck of humerus (lat) | axillary nerve, posterior circumflex humeral vessels |
| **Upper triangular space** | teres minor (sup), teres major (inf), long head of triceps brachii (lat) | circumflex scapular vessels |
| **Lower triangular space** | teres major (sup), long head of triceps brachii (med), shaft of humerus (lat) | [[radial nerve]], profunda brachii vessels |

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
