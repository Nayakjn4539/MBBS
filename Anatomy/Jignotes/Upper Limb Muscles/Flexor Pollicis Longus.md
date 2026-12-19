---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 393
---

# Flexor Pollicis Longus

The flexor pollicis longus is a unipennate muscle and one of the deep muscles of the anterior (flexor) compartment of the forearm. It is uniquely dedicated to the flexion of the thumb and represents a vital component of grasping and fine motor activities in the hand.

#### Classification and Location
*   **Region:** Upper Limb 
*   **Compartment:** Deep layer of the anterior (flexor) compartment of the forearm
*   **Associated Muscles:** Lies in the same plane as the [[flexor digitorum profundus]] (medially) and the [[pronator quadratus]] (distally).

---

### Origin, Insertion, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the upper three-fourths of the anterior surface of the shaft of the [[radius]] and the adjoining interosseous membrane. |
| **Insertion** | Inserts into the palmar surface of the base of the distal phalanx of the thumb. |
| **Nerve Supply** | Innervated by the [[anterior interosseous nerve]] (a branch of the [[median nerve]]). |
| **Action** | Flexes the distal phalanx of the thumb at the interphalangeal joint. It also acts as a secondary flexor of the metacarpophalangeal joint of the thumb and the wrist joint. |

> [!warning] Diagram Alert
> diagram showing the origin of the flexor pollicis longus from the anterior surface of the radius, its tendon passing through the carpal tunnel within the radial bursa, and inserting into the distal phalanx of the thumb

---

### Anatomical Course and Important Relations

The course of the flexor pollicis longus tendon is highly specific and anatomically significant as it navigates from the forearm into the hand:

*   **In the Forearm:** 
    *   The anterior interosseous nerve and anterior interosseous artery descend vertically on the anterior surface of the interosseous membrane, positioned precisely between the flexor pollicis longus (laterally) and the flexor digitorum profundus (medially).
*   **At the Wrist:** 
    *   The tendon passes deep to the [[flexor retinaculum]] through the [[carpal tunnel]]. 
    *   Within the carpal tunnel, the tendon is enveloped by its own independent synovial sheath known as the [[radial bursa]]. The radial bursa typically extends continuously from a few centimeters proximal to the flexor retinaculum all the way to the distal phalanx of the thumb.
*   **In the Palm:** 
    *   After exiting the carpal tunnel, the tendon courses between the [[opponens pollicis]] and the oblique head of the [[adductor pollicis]].
    *   It then enters the fibrous flexor sheath of the thumb before finally attaching to the base of the distal phalanx.

---

### Clinical Anatomy

*   **Anterior Interosseous Nerve Syndrome:** Because the flexor pollicis longus is innervated by the anterior interosseous nerve, a compression or entrapment of this nerve leads to a characteristic clinical sign. The patient loses the ability to flex the distal phalanx of the thumb and the index finger (due to concurrent paralysis of the lateral half of the flexor digitorum profundus). When asked to make an "OK" sign, the patient instead produces a flattened, "pinch" posture because the distal joints collapse into extension.
*   **[[Carpal Tunnel Syndrome]]:** The tendon of the flexor pollicis longus travels through the crowded carpal tunnel. Inflammation or swelling of the radial bursa (tenosynovitis) surrounding this tendon can contribute to increased pressure within the tunnel, leading to compression of the median nerve.
*   **Infections of the Radial Bursa:** Infections in the thumb can quickly spread proximally into the forearm through the continuous synovial sheath of the radial bursa. 

---

### Mnemonic

To remember the deep muscles of the anterior forearm and their shared nerve supply:
**"Deep Flexors Polish The Radius"**
*   **D**eep **F**lexors: Flexor Digitorum Profundus
*   **P**olish: Flexor Pollicis Longus
*   **T**he **R**adius/Ulna: Pronator Quadratus
*(Note: All are supplied by the anterior interosseous nerve, except the medial half of the Flexor Digitorum Profundus, which is supplied by the [[ulnar nerve]]).*

To remember the action of the **FPL**:
**F**lexes **P**halanx **L**ast (Flexes the *distal* phalanx of the thumb).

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
