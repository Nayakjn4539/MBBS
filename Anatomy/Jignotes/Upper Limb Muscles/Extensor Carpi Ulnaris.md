---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 401
---

# Extensor Carpi Ulnaris

### Extensor Carpi Ulnaris Muscle

The Extensor Carpi Ulnaris is a long, superficial muscle located on the medial aspect of the [[Posterior Compartment of Forearm]]. It plays a crucial role in the movement and stabilization of the Wrist Joint.

#### Key Anatomical Features

| Feature | Description |
| :--- | :--- |
| **Origin** | **Humeral Head:** Lateral Epicondyle of Humerus (via the common extensor origin). <br> **Ulnar Head:** Posterior Border of Ulna (via a shared aponeurosis). |
| **Insertion** | Base of the Fifth Metacarpal Bone (medial/dorsal aspect). |
| **Nerve Supply** | [[Posterior Interosseous Nerve]] (a branch of the [[Radial Nerve]]), root values **C7, C8**. |
| **Arterial Supply** | [[Posterior Interosseous Artery]]. |
| **Primary Actions** | Extends and adducts (Ulnar Deviation) the Wrist Joint. |

> [!warning] Diagram Alert
> Origin, insertion, and course of the Extensor Carpi Ulnaris muscle in the posterior forearm

#### Origin and Course
*   **Dual Origin:** The muscle arises from two distinct heads:
    1.  *Humeral origin:* Arises from the Lateral Epicondyle of Humerus sharing the common extensor tendon.
    2.  *Ulnar origin:* Arises from the proximal posterior surface and the Posterior Border of Ulna via a strong common aponeurosis. This aponeurosis is shared with the [[Flexor Carpi Ulnaris]] and the [[Flexor Digitorum Profundus]].
*   **Course:** The muscle belly travels distally along the posteromedial aspect of the forearm. 
*   **Extensor Retinaculum:** Above the wrist, the tendon of the Extensor Carpi Ulnaris passes through the **Sixth Compartment** (VI) deep to the [[Extensor Retinaculum]]. It is enclosed within its own Synovial Sheath. 

#### Insertion
*   The tendon crosses the Wrist Joint and firmly attaches to the prominent tubercle on the medial side of the base of the Fifth Metacarpal Bone.

#### Actions
*   **Wrist Extension:** Working alongside the [[Extensor Carpi Radialis Longus]] and [[Extensor Carpi Radialis Brevis]], it acts as a powerful extensor of the Wrist Joint.
*   **Ulnar Deviation (Adduction):** Working synergistically with the Flexor Carpi Ulnaris, it strongly adducts the hand at the Wrist Joint.
*   **Joint Fixation:** It acts as a crucial synergist during gripping actions by fixing the wrist in extension, preventing unwanted flexion when the digital flexors contract.

#### Nerve and Blood Supply
*   **Innervation:** The muscle is innervated by the Posterior Interosseous Nerve (deep branch of the Radial Nerve), carrying fibers from the **C7 and C8** spinal segments. 
*   **Vascular Supply:** Blood is primarily supplied by the Posterior Interosseous Artery, which runs between the superficial and deep muscle layers of the posterior forearm.

#### Clinical Anatomy
*   **Tennis Elbow (Lateral Epicondylitis):** As part of the common extensor origin, the proximal attachment of the Extensor Carpi Ulnaris can be involved in the microtrauma and inflammation associated with repeated, forceful wrist extension.
*   **Radial Nerve Lesions:** A lesion to the Radial Nerve proximal to or within the Radial Groove will paralyze the Extensor Carpi Ulnaris along with the other wrist extensors, resulting in a characteristic Wrist Drop.
*   **Tenosynovitis:** The tendon sheath of the Extensor Carpi Ulnaris within the sixth compartment of the Extensor Retinaculum can become inflamed due to repetitive friction or rheumatologic conditions, causing localized pain over the dorsal ulnar aspect of the wrist.

***

**Mnemonic to remember the contents of the 6 compartments under the Extensor Retinaculum (from Lateral to Medial):**
*Tall Himalayas Are Never Dry Places*
1. **T**ibialis anterior / Abductor pollicis longus & Extensor pollicis brevis
2. **H**allucis (Extensor carpi radialis longus & brevis)
3. **A**rtery (Extensor pollicis longus)
4. **N**erve (Extensor digitorum & Extensor indicis)
5. **D**ry (Extensor digiti minimi)
6. **P**laces (**Peroneus** / Extensor Carpi Ulnaris) 
*(Note: adapted general mnemonic concept for carpal extensor tunnels).*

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
