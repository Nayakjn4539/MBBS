---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 320
---

# Carpal Tunnel

### Boundaries of the Carpal Tunnel

The carpal tunnel is a narrow, rigid fibro-osseous passageway located at the anterior aspect of the wrist. It is formed by the deep arch of the carpal bones and the overlying fibrous band.

*   **Floor and Lateral/Medial Walls:** Formed by the anterior concavity of the carpal bones (the carpal arch).
*   **Roof:** Formed by the thick, strong [[flexor retinaculum]] (also known as the transverse carpal ligament).
    *   *Medial Attachments:* Pisiform bone and the hook of hamate.
    *   *Lateral Attachments:* Tubercle of scaphoid and the crest of trapezium.

*Mnemonic to remember the attachments of the flexor retinaculum:* 
**"Stop The Pain Here"** -> **S**caphoid, **T**rapezium (Lateral) & **P**isiform, **H**amate (Medial).

> [!warning] Diagram Alert
> cross section of the wrist showing the boundaries of the carpal tunnel, flexor retinaculum, and arrangement of the nine tendons and median nerve within the tunnel

### Contents of the Carpal Tunnel

The carpal tunnel serves as a conduit for **10 specific structures** traveling from the anterior compartment of the forearm into the hand: **9 tendons** and **1 nerve**.

| Structure Category | Specific Anatomical Structures | Notes |
| :--- | :--- | :--- |
| **Nerve** | [[Median nerve]] | The most superficial and vulnerable structure within the tunnel. |
| **Tendons** | 4 tendons of [[flexor digitorum superficialis]] (FDS) | Enveloped in a common synovial sheath known as the ulnar bursa. |
| | 4 tendons of [[flexor digitorum profundus]] (FDP) | Sit deep to the FDS tendons; also enclosed in the ulnar bursa. |
| | 1 tendon of [[flexor pollicis longus]] (FPL) | Travels laterally within its own independent synovial sheath called the [[radial bursa]]. |

*Mnemonic for the contents of the carpal tunnel:*
**"4 Superficial, 4 Deep, 1 Long, 1 Nerve"** 
(4 FDS, 4 FDP, 1 FPL, 1 Median Nerve)

### Structures Passing Superficial to the Carpal Tunnel
It is highly important for exams to differentiate structures that travel *outside* (superficial to) the tunnel, as these are spared from compression in typical tunnel syndromes:

*   Tendon of palmaris longus (inserts into the [[palmar aponeurosis]])
*   Palmar cutaneous branch of median nerve 
*   Palmar cutaneous branch of ulnar nerve
*   Ulnar artery and [[Ulnar nerve]] (these pass through a separate superficial fibrous canal called [[Guyon's canal]])
*   Superficial palmar branch of radial artery

### Clinical Anatomy: Carpal Tunnel Syndrome (CTS)

[[Carpal tunnel syndrome]] is the most common entrapment neuropathy. It occurs due to elevated pressure within the rigid carpal tunnel, resulting in compression and ischemia of the median nerve.

**Causes:**
Typically idiopathic, but frequently associated with repetitive wrist movements, tenosynovitis, rheumatoid arthritis, pregnancy (due to fluid retention), hypothyroidism, and trauma (such as dislocation of the lunate bone).

**Sensory Manifestations:**
*   Pain, tingling, or numbness in the lateral 3½ digits (thumb, index, middle, and lateral half of the ring finger) and their respective nail beds.
*   **Crucial Exam Point:** Sensation over the thenar eminence and central palm is **spared**. This is because the palmar cutaneous branch of median nerve branches off *proximal* to the flexor retinaculum and travels superficial to the tunnel.

**Motor Manifestations:**
*   Weakness, clumsiness, and eventual atrophy of the [[thenar muscles]] (innervated by the recurrent branch of median nerve: [[abductor pollicis brevis]], [[flexor pollicis brevis]], and [[opponens pollicis]]).
*   This selective muscle wasting leads to a flattened thenar eminence known as an ape thumb deformity or monkey-like thumb deformity.
*   Loss of the ability to perform opposition of the thumb.

**Diagnostic Clinical Tests:**
*   **Phalen's test:** The patient forcefully flexes both wrists against each other for 60 seconds; a positive test reproduces numbness and tingling in the median nerve distribution.
*   **Tinel's sign:** Lightly percussing (tapping) the skin over the flexor retinaculum elicits a "pins and needles" sensation shooting into the lateral digits.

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
