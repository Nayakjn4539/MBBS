---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 391
---

# Flexor Digitorum Superficialis

The flexor digitorum superficialis (FDS) is a large, composite muscle located in the superficial (or intermediate) layer of the anterior compartment of the forearm. It is the largest muscle of the superficial group and serves as a major flexor for the digits.

#### Origin
The muscle arises via two distinct heads connected by a fibrous arch:
*   **Humeroulnar head**: Arises from the medial epicondyle of the humerus via the common flexor origin, the ulnar collateral ligament of the [[elbow joint]], and the adjacent medial margin of the coronoid process of the ulna.
*   **Radial head**: Arises from the upper half of the anterior border (oblique line of the radius).

#### Insertion
*   In the lower part of the forearm, the muscle forms four distinct tendons for the medial four digits (index, middle, ring, and little fingers).
*   These tendons enter the palm by passing deep to the [[flexor retinaculum]] through the [[carpal tunnel]], enclosed within the ulnar bursa.
*   Opposite the proximal phalanx of the corresponding digit, each tendon divides into two slips.
*   The tendon of the [[flexor digitorum profundus]] passes through the gap (chiasma) between these two slips.
*   The two slips of the FDS tendon then reunite and partially decussate before inserting into the sides of the shaft of the middle phalanx.

> [!warning] Diagram Alert
> anatomical drawing showing the origin of the flexor digitorum superficialis from the humerus and radius and its tendinous insertions splitting at the proximal phalanges of the medial four digits

#### Nerve Supply
*   **[[Median nerve]]**: Root values **C7, C8, T1**. 
*   *Note*: The median nerve supplies all superficial muscles of the front of the forearm except the [[flexor carpi ulnaris]].

#### Blood Supply
*   Muscular branches from the ulnar artery and the radial artery.

#### Actions
*   **Primary Action**: Flexes the proximal interphalangeal joints (PIP joints) of the medial four digits (index, middle, ring, and little fingers).
*   **Secondary Action**: Assists in the flexion of the [[metacarpophalangeal joints]] (MCP joints) and the wrist joint.

#### Muscle Summary Table

| Feature | Description |
| :--- | :--- |
| **Origin** | Humeroulnar head: Medial epicondyle of humerus, coronoid process of ulna <br> Radial head: Anterior oblique line of [[radius]] |
| **Insertion** | Margins of the shafts of the middle phalanges of the medial four digits |
| **Nerve Supply** | Median nerve (C7, C8, T1) |
| **Action** | Flexion of the proximal interphalangeal joints, metacarpophalangeal joints, and wrist joint |

#### Topographical Relations and Anatomical Importance
*   **The Fibrous Arch**: A fibrous arch connects the humeroulnar and radial heads of the muscle. The median nerve and the ulnar artery pass downwards *deep* to this fibrous arch.
*   **At the Wrist (Arrangement of Tendons)**: Before passing deep to the flexor retinaculum, the four tendons of the FDS arrange themselves in two strata (layers). The tendons for the **middle and ring fingers** lie superficially, while the tendons for the **index and little fingers** lie deeply.
*   **Relation to FDP**: The FDS lies superficial to the flexor digitorum profundus (FDP) and [[flexor pollicis longus]] muscles. 

> **Mnemonic:** For the tendon arrangement of the Flexor Digitorum Superficialis at the wrist:
> **"3 and 4 are above the floor, 2 and 5 are down deep inside."**
> (Digits 3 and 4 are superficial; Digits 2 and 5 are deep).

#### Clinical Anatomy
*   **[[Carpal Tunnel Syndrome]]**: The tendons of the flexor digitorum superficialis pass through the carpal tunnel alongside the median nerve and the tendons of the flexor digitorum profundus and flexor pollicis longus. Swelling or inflammation of the [[synovial sheaths]] (ulnar bursa) surrounding these tendons can compress the median nerve, leading to carpal tunnel syndrome.
*   **Testing the Muscle**: To clinically test the flexor digitorum superficialis, the physician holds the patient's other fingers in complete extension (which locks out the flexor digitorum profundus by tethering its tendons) and asks the patient to flex the proximal interphalangeal joint of the finger being tested. If the patient can flex the PIP joint, the FDS is intact.
*   **Tendon Injuries**: Lacerations to the palmar aspect of the hand or fingers can sever the FDS tendons. Because of its complex splitting insertion (Camper's chiasm) around the FDP tendon, surgical repair in this area (often termed "No Man's Land" or Zone II of the hand) is highly specialized to prevent post-operative adhesions.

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
