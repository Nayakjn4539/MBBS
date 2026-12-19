---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1195
---
# Medial Rectus

### Medial Rectus Muscle

#### Origin and Insertion
*   **Origin:** The medial rectus arises from the medial aspect of the common tendinous ring (annulus of Zinn), a fibrous ring that surrounds the optic canal and the central part of the superior orbital fissure at the apex of the orbit. 
*   **Insertion:** The muscle fibers pass anteriorly along the medial wall of the orbit and insert into the anteromedial surface of the sclera, just behind the corneoscleral junction (limbus) and anterior to the equator of the eyeball.

#### Nerve and Blood Supply
*   **Nerve Supply:** It is innervated by the inferior division of the Oculomotor nerve (Cranial Nerve III). The motor nucleus governing this muscle is located in the ventromedial part of the oculomotor nuclear complex in the midbrain.
*   **Blood Supply:** Arterial supply is derived from the muscular branches of the ophthalmic artery.

#### Actions and Kinematics
*   **Primary Action:** The sole action of the medial rectus is **adduction** of the eyeball (turning the cornea medially towards the nose/visual axis).
*   **Axis of Movement:** This adduction movement takes place strictly around a vertical axis.

#### Clinical Testing
To clinically isolate and test the integrity of the medial rectus muscle, the examining physician asks the patient to track a finger moving *medially* in the horizontal plane. 

#### Applied Anatomy and Lesions
*   **Oculomotor Nerve Palsy:** A lesion affecting the oculomotor nerve (CN III) results in the paralysis of the medial rectus (along with superior rectus, inferior rectus, and inferior oblique). The loss of medial pull allows the intact lateral rectus (innervated by CN VI) to act unopposed, causing the affected eye to deviate laterally. This presents clinically as a divergent (lateral) [[strabismus]].
*   **Conjugate Gaze:** To look to one side (e.g., looking left), the left lateral rectus and the right medial rectus must fire simultaneously. This highly coordinated movement is facilitated by the medial longitudinal fasciculus (MLF), which links the abducent nucleus of one side to the oculomotor nucleus of the opposite side. 

> [!warning] Diagram Alert
> superior view of the orbit showing the common tendinous ring and the horizontal arrangement of the medial and lateral rectus muscles attaching to the eyeball

#### Summary Table 

| Feature | Description |
| :--- | :--- |
| **Muscle Type** | Voluntary extraocular skeletal muscle |
| **Origin** | Medial part of the common tendinous ring |
| **Insertion** | Medial surface of the sclera (anterior to the equator) |
| **Innervation** | Inferior branch of Oculomotor nerve (CN III) |
| **Primary Action** | Adduction of the eyeball |

#### Mnemonic
To easily remember the nerve supply of the extraocular muscles, use the classic chemical-like formula:
***"LR6 SO4 rest 3"***
*   **L**ateral **R**ectus = CN VI (Abducent)
*   **S**uperior **O**blique = CN IV (Trochlear)
*   **Rest** of the muscles (including the **Medial Rectus**) = CN III (Oculomotor).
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
