---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 415
---

# Opponens Digiti Minimi

The opponens digiti minimi is a small, triangular muscle located in the hand. It is one of the three intrinsic muscles that make up the hypothenar eminence on the medial (ulnar) side of the palm, primarily acting on the little finger (fifth digit). 

#### Attachments
| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the hook of hamate and the adjacent [[flexor retinaculum]]. |
| **Insertion** | Inserts into the entire medial border (ulnar aspect) of the fifth metacarpal bone. |

#### Nerve and Blood Supply
*   **Nerve Supply:** It is innervated by the **deep branch of ulnar nerve** (Root value: C8, T1).
*   **Arterial Supply:** Branches of the ulnar artery, specifically the deep palmar branch contributing to the [[deep palmar arch]].

#### Action and Function
*   **Primary Action:** It pulls the fifth metacarpal anteriorly (forward) and rotates it laterally. 
*   **Functional Significance:** This movement deepens the hollow of the palm (cupping the palm) and brings the little finger into opposition with the thumb, which is essential for a firm grip and grasping cylindrical objects. 

#### Topographical Relations
*   The opponens digiti minimi lies deep within the hypothenar compartment.
*   It is situated immediately deep to the [[abductor digiti minimi]] and the [[flexor digiti minimi brevis]].
*   The deep branch of ulnar nerve and the deep palmar branch of ulnar artery pierce the origin of the hypothenar muscles and pass deep into the palm, supplying this muscle along the way.

> [!warning] Diagram Alert
> palmar view of the hand showing a deep dissection of the hypothenar eminence, with the abductor and flexor digiti minimi reflected to reveal the opponens digiti minimi stretching from the hook of hamate to the fifth metacarpal

#### Clinical Anatomy
*   **[[Ulnar Nerve Injury]]:** Because the opponens digiti minimi is entirely innervated by the [[ulnar nerve]], a lesion of this nerve (such as entrapment in [[Guyon's canal]] at the wrist or trauma at the medial epicondyle) leads to paralysis of the muscle.
*   **Clinical Presentation:**
    *   **Wasting:** Noticeable flattening and atrophy of the hypothenar eminence.
    *   **Functional Deficit:** Loss of ability to firmly "cup" the palm or effectively oppose the little finger to the thumb. 
    *   **Associated Signs:** A patient with a distal ulnar nerve lesion will concurrently present with an ulnar claw hand (hyperextension at the [[metacarpophalangeal joints]] and flexion at the [[interphalangeal joints]] of the 4th and 5th digits) and sensory loss over the medial 1.5 digits.

#### Mnemonic for Hypothenar Muscles
To remember the muscles of the hypothenar eminence from superficial/medial to deep:
**"All For One"**
*   **A**ll = **Abductor digiti minimi**
*   **F**or = **Flexor digiti minimi brevis**
*   **O**ne = **Opponens digiti minimi** (the deepest of the three)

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
