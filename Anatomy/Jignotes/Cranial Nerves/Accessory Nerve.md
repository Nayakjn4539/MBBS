---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1027
---
# Accessory Nerve

### Accessory Nerve (Cranial Nerve XI)

The accessory nerve is the eleventh cranial nerve. It is a purely motor nerve composed of two distinct parts: a cranial root and a spinal root. 

#### Functional Components
*   **Special Visceral Efferent (SVE) / Branchial Motor:** Both the cranial and spinal roots contain SVE fibers, which supply striated muscles derived from the branchial arches.

#### Nuclei of Origin
The nerve fibers arise from two distinct nuclei located in the brainstem and the spinal cord:
1.  **Cranial Root:** Arises from the lower (caudal) part of the [[nucleus ambiguus]] located in the medulla oblongata.
2.  **Spinal Root:** Arises from the spinal nucleus situated in the anterior gray column (ventral horn) of the upper five or six cervical segments (C1–C5/C6) of the spinal cord.

#### Course and Relations
The two roots have distinct origins and initial courses before briefly uniting and then separating to reach their respective target organs.

**Cranial Root**
*   Emerges from the anterior surface of the medulla oblongata as a series of rootlets in the postolivary groove (between the olive and the inferior cerebellar peduncle), immediately caudal to the rootlets of the vagus nerve (CN X).
*   Runs laterally in the posterior cranial fossa to reach the jugular foramen.

**Spinal Root**
*   Emerges as a series of rootlets from the lateral aspect of the spinal cord, midway between the anterior and posterior nerve roots.
*   The rootlets unite to form a single trunk that ascends vertically within the vertebral canal, posterior to the ligamentum denticulatum.
*   Enters the cranial cavity by passing upwards through the foramen magnum, lying behind the vertebral artery.
*   Courses upwards and laterally to cross the jugular tubercle and approaches the jugular foramen.

**Union and Exit**
*   The cranial and spinal roots unite briefly and leave the skull together through the middle part of the jugular foramen (sharing the same dural sheath as the vagus nerve).
*   Immediately after exiting the skull, the two roots separate.

**Extracranial Distribution**
*   **Cranial Part:** The cranial root completely fuses with the inferior ganglion of the vagus nerve. Its fibers are distributed via the pharyngeal, recurrent laryngeal, and superior laryngeal branches of the vagus to the musculature of the soft palate, pharynx, and larynx. 
*   **Spinal Part:** This is often considered the *de facto* accessory nerve. 
    *   It descends posterolaterally in the neck, passing either medial or lateral to the internal jugular vein.
    *   It crosses the anterior border of the [[sternocleidomastoid]] muscle, pierces its deep surface, and supplies it.
    *   It then emerges from the posterior border of the sternocleidomastoid to obliquely cross the posterior triangle of the neck.
    *   Finally, it passes beneath the anterior border of the trapezius muscle to provide its motor innervation.

> [!warning] Diagram Alert
> flowchart showing the distinct origins, union at the jugular foramen, and eventual peripheral distribution of the cranial and spinal roots of the accessory nerve

#### Muscles Supplied by the Accessory Nerve

| Nerve Root | Muscles Innervated | Exceptions |
| :--- | :--- | :--- |
| **Cranial Root** (via Vagus Nerve) | Muscles of the soft palate, pharynx, and larynx | *Tensor veli palatini* (supplied by V3), *Stylopharyngeus* (supplied by IX), *Cricothyroid* (supplied by external laryngeal nerve of X) |
| **Spinal Root** | Sternocleidomastoid and Trapezius | None |

#### Clinical Anatomy and Applied Aspects
*   **Vulnerability in the Posterior Triangle:** The spinal root of the accessory nerve is highly superficial as it crosses the posterior triangle of the neck. It is notoriously vulnerable to iatrogenic injury during surgical procedures in this area, particularly during a lymph node biopsy or excision of a benign mass.
*   **Clinical Testing:**
    *   *Trapezius:* Ask the patient to shrug their shoulders against the downward resistance applied by the physician's hands.
    *   *Sternocleidomastoid:* Ask the patient to turn their head to the opposite side against resistance applied to the patient's chin. (Note: The right sternocleidomastoid turns the head to the left, and vice versa).
*   **Signs of Paralysis:** 
    *   Injury to the spinal root results in a lower motor neuron lesion. 
    *   The patient will present with weakness in shrugging the ipsilateral shoulder, leading to a "dropped shoulder" and lateral winging of the scapula.
    *   Weakness in rotating the head to the contralateral side.
*   **Spasmodic Torticollis (Wry Neck):** Irritation or abnormal stimulation of the spinal root can lead to clonic spasms of the sternocleidomastoid and trapezius muscles, causing the head to involuntarily turn and tilt.

> **Mnemonic:** 
> To remember the muscles supplied by the spinal root, think of **ST** (Spinal Tract / Special Thanks): **S**ternocleidomastoid and **T**rapezius.
> To remember its function, think of the number **11** (CN XI) — it looks like two arms raised straight up to **shrug the shoulders**.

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
