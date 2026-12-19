---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 403
---

# Supinator

The supinator is a short, broad muscle located in the deep layer of the posterior compartment of the forearm. It wraps around the proximal part of the [[radius]] and plays a dedicated role in the supination of the forearm.

> [!warning] Diagram Alert
> Illustration showing the origin, insertion, and muscle fibers of the supinator wrapping around the proximal radius

#### Origin, Insertion, Nerve Supply, and Action

The supinator muscle consists of two distinct parts: a superficial part and a deep part.

| Feature | Description |
| :--- | :--- |
| **Origin** | **Superficial part:** Lateral epicondyle of the [[humerus]], radial collateral ligament, and annular ligament <br><br> **Deep part:** Supinator crest of the [[ulna]] and the fossa anterior to it |
| **Insertion** | Lateral, posterior, and anterior surfaces of the upper one-third of the radius |
| **Nerve Supply** | Deep branch of the [[radial nerve]] / [[posterior interosseous nerve]] (C7, C8) |
| **Action** | Supinates the forearm |

#### Anatomical Relations
*   **Cubital Fossa:** The supinator forms the lateral aspect of the floor of the [[cubital fossa]], alongside the [[brachialis]] muscle which forms the medial aspect.
*   **Radial Nerve Pathway:** The radial nerve divides into its superficial and deep branches within the cubital fossa. The deep branch (the posterior interosseous nerve) gives branches to the [[extensor carpi radialis brevis]] and the supinator, and then characteristically **pierces the supinator muscle**. It traverses between the two planes (superficial and deep parts) of the muscle to exit the cubital fossa and reach the back of the forearm.

> [!warning] Diagram Alert
> Cross-section of the proximal forearm demonstrating the deep branch of the radial nerve passing between the superficial and deep layers of the supinator muscle

#### Clinical Anatomy & Muscle Testing
*   **Assessment:** The supinator lies too deep to be directly palpated. To isolate and test its function, the physician asks the patient to supinate the forearm against resistance with the **[[elbow joint]] fully extended**. 
*   *Clinical Reasoning:* The [[biceps brachii]] is the most powerful supinator of the forearm, but it primarily exerts its supinating action when the elbow is flexed. Extending the elbow mechanically disadvantages the biceps brachii, allowing for the isolated assessment of the supinator muscle.

#### Mnemonic for Radial Nerve Muscle Supply
To remember the primary muscles and muscle groups supplied by the radial nerve (which includes the supinator), remember that it supplies the **BEST** muscles:
*   **B** – [[Brachioradialis]]
*   **E** – **E**xtensors of the wrist, [[metacarpophalangeal joints]], and [[interphalangeal joints]]
*   **S** – **Supinator**
*   **T** – [[Triceps brachii]]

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
