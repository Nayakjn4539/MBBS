---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 398
---
# Extensor Carpi Radialis Brevis

The extensor carpi radialis brevis is a fusiform muscle situated in the superficial layer of the posterior compartment of the forearm. It plays an essential functional role in positioning the hand by executing movements at the wrist joint.

> [!warning] Diagram Alert
> Illustration of the posterior forearm highlighting the extensor carpi radialis brevis, showing its origin at the lateral epicondyle, its course through the second dorsal compartment, and its insertion at the base of the third metacarpal bone.

### Origin, Insertion, Innervation, and Action

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the lateral epicondyle of the humerus via the common extensor tendon (a tendinous origin it shares with the [[extensor digitorum]], [[extensor digiti minimi]], and [[extensor carpi ulnaris]]). |
| **Insertion** | Attaches to the dorsal surface of the base of the third metacarpal bone. |
| **Innervation** | Supplied by the deep branch of the radial nerve or the [[posterior interosseous nerve]] (C7, C8 spinal segments). |
| **Action** | Acts as a powerful extensor and abductor (radial deviator) of the wrist joint. |

### Topography and Anatomical Relations
*   **Mobile Wad of Henry:** The extensor carpi radialis brevis forms part of the distinct clinical grouping known as the mobile wad of Henry, alongside the [[brachioradialis]] and [[extensor carpi radialis longus]]. These muscles are readily palpable inferior to the lateral epicondyle of the humerus along the lateral aspect of the [[radius]]. 
*   **[[Extensor Retinaculum]]:** As the tendon traverses the wrist, it passes deep to the extensor retinaculum through the **second extensor compartment**. It shares this synovial tunnel with the tendon of the extensor carpi radialis longus.

### Clinical Testing
To evaluate the integrity and strength of the extensor carpi radialis brevis:
1. Position the patient's forearm in full pronation.
2. Ask the patient to extend and abduct the wrist joint against your manual resistance.
3. Observe and palpate the muscle belly and its taut tendon on the dorsal-lateral aspect of the forearm and wrist to confirm its contraction.

### Clinical Anatomy
*   **Lateral Epicondylitis (Tennis Elbow):** This degenerative pathology is characterized by inflammation and repetitive microtrauma at the common extensor origin on the lateral epicondyle of the humerus. It is frequently encountered in athletes (like tennis or table tennis players) and individuals who perform strenuous, repetitive extension of the forearm and wrist joint. The extensor carpi radialis brevis is classically the primary muscle implicated in the wear-and-tear pathogenesis of this painful condition.

### Mnemonic
To easily distinguish the insertion points of the two radial wrist extensors, remember:
*   **L**ongus goes to **Two** (2nd metacarpal).
*   **B**revis goes to **Three** (3rd metacarpal) — just remember that the letter **B** looks like a **3**!

---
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
