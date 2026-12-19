---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1197
---
# Lateral Rectus

### Lateral Rectus Muscle

**Anatomical Attachments**
*   **Origin**: The lateral rectus arises from the lateral part of the Common tendinous ring (Annulus of Zinn). Its origin specifically spans across the superior orbital fissure.
*   **Insertion**: The muscle fibers pass anteriorly along the lateral wall of the orbit to insert into the [[Sclera]] of the eyeball, approximately 7 mm posterior to the corneoscleral junction (limbus) and anterior to the equator of the globe.

**Nerve and Blood Supply**
*   **Nerve Supply**: It is innervated exclusively by the [[Abducent nerve]] (Cranial Nerve VI). The nerve enters the orbit through the superior orbital fissure, passing within the common tendinous ring, and pierces the medial (ocular) surface of the lateral rectus muscle. 
*   **Blood Supply**: The muscle receives its vascular supply primarily from the lateral muscular branches of the Ophthalmic artery and the lacrimal artery. 

**Actions and Testing**
*   **Primary Action**: **Abduction** of the eyeball. Contraction of the lateral rectus pulls the pupil laterally, directing the gaze away from the midline (visual axis).
*   **Clinical Testing**: To isolate and test the function of the lateral rectus, the physician instructs the patient to track a target (like a finger or pen) purely *laterally* in the horizontal plane.

### Summary of the Lateral Rectus

| Feature | Description |
| :--- | :--- |
| **Origin** | Lateral aspect of the common tendinous ring |
| **Insertion** | Lateral surface of the sclera, anterior to the equator |
| **Nerve Supply** | Abducent nerve (CN VI) |
| **Action** | Abduction of the eye |

**Clinical Anatomy**
*   **Abducent Nerve Palsy**: Because the lateral rectus is solely responsible for abduction, injury to the Abducent nerve (CN VI) completely paralyzes this muscle.
*   **Medial Squint (Esotropia)**: Following paralysis of the lateral rectus, the unopposed action of the medial rectus muscle pulls the affected eye medially, resulting in a medial (internal) squint.
*   **Diplopia**: The patient will present with horizontal double vision (diplopia) that worsens when they attempt to gaze toward the affected side.
*   **False Localizing Sign**: The Abducent nerve has the longest intradural course of any cranial nerve. Because of this long, vulnerable path, it is frequently stretched or compressed during conditions of generalized increased intracranial pressure. A lateral rectus palsy may thus present as a "false localizing sign" that does not necessarily point to a localized lesion near the nerve's nucleus.

**Mnemonics**
*   **LR6 SO4 Rest 3**: The most effective formula for remembering the innervation of the extraocular muscles. **L**ateral **R**ectus is supplied by Cranial Nerve **6** (Abducent), **S**uperior **O**blique by Cranial Nerve **4** (Trochlear), and all **Rest** are innervated by Cranial Nerve **3** (Oculomotor). 
*   **SINs** (*Superior Intorsion*): Not directly for the lateral rectus, but useful for ruling out actions. The lateral rectus is a pure abductor and has no secondary torsional actions. 

> [!warning] Diagram Alert
> Transverse and superior views of the right orbit showing the origin of the lateral rectus from the common tendinous ring, its course along the lateral wall, and its insertion onto the globe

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
