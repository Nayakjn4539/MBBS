---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 402
---

# Anconeus

### Anconeus Muscle

> [!warning] Diagram Alert
> posterior view of the elbow region showing the origin and insertion of the anconeus muscle

The anconeus is a small, superficial, triangular muscle situated on the posterolateral aspect of the [[elbow joint]]. It is typically classified as one of the superficial muscles of the posterior compartment of the forearm, although its function is closely tied to the arm and the [[triceps brachii]] muscle. 

#### Anatomical Attachments and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Lateral epicondyle of humerus. |
| **Insertion** | Olecranon and the proximal posterior surface of the [[ulna]]. |
| **Nerve Supply** | [[Radial nerve]] (C6, C7, C8). The innervation specifically arises via a branch to the medial head of triceps brachii. |
| **Blood Supply** | [[Profunda brachii artery]] (middle collateral branch) and recurrent interosseous artery. |

#### Actions and Biomechanics

*   **Elbow Extension:** It acts as an accessory extensor of the elbow joint, assisting the triceps brachii in extending the forearm.
*   **Forearm Pronation:** It assists in the abduction of the ulna during pronation of the forearm, helping to stabilize the elbow joint during this movement.

#### Clinical Anatomy

*   **Radial Nerve Injuries:** Because the anconeus receives its nerve supply from the radial nerve high up (via the branch to the medial head of triceps brachii), it is typically *unaffected* (spared) in low radial nerve palsy (e.g., injuries occurring at or below the elbow). In such cases, some weak elbow extension capability is preserved despite the injury.
*   **Tennis Elbow (Lateral Epicondylitis):** Because the anconeus originates near the lateral epicondyle of humerus, localized pain and inflammation in this region can sometimes involve the fascial or muscular attachments of the anconeus alongside the common extensor origin.

#### Mnemonic
To remember the muscles supplied by the radial nerve (including the anconeus), use the mnemonic **BEAST**:
*   **B** – [[Brachioradialis]]
*   **E** – Extensors of the wrist and fingers
*   **A** – Anconeus
*   **S** – [[Supinator]]
*   **T** – Triceps brachii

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
