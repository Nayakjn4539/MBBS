---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 297
---

# Elbow Joint

The elbow joint is a complex hinge variety of synovial joint connecting the arm to the forearm. It provides stability and facilitates positioning of the hand in space by allowing flexion and extension.

#### Articulating Surfaces
The joint is formed by the articulations between the lower end of the [[humerus]] and the upper ends of the [[radius]] and [[ulna]]. 

| Bone | Articular Feature | Articulates With |
| :--- | :--- | :--- |
| **Humerus** | Capitulum (rounded lateral projection) | Superior surface of the head of the radius |
| **Humerus** | Trochlea (pulley-shaped medial surface) | Trochlear notch of the ulna |

*Note: The medial edge of the trochlea projects approximately 6 mm further downwards than its lateral edge. This structural asymmetry is responsible for the formation of the carrying angle.*

> [!warning] Diagram Alert
> Anterior and posterior views of the bony articular surfaces of the elbow joint

#### Ligaments and Capsule
The stability of the elbow joint is maintained by the joint capsule and strong collateral ligaments.

*   **Fibrous capsule**: Broad and thin anteriorly and posteriorly (to allow flexion and extension). Proximally, it is attached to the margins of the radial fossa, coronoid fossa, and olecranon fossa of the humerus. The medial and lateral epicondyles remain extracapsular. Distally, it attaches to the coronoid process and olecranon process of the ulna and blends with the annular ligament around the radius. 
*   **Ulnar collateral ligament** (Medial ligament): A strong, triangular band.
    *   *Apex*: Attached to the medial epicondyle of the humerus.
    *   *Base*: Attached to the ulna (anterior band to the coronoid process, posterior band to the olecranon process, and an oblique band connecting the two).
    *   *Relations*: It is crossed by the [[ulnar nerve]] and gives origin to the [[flexor digitorum superficialis]].
*   **Radial collateral ligament** (Lateral ligament): Attached proximally to the lateral epicondyle of the humerus and distally blends seamlessly with the annular ligament of the radius. 

#### Relations of the Elbow Joint
| Aspect | Structures |
| :--- | :--- |
| **Anterior** | [[Brachialis]], [[median nerve]], [[brachial artery]], tendon of the [[biceps brachii]] |
| **Posterior** | [[Triceps brachii]], [[anconeus]], subcutaneous olecranon bursa |
| **Medial** | Ulnar nerve (in the groove behind the medial epicondyle), [[flexor carpi ulnaris]] |
| **Lateral** | [[Extensor carpi radialis brevis]], common extensor origin, [[supinator]] |

#### Blood and Nerve Supply
*   **Blood Supply**: A rich arterial network known as the **anastomoses around the elbow joint**. This links the descending branches of the brachial artery (and [[profunda brachii artery]]) with the recurrent branches of the radial artery and ulnar artery.
*   **Nerve Supply**: Branches from the [[musculocutaneous nerve]], median nerve, [[radial nerve]], and ulnar nerve.

#### Movements and Muscles
The primary movements permitted at this hinge joint are flexion and extension around a transverse axis. 

| Movement | Principal Muscles | Accessory Muscles |
| :--- | :--- | :--- |
| **Flexion** | Brachialis, Biceps brachii, [[Brachioradialis]] | [[Pronator teres]] |
| **Extension** | Triceps brachii (active extension), Gravity (passive extension) | Anconeus |

> **Mnemonic for Flexors of the Elbow:**
> **Three Bs Bend the elBow:**
> 1. **B**rachialis
> 2. **B**iceps brachii
> 3. **B**rachioradialis

#### The Carrying Angle
In the extended anatomical position, the long axis of the forearm deviates laterally from the long axis of the arm, forming the carrying angle.
*   **Normal values**: 10°–15° in males, and >15° in females. 
*   **Function**: Allows the forearms to clear the wider female pelvis when walking and carrying objects. 
*   **Pathology**: An increased angle is termed **cubitus valgus** (which may overstretch the ulnar nerve), while a decreased angle is termed **cubitus varus**.

> [!warning] Diagram Alert
> Illustration of normal carrying angle, cubitus valgus, and cubitus varus

#### Clinical Anatomy
*   **Dislocation of the elbow**: Usually occurs posteriorly, often accompanied by a fracture of the coronoid process. In a normal flexed elbow, the medial epicondyle, lateral epicondyle, and the tip of the olecranon process form an equilateral triangle. In a dislocated elbow, this geometric relationship is lost.
*   **Subluxation of the head of the radius** (*Pulled elbow*): Common in young children whose annular ligament is lax. A sudden longitudinal pull on a pronated forearm causes the radial head to slip out of the annular ligament.
*   **Supracondylar fracture**: A common pediatric fracture caused by a fall on an outstretched hand. The distal humeral fragment displaces posteriorly, making the elbow prominent. This fracture jeopardizes the median nerve and brachial artery, potentially leading to **Volkmann’s ischaemic contracture** (fibrosis and permanent flexion contracture of forearm flexors).
*   **Tennis elbow** (*Lateral epicondylitis*): Characterized by pain and tenderness over the lateral epicondyle. Caused by repetitive microtrauma or degeneration of the common extensor origin, specifically involving the extensor carpi radialis brevis. 
*   **Golfer’s elbow** (*Medial epicondylitis*): Pain over the medial epicondyle resulting from repetitive strain and microtrauma to the common flexor origin.
*   **Student’s elbow** (*Miner's elbow*): Inflammation and effusion of the subcutaneous bursa over the olecranon process, caused by prolonged pressure (e.g., resting the head on flexed elbows during study).
*   **Joint Aspiration**: Distension of the elbow joint by an effusion occurs posteriorly because the capsule is weakest here. Aspiration is safely performed posteriorly on either side of the olecranon process.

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
