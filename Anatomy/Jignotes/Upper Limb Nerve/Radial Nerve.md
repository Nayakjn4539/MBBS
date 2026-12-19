---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 356
---

# Radial Nerve

The radial nerve is the largest branch of the brachial plexus and serves as the primary nerve of the [[posterior compartment of arm]] and the [[posterior compartment of forearm]]. 

**Root Value:** Ventral rami of C5, C6, C7, C8, and T1 segments of the [[spinal cord]].
**Origin:** It is the direct continuation of the posterior cord of the brachial plexus.

> [!warning] Diagram Alert
> course of the radial nerve from the axilla through the spiral groove to its terminal branches in the forearm

### Course and Relations

*   **In the Axilla:** The radial nerve lies against the muscles forming the posterior wall of the [[axilla]] (i.e., [[subscapularis]], [[teres major]], and [[latissimus dorsi]]). It lies briefly behind the [[brachial artery]] before leaving the axilla through the lower triangular space.
*   **In the Arm:** It enters the posterior compartment of arm and transverses the spiral groove (or radial groove) on the shaft of the [[humerus]] alongside the [[profunda brachii artery]]. It then pierces the [[lateral intermuscular septum]] to enter the anterior compartment, reaching the lower lateral aspect of the arm between the [[brachialis]] and [[brachioradialis]] muscles.
*   **In the Cubital Fossa:** It descends medial to the lateral epicondyle to enter the [[cubital fossa]]. Here, it divides into two terminal branches: the superficial branch of radial nerve and the deep branch of radial nerve (also known as the [[posterior interosseous nerve]]).

### Branches and Distribution

The branches of the radial nerve can be categorized by the region in which they arise:

#### 1. In the Axilla
*   **Muscular branches:** Supplies the long head of triceps brachii and medial head of triceps brachii.
*   **Cutaneous branch:** Posterior cutaneous nerve of arm (supplies skin on the back of the arm).

#### 2. In the Spiral Groove (Radial Groove)
*   **Muscular branches:** Supplies the lateral head of triceps brachii, medial head of triceps brachii, and [[anconeus]].
*   **Cutaneous branches:** 
    *   Lower lateral cutaneous nerve of arm
    *   Posterior cutaneous nerve of forearm
*   **Vascular branches:** To the profunda brachii artery.

#### 3. In the Lower Lateral Arm (Below the Spiral Groove)
*   **Muscular branches:** Supplies the lateral part of the brachialis (proprioceptive fibers), brachioradialis, and [[extensor carpi radialis longus]] (ECRL).

#### 4. Terminal Branches (Originating in the Cubital Fossa)

**A. Deep Branch of Radial Nerve / Posterior Interosseous Nerve (PIN):**
This is purely a motor and articular nerve. It pierces the supinator muscle to enter the posterior compartment of forearm.
*   **Muscular branches:** Supplies all remaining muscles of the posterior forearm, including [[extensor carpi radialis brevis]], [[supinator]], [[abductor pollicis longus]], [[extensor pollicis brevis]], [[extensor pollicis longus]], [[extensor digitorum]], [[extensor indicis]], [[extensor digiti minimi]], and [[extensor carpi ulnaris]]. *(Note: It does not supply the anconeus, brachioradialis, or ECRL).*
*   **Articular branches:** Supplies the wrist joint, distal radioulnar joint, and various intercarpal joints and intermetacarpal joints.

**B. Superficial Branch of Radial Nerve:**
This is purely a sensory nerve. It passes under the brachioradialis muscle and descends into the forearm.
*   **Cutaneous distribution:** Supplies the skin over the anatomical snuffbox, the lateral half of the dorsum of hand, and the dorsal surfaces of the proximal phalanges of the lateral 3 ½ digits (thumb, index finger, middle finger, and lateral half of the ring finger).
*   *Important Exception:* The nail beds and distal phalanges of these digits are spared by the radial nerve and are instead supplied by the [[median nerve]].

---

### Applied Anatomy and Clinical Correlates

> [!warning] Diagram Alert
> flowchart comparing sensory and motor loss in high vs. low radial nerve injuries

Injuries to the radial nerve present differently depending on the level of the lesion:

#### 1. Crutch Palsy (High Radial Nerve Palsy)
*   **Cause:** Improper positioning of crutches causes compression of the nerve in the axilla.
*   **Deficits:** Paralysis of the [[triceps brachii]] and all downstream muscles.
*   **Presentation:** Complete loss of elbow extension, wrist drop, and sensory loss spanning the posterior arm, posterior forearm, and dorsolateral hand.

#### 2. Saturday Night Palsy / Fracture of Humerus Shaft
*   **Cause:** Nerve compression or trauma (e.g., Holstein-Lewis fracture) in the spiral groove.
*   **Deficits:** The triceps brachii escapes complete paralysis because its nerve supply branches off higher in the axilla. Elbow extension remains intact.
*   **Presentation:** Wrist drop (paralysis of wrist extensors) and finger drop (paralysis of metacarpophalangeal joint extensors). Sensory loss is limited to the lateral 3 ½ digits on the dorsum of hand.

#### 3. Posterior Interosseous Nerve Palsy (PIN Palsy)
*   **Cause:** Entrapment or injury as the nerve pierces the supinator muscle (e.g., fracture of proximal [[ulna]] or radial head dislocation).
*   **Deficits:** The extensor carpi radialis longus and brachioradialis are spared because their branches arise above the elbow. Wrist extension is preserved (though the hand may deviate radially due to paralysis of extensor carpi ulnaris).
*   **Presentation:** Only finger drop is present. There is **no sensory loss**, as the PIN is purely motor.

#### 4. Superficial Radial Nerve Entrapment
*   **Cause:** Tight watch bands, handcuffs, or direct trauma (known clinically as Wartenberg's disease).
*   **Presentation:** Isolated sensory loss or paresthesia over the lateral dorsum of the hand and the anatomical snuffbox. No motor weakness.

---

### Mnemonics

**Branches of the Posterior Cord:**
**STAR**
*   **S** - Subscapular nerves (upper and lower)
*   **T** - Thoracodorsal nerve
*   **A** - [[Axillary nerve]]
*   **R** - **Radial nerve**

**Muscles supplied by Radial Nerve (Brachioradialis and Extensors):**
**BEST**
*   **B** - Brachioradialis
*   **E** - Extensors (all extensors of the wrist and fingers)
*   **S** - Supinator
*   **T** - Triceps brachii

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
