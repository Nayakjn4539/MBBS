---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 358
---

# Posterior Interosseous Nerve

### Origin and Root Value
The posterior interosseous nerve (PIN), also known as the deep branch of the [[radial nerve]], is the chief motor nerve of the posterior compartment of the forearm. 
*   **Root Value:** Derived from the ventral rami of cervical spinal nerves C7 and C8.
*   **Origin:** It branches off from the radial nerve within the [[cubital fossa]], just inferior to the level of the lateral epicondyle of the [[humerus]]. 

> [!warning] Diagram Alert
> course of the posterior interosseous nerve through the supinator muscle and posterior forearm compartment

### Course and Relations
*   **In the Cubital Fossa:** The nerve arises anterior to the lateral epicondyle and passes downwards and backwards.
*   **Entering the Forearm:** It pierces the supinator muscle, passing specifically between its superficial and deep muscular planes to gain access to the posterior aspect of the forearm.
*   **In the Posterior Forearm:** 
    *   Upon emerging from the [[supinator]], it courses distally between the superficial and deep extensor muscle groups. 
    *   It is accompanied by the [[posterior interosseous artery]].
    *   At the distal border of the [[extensor pollicis brevis]], the nerve dives deep to the [[extensor pollicis longus]].
*   **Termination:** It drastically diminishes in size to a fine thread, descending directly on the interosseous membrane to reach the dorsum of the carpus (wrist), where it flattens and terminates in an expansion that supplies local capsular structures. 

### Distribution and Supply
The posterior interosseous nerve is primarily a motor and articular nerve; it has **no cutaneous (sensory) distribution to the skin**. 

#### 1. Motor Supply
It supplies all the muscles in the posterior compartment of the forearm, *except* the [[anconeus]], [[brachioradialis]], and [[extensor carpi radialis longus]] (which are innervated by the main trunk of the radial nerve prior to its bifurcation).

| Muscle Group | Muscles Supplied by PIN |
| :--- | :--- |
| **Outcropping/Deep Extensors** | Supinator, [[Abductor pollicis longus]], Extensor pollicis brevis, Extensor pollicis longus, [[Extensor indicis]] |
| **Superficial Extensors** | [[Extensor carpi radialis brevis]], [[Extensor digitorum]], [[Extensor digiti minimi]], [[Extensor carpi ulnaris]] |

*Mnemonic to remember the deep muscles supplied by the PIN:* 
**S**ome **A**pples **E**xtra **E**xtra **E**xtra!
(**S**upinator, **A**bductor pollicis longus, **E**xtensor pollicis brevis, **E**xtensor pollicis longus, **E**xtensor indicis).

#### 2. Articular and Sensory (Non-cutaneous) Supply
*   **Articular branches:** Supply the wrist joint, distal radioulnar joint, as well as various intercarpal joints and intermetacarpal joints. Its terminal digital branches also supply the [[metacarpophalangeal joints]] and proximal interphalangeal joints.
*   **Deep sensory branches:** Provide sensory (proprioceptive and nociceptive) innervation to the interosseous membrane, the [[radius]], and the [[ulna]].

### Clinical Anatomy
#### Posterior Interosseous Nerve Syndrome (PIN Palsy)
Injury to the posterior interosseous nerve most commonly occurs at the level of the radial neck (due to fibula/radial neck fractures, radial head dislocations, or tight casts) or where it pierces the supinator muscle (arcade of Frohse). 

*   **Motor Deficits:**
    *   **Finger drop (+):** There is a loss of extension at the metacarpophalangeal joints of the digits due to paralysis of the extensor digitorum, extensor indicis, and extensor digiti minimi.
    *   **NO Wrist drop (-):** Wrist extension remains relatively normal (though it may deviate radially during extension) because the extensor carpi radialis longus (and sometimes the extensor carpi radialis brevis) is innervated directly by the radial nerve proximal to the lesion.
    *   Elbow extension remains fully intact because the [[triceps brachii]] and anconeus are unaffected.
*   **Sensory Deficits:** 
    *   **Absent:** There is no loss of skin sensation, as the PIN does not carry cutaneous sensory fibers.

| Clinical Feature | High Radial Nerve Palsy (e.g., Spiral Groove) | Posterior Interosseous Nerve (PIN) Palsy |
| :--- | :--- | :--- |
| **Elbow Extension** | Normal (if injury is below axilla) | Normal |
| **Wrist Extension** | Lost (Wrist drop present) | Preserved (No Wrist drop) |
| **Finger/Thumb Extension** | Lost | Lost (Finger drop present) |
| **Cutaneous Sensory Loss** | Present (lateral dorsum of hand) | Absent |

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
