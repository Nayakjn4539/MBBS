---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 292
---

# Shoulder Joint

### Shoulder Joint (Scapulohumeral Joint)

The shoulder joint is a highly mobile, ball-and-socket variety of synovial joint that connects the upper limb to the pectoral girdle. It enjoys the greatest freedom of mobility of any joint in the human body, but this wide range of movement comes at the cost of its overall stability.

#### Articular Surfaces
*   The joint is formed by the articulation between the large, spherical head of the humerus and the relatively shallow glenoid cavity (or glenoid fossa) of the [[scapula]].
*   The head of the humerus is approximately four times larger than the glenoid cavity, which primarily accounts for the joint's extensive mobility and inherent mechanical instability.

> [!warning] Diagram Alert
> Anterolateral view of the shoulder joint showing the articular surfaces of the humeral head and the glenoid cavity along with the associated ligaments

#### Capsule and Ligaments
The stability of the shoulder joint relies more heavily on the surrounding rotator cuff muscles than on its ligaments. The primary ligaments and capsular components include:
1.  **Fibrous capsule:** It attaches to the glenoid margin and the anatomical neck of the humerus. It is relatively lax to allow for mobility but is structurally reinforced by the tendons of the musculotendinous cuff (rotator cuff).
2.  **Glenohumeral ligaments:** These consist of the **superior**, **middle**, and **inferior glenohumeral ligaments** which thicken the anterior aspect of the joint capsule.
3.  **Coracohumeral ligament:** A strong band that reinforces the superior aspect of the capsule.
4.  **Transverse humeral ligament:** This ligament bridges the intertubercular sulcus (bicipital groove) between the greater and lesser tubercles, holding the tendon of the long head of the [[biceps brachii]] firmly in place.
5.  **Glenoid labrum:** A fibrocartilaginous ring attached to the margin of the glenoid cavity, which deepens the articular socket.
6.  **Coracoacromial ligament:** Forms a protective coracoacromial arch over the joint, preventing superior displacement of the humeral head.

#### Intracapsular Structures
*   The tendon of the long head of the biceps brachii is unique as it is intracapsular. It passes through the intertubercular sulcus, enters the joint cavity, and attaches to the supraglenoid tubercle of the scapula, becoming continuous with the labrum glenoidale.

#### Bursae Around the Joint
Several fluid-filled sacs reduce friction between the moving structures around the shoulder joint:
*   **Subacromial bursa (or subdeltoid bursa):** Located between the acromion process/coracoacromial ligament and the supraspinatus tendon. It permits the smooth motion of the deltoid muscle over the joint.
*   **Subscapularis bursa:** Lies deep to the subscapularis muscle and typically communicates directly with the joint cavity.
*   **Infraspinatus bursa:** Lies deep to the infraspinatus muscle and may also communicate with the joint cavity.

#### Blood and Nerve Supply
*   **Blood Supply:** Derived from the anterior circumflex humeral vessels, posterior circumflex humeral vessels, suprascapular vessels, and subscapular vessels.
*   **Nerve Supply:** Provided by the [[axillary nerve]], [[musculocutaneous nerve]], and suprascapular nerve.

#### Movements and Muscles
The wide range of movements at the shoulder joint is significantly amplified by concurrent movements of the shoulder girdle.

| Movement | Principal Muscles |
| :--- | :--- |
| **Abduction** | [[Deltoid]] (middle fibers), [[supraspinatus]] (initiates abduction from 0°-15°) |
| **Adduction** | [[Pectoralis major]], [[latissimus dorsi]], [[teres major]], [[coracobrachialis]] |
| **Flexion** | Pectoralis major (clavicular part), deltoid (anterior fibers), coracobrachialis |
| **Extension** | Deltoid (posterior fibers), latissimus dorsi, teres major |
| **Medial Rotation** | [[Subscapularis]], latissimus dorsi, teres major, pectoralis major, deltoid (anterior fibers) |
| **Lateral Rotation** | [[Infraspinatus]], [[teres minor]], deltoid (posterior fibers) |

*Mnemonic for Rotator Cuff Muscles:*
**SITS**
*   **S**upraspinatus
*   **I**nfraspinatus
*   **T**eres minor
*   **S**ubscapularis

#### Clinical Anatomy
*   **Inferior Dislocation of the Shoulder:** The shoulder joint is well-supported by short muscles on all sides except inferiorly. Because this inferior aspect is unprotected, the head of the humerus most commonly dislocates inferiorly (subglenoid dislocation).
*   **[[Frozen Shoulder]] (Adhesive Capsulitis):** A painful condition typically affecting patients between 40–60 years of age. Pathologically, the two layers of the synovial membrane become adherent. Clinically, it presents as progressive stiffness and restriction of all movements, particularly external (lateral) rotation, abduction, and medial rotation.
*   **Shoulder Tip Pain:** Irritation of the peritoneum underlying the diaphragm (e.g., from an intra-abdominal pathology) causes referred pain to the shoulder tip. This happens because the [[phrenic nerve]] (supplying the diaphragmatic peritoneum) and the supraclavicular nerves (supplying the skin of the shoulder) share the same spinal root values (**C3, C4**).
*   **Optimum Attitude for Treatment:** To prevent debilitating ankylosis following a disease of the shoulder joint, the joint is typically immobilized in an "optimum position" where the arm is abducted by 45°–90°.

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
