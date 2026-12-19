---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 372
---

# Rhomboideus Major

> [!warning] Diagram Alert
> posterior view of the upper back demonstrating the origin and insertion of the rhomboideus major and minor muscles

#### Overview
The rhomboideus major (commonly known as the rhomboid major) is a quadrilateral sheet of muscle located in the upper back. It belongs to the superficial extrinsic group of back muscles that connect the upper limb to the vertebral column. It lies immediately inferior to the rhomboid minor and works synergistically with it to control the movement and stability of the shoulder girdle.

#### Anatomical Attachments
*   **Origin:** It arises via tendinous fibers from the spinous processes of the T2 vertebra to the T5 vertebra (T2–T5) and the corresponding supraspinous ligaments.
*   **Insertion:** The muscle fibers descend laterally and insert onto the medial border of the [[scapula]], specifically in the region between the root of the spine of the scapula and the inferior angle. Most of its fibers end in a tendinous band that attaches to the medial border via a thin membrane.

#### Neurovascular Supply
*   **Nerve Supply:** It is innervated by the dorsal scapular nerve (root value: C5).
*   **Blood Supply:** Primarily supplied by the dorsal scapular artery (which frequently arises as the deep branch of the transverse cervical artery).

#### Actions
*   **Retraction:** Its primary function is the retraction of the scapula, pulling the shoulder blade medially towards the vertebral column.
*   **Stabilization:** It braces and steadies the scapula against the [[thoracic wall]] during various movements of the arm.
*   **Rotation:** It assists in the downward rotation of the scapula, depressing the glenoid cavity.

#### Anatomical Relations
*   **Superficial:** The muscle is largely covered by the broad, overlying [[trapezius muscle]].
*   **Deep:** It lies superficial to the deep muscles of the back (such as the erector spinae) and the posterior aspect of the thoracic cage.
*   **Superior:** It borders the inferior margin of the rhomboid minor muscle.

#### Clinical Anatomy
*   **Muscle Testing:** To test the integrity of the rhomboideus major, the patient is asked to place their hands on their hips and push their elbows backward against the physician's resistance. This forcefully retracts the scapula, allowing the contracting muscle belly to be palpated deep to the trapezius.
*   **Nerve Injury:** Damage to the dorsal scapular nerve results in weakness or loss of scapular retraction. This can lead to a mild lateral displacement of the scapula at rest and a subtle form of scapular winging (which is distinct from the severe winging seen in [[serratus anterior]] paralysis).

#### Summary 

| Feature | Description |
| :--- | :--- |
| **Muscle Name** | Rhomboideus major |
| **Origin** | Spinous processes of T2–T5 and supraspinous ligaments |
| **Insertion** | Medial border of the scapula (between the root of the spine and inferior angle) |
| **Nerve Supply** | Dorsal scapular nerve (C5) |
| **Arterial Supply** | Dorsal scapular artery |
| **Primary Action** | Retraction of the scapula |

***Mnemonic***
**R**homboids **R**eally **R**etract! (A simple reminder that the core action of the rhomboid muscles is the retraction of the scapula).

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
