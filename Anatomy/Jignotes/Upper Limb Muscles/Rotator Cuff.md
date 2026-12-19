---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 379
---

# Rotator Cuff

### Structures Forming the Rotator Cuff

The rotator cuff (or musculotendinous cuff of the shoulder) is a fibrous sheath formed by the flattened tendons of four short scapular muscles that blend with the capsule of the shoulder joint to strengthen it. These muscles arise from the [[scapula]] and insert into the lesser tubercle of humerus and greater tubercle of humerus. 

**Mnemonic to remember the Rotator Cuff Muscles:** 
**SITS** (Clockwise from top):
*   **S** – [[Supraspinatus]]
*   **I** – [[Infraspinatus]]
*   **T** – [[Teres minor]]
*   **S** – [[Subscapularis]]

> [!warning] Diagram Alert
> anatomy of the rotator cuff muscles and their attachment to the humerus

### Origin, Insertion, Nerve Supply, and Action

| Muscle | Origin | Insertion | Nerve Supply | Action |
| :--- | :--- | :--- | :--- | :--- |
| **Supraspinatus** | Medial two-thirds of the supraspinous fossa of the scapula. | Upper (superior) impression on the greater tubercle of humerus. | Suprascapular nerve (C5, C6). | Initiates abduction of arm from 0 to 15 degrees. |
| **Infraspinatus** | Medial two-thirds of the infraspinous fossa of the scapula. | Middle impression on the greater tubercle of humerus. | Suprascapular nerve (C5, C6). | Powerful lateral rotation of arm. |
| **Teres minor** | Upper two-thirds of the dorsal surface of the lateral border of the scapula. | Lowest (inferior) impression on the greater tubercle of humerus. | [[Axillary nerve]] (C5, C6). | Lateral rotation of arm and weak adduction of arm. |
| **Subscapularis** | Medial two-thirds of the subscapular fossa. | Lesser tubercle of humerus. | Upper and lower subscapular nerves (C5, C6, C7). | Powerful medial rotation of arm and adduction of arm. |

*(Note: The nerve to teres minor uniquely bears a pseudoganglion, which is fibrous tissue and fat without any actual neurons.)*

### Core Functions of the Rotator Cuff

*   **Dynamic Stability:** Along with the deltoid muscle, these four muscles constitute a functional couple that stabilizes the head of the humerus within the shallow glenoid cavity. They steady the head of the humerus during various movements of the [[shoulder joint]].
*   **Capsular Reinforcement:** As the tendons cross the shoulder joint, they become flattened and blend with the joint capsule, providing immense strength to it.
*   **Directional Support:** The musculotendinous cuff supports and strengthens the joint anteriorly, superiorly, and posteriorly. 

### Clinical Correlations

#### 1. Inferior Dislocation of Humerus
*   Because the rotator cuff tendons strengthen the capsule of the shoulder joint everywhere except inferiorly, the joint is highly susceptible to inferior dislocation.

#### 2. Rotator Cuff Disease and Impingement Syndrome
*   During abduction of arm, flexion, and medial rotation, the upper surface of the rotator cuff normally impinges under the coraco-acromial arch. 
*   Severe or chronic impingement leads to rotator cuff disease, characterized by a painful arc of movement between 60° and 120° of elevation.
*   The supraspinatus tendon is the most commonly affected tendon due to its location and a localized area of reduced vascularity, which makes it highly prone to partial or complete tears.
*   Degeneration of the supraspinatus tendon can also cause calcification and spontaneous rupture of the tendon.

#### 3. Subacromial Bursitis
*   The subacromial bursa is the largest bursa in the body, lying between the coraco-acromial arch/deltoid muscle and the supraspinatus tendon/greater tubercle. 
*   Inflammation here is usually secondary to the inflammation of the supraspinatus tendon. 
*   **Dawbarn's Sign:** Pressure over the deltoid muscle just below the acromion process elicits pain when the arm is resting by the side. However, when the arm is abducted, the pain disappears because the inflamed subacromial bursa slides deep under the acromion process.

#### 4. Erb's Palsy (Upper Trunk Injury)
*   Damage to the C5 and C6 nerve roots (at Erb's point) directly paralyzes supraspinatus and infraspinatus muscles (supplied by the suprascapular nerve). 
*   This results in the loss of abduction of arm and lateral rotation of arm, contributing to the classic "policeman's tip" or "waiter's tip" hand deformity where the arm hangs by the side, adducted, and medially rotated.

> [!warning] Diagram Alert
> coronal section of the shoulder joint demonstrating the subacromial bursa and supraspinatus tendon impingement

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
