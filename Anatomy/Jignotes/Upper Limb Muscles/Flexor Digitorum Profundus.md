---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 392
---

# Flexor Digitorum Profundus

The flexor digitorum profundus (FDP) is a deep muscle located in the anterior (flexor) compartment of the forearm. It is distinctively categorized as a composite muscle or hybrid muscle due to its dual nerve supply.

#### Origin
The muscle has a broad origin from the deep structures of the forearm:
*   Upper three-fourths of the anterior and medial surfaces of the shaft of the [[ulna]].
*   Upper three-fourths of the posterior border of the ulna via a shared aponeurosis.
*   Medial surface of the olecranon and the coronoid process of the ulna.
*   Anterior surface of the ulnar half of the interosseous membrane.

#### Insertion
*   The muscle belly extends distally and forms four discrete tendons for the medial four digits (index, middle, ring, and little fingers).
*   These tendons pass deep to the [[flexor retinaculum]] within the [[carpal tunnel]], enveloped by the ulnar bursa and specific [[digital synovial sheaths]].
*   Opposite the proximal phalanx of the corresponding digit, each FDP tendon perforates the overlying tendon of the [[flexor digitorum superficialis]] (FDS).
*   The tendons ultimately insert into the palmar surface of the bases of the distal phalanges of the 2nd, 3rd, 4th, and 5th digits.

> [!warning] Diagram Alert
> illustration showing the flexor digitorum profundus tendon perforating the flexor digitorum superficialis tendon at the level of the proximal phalanx

#### Nerve Supply
Because it is a hybrid muscle, the flexor digitorum profundus has a dual innervation that splits its anatomical bellies:
*   **Lateral half** (supplying the index and middle fingers): Innervated by the [[anterior interosseous nerve]], a branch of the [[median nerve]].
*   **Medial half** (supplying the ring and little fingers): Innervated directly by the [[ulnar nerve]].

> **Mnemonic for FDP Nerve Supply:**
> **2 M's and 2 U's**
> *Middle* & *M*utations (Index) = **M**edian nerve 
> *U*npopular (Ring) & *U*nder-sized (Little) = **U**lnar nerve

#### Blood Supply
*   Primarily supplied by the anterior interosseous artery and muscular branches from the ulnar artery.

#### Actions
*   **Primary Action:** Flexion of the distal interphalangeal joints (DIP) of the lateral four digits.
*   **Secondary Actions:** Assists in the flexion of the proximal interphalangeal joints (PIP), [[metacarpophalangeal joints]] (MCP), and the wrist joint.

#### Structural Relations & Special Features
| Feature | Description |
| :--- | :--- |
| **Lumbrical Muscles Origin** | The four [[lumbricals]] arise from the tendons of the FDP in the palm. The 1st and 2nd lumbricals arise from the lateral tendons, while the 3rd and 4th arise from the medial tendons. |
| **Tendon Arrangement** | While passing through the palm, the tendons undergo fascicular rearrangement before perforating the FDS tendons. |
| **Synovial Sheaths** | Travels through the carpal tunnel wrapped in the ulnar bursa, which continues distally into the digital synovial sheath of the little finger. |

> [!warning] Diagram Alert
> cross section of the forearm highlighting the anterior compartment with flexor digitorum profundus located deep to flexor digitorum superficialis

#### Clinical Anatomy
*   **Jersey Finger**: Avulsion of the FDP tendon, usually occurring at its insertion on the distal phalanx. This results in an inability to actively flex the distal interphalangeal joint. 
*   **[[Median Nerve Injury]] (High)**: If the median nerve is injured high in the forearm or arm, the lateral half of the FDP is paralyzed. When the patient attempts to make a fist, the index finger (and partially the middle finger) remains straight, a classic sign known as the pointing index or hand of benediction.
*   **Ulnar Paradox**: In a high [[ulnar nerve injury]] (at the elbow), the medial half of the FDP is paralyzed. Because the DIP joints of the ring and little fingers cannot flex, the characteristic claw hand deformity is actually *less* prominent than in a low ulnar nerve injury at the wrist (where FDP remains intact and excessively flexes the DIP).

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
