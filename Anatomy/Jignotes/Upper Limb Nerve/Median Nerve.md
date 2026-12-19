---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 354
---

# Median Nerve

**Root Value:** C5, C6, C7, C8, and T1.

**Formation:** It is formed in the [[axilla]] by the fusion of two roots:
*   Lateral root of median nerve (C5, C6, C7) arising from the lateral cord of the brachial plexus.
*   Medial root of median nerve (C8, T1) arising from the medial cord of the brachial plexus. 

The medial root crosses the [[axillary artery]] anteriorly to join the lateral root. 

### Course and Relations

> [!warning] Diagram Alert
> Course and relations of the median nerve from axilla to the hand

*   **Axilla:** The median nerve runs on the lateral side of the axillary artery.
*   **Arm:** It continues on the lateral side of the [[brachial artery]] until the middle of the arm, where it crosses anterior to the artery to lie on its medial side. It descends without giving any muscular branches in the arm.
*   **Cubital Fossa:** It is the most medial structure in the [[cubital fossa]]. It leaves the fossa by passing between the two heads of the [[pronator teres]] muscle.
*   **Forearm:** It descends in the midline of the forearm (hence the name "median") between the [[flexor digitorum superficialis]] and the [[flexor digitorum profundus]]. It is adherent to the deep surface of the flexor digitorum superficialis. 
*   **Wrist:** Just proximal to the wrist, it becomes superficial, lying deep and lateral to the tendon of the [[palmaris longus]] and medial to the [[flexor carpi radialis]] tendon.
*   **Hand:** It passes deep to the [[flexor retinaculum]] through the [[carpal tunnel]] to enter the palm, where it terminates by dividing into terminal muscular and cutaneous branches.

### Branches and Distribution

| Region | Type of Branch | Structures Supplied |
| :--- | :--- | :--- |
| **Arm** | Vascular & Articular | Sympathetic fibers to the brachial artery; articular branches to the [[elbow joint]]. |
| **Forearm** | Muscular (Direct) | Pronator teres, flexor carpi radialis, palmaris longus, and flexor digitorum superficialis. |
| | Muscular (via [[anterior interosseous nerve]]) | [[Flexor pollicis longus]], lateral half of flexor digitorum profundus (supplying digits 2 and 3), and [[pronator quadratus]]. |
| | Cutaneous | Palmar cutaneous branch of median nerve (arises 3.5–6 cm proximal to the wrist, passes *superficial* to the flexor retinaculum) supplies the skin over the lateral two-thirds of the palm and thenar eminence. |
| **Hand** | Muscular (recurrent branch of median nerve) | Supplies the **LOAF** muscles of the hand: First and second [[lumbricals]], [[opponens pollicis]], [[abductor pollicis brevis]], and [[flexor pollicis brevis]]. |
| | Cutaneous | Palmar digital branches supply the palmar skin of the lateral 3½ digits and the dorsal skin of their distal phalanges (including the nail beds). |

### Clinical Anatomy and Nerve Lesions

#### [[Carpal Tunnel Syndrome]] (CTS)
Compression of the median nerve within the fibro-osseous carpal tunnel beneath the flexor retinaculum.
*   **Motor Loss:** Wasting of the thenar eminence causing an ape-like hand or monkey-like thumb deformity. Loss of opposition of the thumb.
*   **Sensory Loss:** Hypoaesthesia, numbness, or tingling over the palmar aspect of the lateral 3½ digits. 
*   **Sensory Sparing:** Sensation over the thenar eminence is spared because the palmar cutaneous branch of median nerve arises in the forearm and travels superficial to the flexor retinaculum.

#### Lesions Above the Elbow (e.g., [[Supracondylar fracture of humerus]])
*   **Motor Loss:** Complete loss of pronation of the forearm. Weak wrist flexion (accompanied by ulnar deviation because the [[flexor carpi ulnaris]], supplied by the [[ulnar nerve]], pulls the hand medially).
*   **Hand of Benediction (or Pointing Index):** When the patient attempts to make a fist, the index and middle fingers remain extended due to the paralysis of the lateral half of the flexor digitorum profundus and the flexor digitorum superficialis.
*   **Sensory Loss:** Complete loss of sensation over the lateral 3½ digits and the lateral two-thirds of the palm.

#### Anterior Interosseous Nerve Syndrome
*   Entrapment or injury of the anterior interosseous nerve in the forearm.
*   **Clinical Sign:** The patient cannot make an "OK" sign because of the loss of flexion at the interphalangeal joint of the thumb and the distal interphalangeal joint of the index finger.
*   **Sensory Loss:** None, as it is a purely motor nerve.

### Mnemonics and Nicknames

*   **Cubital Fossa Contents (Medial to Lateral):** **MBBR**
    *   **M**edian nerve
    *   **B**rachial artery
    *   **B**iceps brachii tendon
    *   **R**adial nerve
*   **Intrinsic Hand Muscles Supplied by Median Nerve:** **LOAF**
    *   **L**umbricals (1st and 2nd)
    *   **O**pponens pollicis
    *   **A**bductor pollicis brevis
    *   **F**lexor pollicis brevis
*   **Common Nicknames:** The median nerve is historically referred to as the **"Labourer's nerve"** because it controls the coarse movements of the forearm flexors, and the **"Eye of the hand"** because of its extensive and critical sensory supply to the palm and functioning digits.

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
