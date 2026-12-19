---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1196
---
# Inferior Rectus

### Inferior Rectus Muscle

**Origin and Insertion**
*   **Origin:** The inferior rectus muscle originates from the lower part of the Common tendinous ring (annulus of Zinn) at the apex of the bony orbit. 
*   **Insertion:** The muscle fibers travel forward along the floor of the orbit and insert into the inferior surface of the [[Sclera]], just posterior to the corneoscleral junction.

> [!warning] Diagram Alert
> lateral view of the bony orbit showing the origin of the inferior rectus from the common tendinous ring and its insertion onto the inferior sclera of the eyeball

**Nerve Supply**
*   The inferior rectus is innervated by the inferior division of the Oculomotor nerve (Cranial Nerve III).

**Actions of the Inferior Rectus**
The movements produced by the inferior rectus depend on the visual axis and the anatomical position of the muscle relative to the eyeball:
*   *Primary Action:* **Depression** of the eyeball (directing the gaze downward).
*   *Secondary Actions:* **Adduction** (turning the eye medially) and **Extorsion** (rotating the 12 o'clock meridian of the eye laterally). 

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Common tendinous ring, |
| **Insertion** | Inferior surface of the sclera |
| **Innervation** | Inferior division of Oculomotor nerve (CN III),, |
| **Primary Action** | Depression, |
| **Secondary Actions** | Adduction and Extorsion, |

**Clinical Testing**
*   To specifically isolate and test the function of the inferior rectus, the physician asks the patient to track a finger *laterally* (to align the visual axis with the axis of the muscle) and then *downward*. 

**Clinical Anatomy**
*   **Cranial Nerve III Palsy:** Damage to the oculomotor nerve results in the paralysis of the inferior rectus, along with the superior rectus, medial rectus, and inferior oblique. This condition heavily restricts the mobility of the eye and is commonly associated with a "down and out" resting eye position, [[Strabismus]], and diplopia (double vision).

**Mnemonic**
To remember the nerve supply of the extraocular muscles, use the classic formula:
*   ***LR6 SO4 rest 3***.
*   **L**ateral **R**ectus = CN 6
*   **S**uperior **O**blique = CN 4
*   The **rest** (including the inferior rectus) = CN **3**.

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
