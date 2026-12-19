---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 28
---
# Bursa

### **Definition and Function**
A bursa (plural: bursae) is a specialized, fluid-filled sac or lubricating mechanism provided at sites of friction within the body to smoothen movement. 
*   **Origin:** They are formed by the modification of [[connective tissue]].
*   **Composition:** They are lined by a synovial membrane and contain a small amount of viscous fluid that acts as a cushion between moving structures such as bones, muscles, tendons, and skin.

---

### **Classification of Bursae**
Based on their anatomical location and depth, bursae are broadly classified into three main types:

1.  **Subcutaneous Bursae**: Located just deep to the skin, protecting it from underlying bony prominences (e.g., prepatellar bursa).
2.  **Deep Bursae**: Located deep to muscles or tendons, preventing friction between a tendon and a bone, or between two muscles (e.g., suprapatellar bursa).
3.  **Adventitious Bursae**: These are not naturally present but develop (are acquired) over sites of abnormal and prolonged friction or pressure (e.g., a [[bunion]] over the first metatarsal head).

> [!warning] Diagram Alert
> structural cross-section of a typical bursa showing the synovial membrane and overlying structures

---

### **Major Bursae by Anatomical Region**

#### **1. Lower Limb (Knee Region)**
The knee joint is the most complex joint in the body and is surrounded by numerous bursae to facilitate the smooth gliding of its massive extensor apparatus and surrounding tendons.

| Name of Bursa | Location / Characteristics |
| :--- | :--- |
| **Prepatellar bursa** | A subcutaneous bursa lying in front of the lower part of the [[patella]] and the upper part of the [[ligamentum patellae]]. |
| **Subcutaneous infrapatellar bursa** | Lies in front of the lower part of the tibial tuberosity and the lower part of the ligamentum patellae. |
| **Deep infrapatellar bursa** | Located deep to the ligamentum patellae, separating it from the upper anterior surface of the [[tibia]]. |
| **Suprapatellar bursa** | A deep bursa located above the patella, deep to the [[quadriceps femoris]] tendon. It often communicates with the knee joint cavity. |
| **Brodie's bursa** | Located deep to the medial head of the [[gastrocnemius]] and [[semimembranosus]] muscles. It frequently communicates with the knee joint cavity. |
| **Popliteus bursa** | Associated with the tendon of the popliteus muscle. |

> **Mnemonic for Knee Bursae:** 
> **P**eople **S**ometimes **I**gnore **B**ig **P**roblems 
> (*Prepatellar bursa*, *Suprapatellar bursa*, *Infrapatellar bursae*, *Brodie's bursa*, *Popliteus bursa*)

#### **2. Upper Limb (Shoulder & Elbow)**
*   **Subacromial bursa (or Subdeltoid bursa)**: A large bursa situated deep to the deltoid muscle and acromion, and superficial to the supraspinatus tendon and joint capsule. It is essential for frictionless abduction of the shoulder.
*   **Subscapular bursa**: Located deep to the tendon of the subscapularis muscle.
*   **Olecranon bursa**: Located over the subcutaneous posterior surface of the olecranon process of the [[ulna]]. 

#### **3. Upper Limb (Hand and Wrist)**
In the hand, bursae take the form of elongated synovial sheaths wrapping around flexor tendons to prevent wear and tear as they pass through the narrow [[carpal tunnel]].
*   **Ulnar bursa (Common flexor synovial sheath)**: Encloses the long flexor tendons of the fingers ([[flexor digitorum superficialis]] and [[flexor digitorum profundus]]). It extends from proximal to the [[flexor retinaculum]] down into the palm, continuing continuously with the digital synovial sheath of the little finger.
*   **[[Radial bursa]]**: The independent synovial sheath enclosing the tendon of the [[flexor pollicis longus]].

> [!warning] Diagram Alert
> anatomical locations and types of bursae around the knee joint
> [!warning] Diagram Alert
> synovial sheaths and bursae of the hand including ulnar and radial bursa

#### **4. Head and Neck**
*   **Subhyoid bursa**: Located just below the [[hyoid bone]], facilitating the gliding of structures in the anterior midline of the neck.

---

### **Clinical Anatomy and Pathology**

*   **[[Bursitis]]**: Inflammation or pathological enlargement of a bursa caused by undue pressure, friction, trauma, or infection. The localized swelling is usually accompanied by severe pain and restricted movement.
*   **Student's elbow (or Miner's elbow)**: Characterized by an effusion into the bursa over the subcutaneous posterior surface of the olecranon process. It commonly occurs in students who support their heavy heads with their hands on flexed elbows during lectures.
*   **Clergyman's knee**: Inflammation of the subcutaneous infrapatellar bursa due to prolonged kneeling in an upright posture.
*   **Housemaid's knee**: Inflammation of the prepatellar bursa, classically caused by prolonged forward-leaning kneeling.
*   **Semimembranosus bursitis**: Swelling and inflammation of Brodie's bursa at the back of the knee, which can sometimes present clinically as a Baker's cyst.
*   **Bunion / Adventitious bursae**: Develops as an adventitious bursa over a bony prominence due to abnormal friction, most classically seen over the first metatarsal head in the foot due to tight footwear.

---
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
