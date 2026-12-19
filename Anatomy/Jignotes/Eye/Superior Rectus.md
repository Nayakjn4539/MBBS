---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1198
---
# Superior Rectus

### Superior Rectus Muscle

> [!warning] Diagram Alert
> sagittal section of the orbit showing the superior rectus lying inferior to the levator palpebrae superioris and attaching to the eyeball

The **superior rectus** is one of the four straight voluntary extraocular muscles that control the movements of the eyeball within the orbit. It is a miniature ribbon-like muscle characterized by a short tendon of origin and a long tendon of insertion. 

#### Anatomical Attachments and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the upper part of the Common tendinous ring at the apex of the orbit. |
| **Insertion** | Inserts into the anterosuperior aspect of the [[Sclera]] of the eyeball, anterior to the equator. |
| **Nerve Supply** | Innervated by the superior division of the Oculomotor nerve (Cranial Nerve III). |

#### Actions of the Superior Rectus
The orientation of the superior rectus means it pulls the eyeball towards the visual axis, resulting in a combination of movements rather than just a single motion:
*   **Primary Action:** *Elevation* (moving the pupil upward).
*   **Secondary Actions:** *Adduction* (moving the pupil medially towards the nose) and *Intorsion* (medial rotation of the eyeball).

#### Important Anatomical Relations
*   **Superiorly:** The superior rectus is situated immediately beneath the [[levator palpebrae superioris]] muscle. 
*   **Fascial Connections:** The fascial sheath of the superior rectus blends intimately with that of the overlying levator palpebrae superioris to form conjoint fascial sheaths.
*   **Neurovascular Relations:** The superior division of the oculomotor nerve passes between the superior rectus and the levator palpebrae superioris, providing motor innervation to both of these muscles.

#### Clinical Testing and Application
When assessing cranial nerve integrity, it is important to isolate the superior rectus from other elevator muscles (like the inferior oblique). To clinically isolate and test the function of the superior rectus, the patient is instructed to track the physician's finger *laterally* (to abduct the eye) and then *upward*. 

*Mnemonic for Extraocular Muscle Innervation:*
**LR6 SO4 rest 3**
*   **L**ateral **R**ectus is supplied by CN **VI** (Abducens).
*   **S**uperior **O**blique is supplied by CN **IV** (Trochlear).
*   The **rest** of the extraocular muscles, which includes the Superior Rectus, are supplied by CN **III** (Oculomotor).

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
