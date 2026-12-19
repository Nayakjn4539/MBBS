---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 368
---

# Trapezius Muscle

The trapezius muscle is a broad, flat, and superficial muscle covering the upper half of the back and the back of the neck. The right and left muscles together form a diamond or trapezium shape. 

> [!warning] Diagram Alert
> attachments of trapezius muscle on the posterior aspect of skull vertebral column and scapula

#### Origin and Insertion

The trapezius muscle has an extensive origin along the midline of the axial skeleton and a narrow insertion onto the pectoral girdle. 

| Muscle Fibers | Origin | Insertion |
| :--- | :--- | :--- |
| **Upper Fibers** | Medial one-third of the superior nuchal line, external occipital protuberance, and the [[ligamentum nuchae]]. | Posterior border of the lateral one-third of the [[clavicle]]. |
| **Middle Fibers** | Spines of the C7 vertebra and T1 vertebra to T12 vertebra, and the corresponding supraspinous ligaments. | Medial margin of the acromion process and the upper lip of the crest of the spine of the scapula. |
| **Lower Fibers** | Lower thoracic spines and supraspinous ligaments. | Apex of the triangular area at the medial end of the spine of the scapula (with an intervening [[bursa]]). |

#### Nerve Supply

*   **Motor Innervation:** Spinal root of the accessory nerve (cranial nerve XI).
*   **Sensory/Proprioceptive Innervation:** Ventral rami of the C3 spinal nerve and C4 spinal nerve.

#### Actions

The actions of the trapezius muscle are critical for the mobility and stability of the shoulder girdle:
*   **Upper Fibers:** Elevate the [[scapula]] (produces the motion of shrugging the shoulders).
*   **Middle Fibers:** Retract the scapula (pulls it medially towards the vertebral column, acting synergistically with the rhomboid muscles).
*   **Upper and Lower Fibers Combined:** Rotate the scapula forwards, which is essential for overhead abduction of the arm beyond 90 degrees (acting alongside the serratus anterior muscle).
*   **Overall Function:** Steadies the scapula against the chest wall during various movements of the arm.

*Mnemonic to remember the primary actions of the Trapezius: **SRO***
*   **S**hrugs the shoulder (Upper fibers)
*   **R**etracts the scapula (Middle fibers)
*   **O**verhead abduction (Upper & Lower fibers)

#### Embryological Development
The trapezius muscle is developmentally related to the sternocleidomastoid muscle. Both of these muscles develop from the branchial arch mesoderm and share their primary motor nerve supply from the spinal accessory nerve.

#### Structures Under Cover of the Trapezius
Due to its large superficial extent, a vast number of structures lie deep to the trapezius muscle:
*   **Muscles:** [[Latissimus dorsi]], [[levator scapulae]], rhomboid minor, rhomboid major, [[supraspinatus]], [[infraspinatus]], splenius capitis, and semispinalis capitis.
*   **Vessels and Nerves:** Spinal accessory nerve and the superficial branch of the transverse cervical artery (which course together on its deep surface).

#### Clinical Anatomy

*   **Clinical Testing:** The integrity of the trapezius muscle and the [[accessory nerve]] is tested by asking the patient to shrug their shoulders upward against downward resistance applied by the examiner.
*   **Accessory Nerve Injury:** The spinal accessory nerve is highly susceptible to iatrogenic injury during a lymph node biopsy or surgery in the posterior triangle of the neck. Injury results in the dropping of the shoulder contour and an inability to shrug the shoulder on the affected side. Overhead abduction is partly affected, though not completely lost, due to the intact function of the serratus anterior muscle.
*   **Torticollis (Wry Neck):** Spasm or contracture of the muscles innervated by the spinal accessory nerve—namely the trapezius muscle and the sternocleidomastoid muscle—can result in the characteristic abnormal head posture seen in [[torticollis]].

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
