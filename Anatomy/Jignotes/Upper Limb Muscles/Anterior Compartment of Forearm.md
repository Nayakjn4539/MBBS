---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 386
---

# Anterior Compartment of Forearm

The anterior compartment of forearm, also known as the flexor compartment, contains muscles that primarily act to flex the wrist joint, flex the digits, and pronate the forearm. This compartment contains a total of eight muscles which are classically divided into a **superficial group** (five muscles) and a **deep group** (three muscles).

> [!warning] Diagram Alert
> Transverse section of the anterior compartment of the forearm showing superficial and deep muscle layers

#### Superficial Muscles
The superficial group consists of five muscles. Most of these take their origin from the common flexor origin situated on the medial epicondyle of humerus. 

**Mnemonic for Superficial Muscles (Lateral to Medial):**
*Pretti Found Pamela for Fight*
*   **P**retti: [[Pronator teres]]
*   **F**ound: [[Flexor carpi radialis]]
*   **P**amela: [[Palmaris longus]]
*   **f**or: [[Flexor carpi ulnaris]]
*   **F**ight: [[Flexor digitorum superficialis]] (Often considered an intermediate layer)

| Muscle | Origin | Insertion | Nerve Supply | Major Function |
| :--- | :--- | :--- | :--- | :--- |
| **Pronator teres** | Humeral head: medial epicondyle of humerus; Ulnar head: coronoid process of ulna. | Middle of lateral surface of [[radius]]. | [[Median nerve]]. | Pronates forearm; weak flexor of [[elbow joint]]. |
| **Flexor carpi radialis** | Medial epicondyle of humerus. | Bases of second and third metacarpal bones. | Median nerve. | Flexes and abducts the wrist joint. |
| **Palmaris longus** | Medial epicondyle of humerus. | Distal half of [[flexor retinaculum]] and [[palmar aponeurosis]]. | Median nerve. | Flexes wrist joint; tenses palmar aponeurosis. *Note: Absent in about 15% of the population*. |
| **Flexor carpi ulnaris** | Humeral head: medial epicondyle of humerus; Ulnar head: olecranon and posterior border of [[ulna]]. | Pisiform bone, hook of hamate, and base of fifth metacarpal bone. | [[Ulnar nerve]]. | Flexes and adducts the wrist joint. |
| **Flexor digitorum superficialis** | Humero-ulnar head: medial epicondyle of humerus & coronoid process; Radial head: anterior border of radius. | Shafts of middle [[phalanges]] of medial four digits. | Median nerve. | Flexes proximal [[interphalangeal joints]] and wrist joint. |

#### Deep Muscles
The deep group consists of three muscles situated closer to the radius, ulna, and the interosseous membrane.

| Muscle | Origin | Insertion | Nerve Supply | Major Function |
| :--- | :--- | :--- | :--- | :--- |
| **[[Flexor digitorum profundus]]** | Upper three-fourths of anterior and medial surfaces of ulna and adjacent interosseous membrane. | Bases of distal phalanges of medial four digits. | Medial half: Ulnar nerve; Lateral half: [[Anterior interosseous nerve]] (branch of median nerve). | Flexes distal interphalangeal joints of medial four digits. |
| **[[Flexor pollicis longus]]** | Anterior surface of radius and adjacent interosseous membrane. | Base of distal phalanx of thumb. | Anterior interosseous nerve. | Flexes interphalangeal joint of the thumb. |
| **[[Pronator quadratus]]** | Lower one-fourth of anterior surface of ulna. | Lower one-fourth of anterior surface of radius. | Anterior interosseous nerve. | Pronates forearm; deep fibers bind lower ends of radius and ulna. |

#### Innervation Summary of the Anterior Forearm
The rule of thumb for the nerve supply in the anterior compartment of forearm is that **all muscles are supplied by the median nerve** (either directly or via its branch, the anterior interosseous nerve), with the exception of **1.5 muscles**:
1.  **Flexor carpi ulnaris** (Supplied entirely by the ulnar nerve).
2.  **Medial half of flexor digitorum profundus** (Supplied by the ulnar nerve; the lateral half is supplied by the anterior interosseous nerve). 

#### Associated Anatomical Spaces and Synovial Sheaths
*   **Forearm Space of Parona:** A rectangular fascial space situated deep in the lower part of the forearm just proximal to the wrist joint. It is located behind the long flexor tendons and in front of the pronator quadratus muscle. It communicates distally with the [[midpalmar space]].
*   **Ulnar Bursa:** The common synovial sheath enclosing the tendons of the flexor digitorum superficialis and flexor digitorum profundus as they pass deep to the flexor retinaculum through the [[carpal tunnel]].
*   **[[Radial Bursa]]:** The separate synovial sheath enveloping the tendon of the flexor pollicis longus.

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
