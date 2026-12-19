---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 400
---

# Extensor Digiti Minimi

The extensor digiti minimi is a slender muscle located in the superficial layer of the posterior compartment of the forearm. It is one of the distinct extensor muscles that acts specifically on the fifth digit, contributing to independent movement and extension of the little finger.

> [!warning] Diagram Alert
> Illustration showing the posterior compartment of the forearm highlighting the origin course through the fifth extensor compartment and insertion of the extensor digiti minimi muscle

#### Anatomical Attachments
*   **Origin:** It originates from the lateral epicondyle of humerus via the common extensor tendon. It also takes partial origin from the adjacent [[intermuscular septa]] and the overlying antebrachial fascia.
*   **Insertion:** The muscle belly ends in a thin tendon that travels distally and blends into the extensor expansion (or [[dorsal digital expansion]]) of the little finger. Through this expansion, it ultimately attaches to the bases of the middle phalanx and distal phalanx of the fifth digit.

#### Topographical Relations and Course
*   **Muscular Relations:** In the upper forearm, it lies medial to the [[extensor digitorum]] and lateral to the [[extensor carpi ulnaris]].
*   **Extensor Retinaculum:** As the tendon descends towards the hand, it passes through the **fifth compartment** deep to the [[extensor retinaculum]]. 
*   **Bone Relation:** This fifth groove is uniquely situated precisely at the junction of the distal ends of the [[radius]] and the [[ulna]].

#### Innervation and Blood Supply
*   **Nerve Supply:** The muscle is innervated by the [[posterior interosseous nerve]] (spinal segments C7, C8), which is the deep motor branch of the [[radial nerve]]. 
*   **Blood Supply:** It receives its vascular supply primarily from the [[posterior interosseous artery]] and branches of the radial artery.

#### Actions
*   **Primary Action:** Extension of the little finger at the metacarpophalangeal joint and the [[interphalangeal joints]].
*   **Secondary Action:** Because it crosses the wrist, it weakly assists in the extension of the wrist joint.

### Summary Table: Extensor Digiti Minimi

| Feature | Description |
| :--- | :--- |
| **Origin** | Lateral epicondyle of humerus (via common extensor tendon), antebrachial fascia |
| **Insertion** | Extensor expansion of the little finger (bases of middle phalanx and distal phalanx) |
| **Nerve Supply** | Posterior interosseous nerve (C7, C8) |
| **Action** | Extends the little finger; assists in extending the wrist joint |
| **Compartment** | 5th compartment deep to the extensor retinaculum |

#### Clinical Anatomy
*   **[[Radial Nerve Injury]]:** Because the extensor digiti minimi is innervated by a branch of the radial nerve, a lesion to this nerve (such as in the radial groove of the [[humerus]]) results in a loss of extension of the little finger alongside classical wrist drop and finger drop.
*   **Tennis Elbow (Lateral Epicondylitis):** Since the muscle originates from the common extensor origin, it can be involved in the microtrauma and inflammation associated with lateral epicondylitis. 

***

**Mnemonic to remember the muscles of the superficial posterior forearm:**
**"BRachioRadialis And Extensors Can Really Extend Digits Man"**
*   **BR**achioradialis
*   **A**nconeus
*   **E**xtensor **C**arpi **R**adialis Longus & Brevis
*   **E**xtensor **D**igitorum
*   **E**xtensor **D**igiti **M**inimi
*   **E**xtensor **C**arpi **U**lnaris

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
