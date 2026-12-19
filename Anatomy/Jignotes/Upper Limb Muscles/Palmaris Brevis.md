---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 408
---
# Palmaris Brevis

**Morphology and Embryological Significance**
* The Palmaris brevis is a thin, quadrilateral subcutaneous muscle located entirely within the [[superficial fascia]] on the medial (ulnar) side of the palm.
* Morphologically, it is highly significant as it represents a human remnant of the panniculus carnosus—a layer of striated muscle situated deep to the subcutaneous fascia that is well-developed in lower animals. Other human derivatives of the panniculus carnosus include the [[platysma]] in the neck and the dartos muscle in the scrotum.

**Origin and Insertion**
Unlike most skeletal muscles that connect bone to bone, the Palmaris brevis connects connective tissue to the skin. 
* **Origin:** It arises from the anterior surface of the [[flexor retinaculum]] and the medial border of the central portion of the [[palmar aponeurosis]].
* **Insertion:** The muscle fibers course transversely and medially to insert directly into the [[dermis]] of the [[skin]] along the ulnar border of the hand.

> [!warning] Diagram Alert
> palmaris brevis muscle in the superficial fascia of the medial palm showing its transverse fibers inserting into the dermis

**Nerve Supply and Vascular Supply**
* **Nerve Supply:** It is uniquely innervated by a tiny twig from the superficial branch of ulnar nerve (root value C8, T1). *Note: The Palmaris brevis is the only muscle supplied by the superficial branch of the [[ulnar nerve]], as the rest of the ulnar-innervated intrinsic hand muscles are supplied by the deep branch of ulnar nerve.*
* **Blood Supply:** Primarily supplied by the palmar branches of the ulnar artery.

**Anatomical Relations**
* The muscle lies completely within the superficial fascia covering the hypothenar eminence.
* It courses **superficial** to the ulnar artery and the superficial terminal branch of ulnar nerve. Its superficial position allows it to offer a degree of mechanical protection to these crucial neurovascular structures as they exit [[Guyon's canal]] and enter the palm.

**Actions and Clinical Significance**
* Contraction of the Palmaris brevis pulls on the overlying skin, which sharply **wrinkles the skin** on the ulnar side of the palm.
* By wrinkling the skin and pulling the ulnar border medially, it deepens the hollow of the palm. This action stabilizes the palmar skin and significantly **improves the grip** of the hand when grasping spherical objects. 

> *Mnemonic:* To remember its primary function, think **P**almaris **B**revis = **P**rovides **B**etter grip.

**Summary of the Palmaris Brevis Muscle**

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Flexor retinaculum and medial border of the palmar aponeurosis |
| **Insertion** | Dermis of the skin on the ulnar border of the hand |
| **Nerve Supply** | Superficial branch of ulnar nerve (C8, T1) |
| **Action** | Wrinkles the palmar skin, deepens the palmar hollow, and improves grip |
| **Embryology** | Derivative of the panniculus carnosus |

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
