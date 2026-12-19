---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1100
---
# Ligamentum Nuchae

The Ligamentum Nuchae (or nuchal ligament) is a thick, prominent, and triangular fibro-elastic sheet located in the median plane of the posterior neck (nape). It serves as a vital structural and functional component of the cervical region, acting as a median septum that separates the muscles of the two sides of the neck.

#### Morphology and Structure
*   **Shape:** It is a large, triangular fibrous sheet.
*   **Tissue Type:** It is primarily composed of fibro-elastic connective tissue, allowing for both strength and a degree of elasticity.
*   **Positional Extension:** It extends from the base of the skull down to the base of the neck, running longitudinally along the tips of the cervical spinous processes. 

> [!warning] Diagram Alert
> Sagittal view of the cervical spine showing the triangular Ligamentum Nuchae attaching to the external occipital protuberance and the spinous processes of the cervical vertebrae

#### Anatomical Attachments
The triangular shape of the ligament provides three main borders/attachments:
1.  **Superior Attachment (Base):** Attached to the External occipital protuberance and the median nuchal line of the occipital bone.
2.  **Anterior Attachment (Deep Border):** Attached securely to the posterior tubercle of the atlas (C1) and the spinous processes of the remaining [[Cervical vertebrae]], specifically including the spine of the axis (C2). 
3.  **Posterior Attachment (Superficial/Free Border):** Forms a free, thickened subcutaneous margin extending from the external occipital protuberance down to the tip of the spinous process of the seventh cervical vertebra (C7, vertebra prominens). Inferior to C7, it continues down the back as the supraspinous ligament.

#### Functional Significance
*   **Muscle Attachment Site:** The spinous processes of the typical cervical vertebrae (C3-C6) are relatively short and bifid, making direct muscle attachment difficult. The Ligamentum Nuchae substitutes for bone, providing a broad, strong median septum for the origins of adjacent posterior neck muscles.
*   **Structural Support:** It assists in supporting the weight of the head and limits excessive forward flexion of the neck.
*   **Dural Connection:** Anatomical studies note a relationship between the nuchal ligament and the spinal dura mater in the craniocervical region, which may play a role in dural tension during neck movements.

#### Muscles Attached to the Ligamentum Nuchae
Several key muscles of the back and neck utilize the ligamentum nuchae as a medial point of origin. 

| Muscle | Origin / Attachment Point | Function / Nerve Supply |
| :--- | :--- | :--- |
| **Trapezius** | Medial third of the superior nuchal line, external occipital protuberance, **ligamentum nuchae**, and spinous process of C7. | Shrugs and elevates the shoulder; supplied by the Spinal Accessory nerve (CN XI). |
| **Deep Extensors** | Deep fascial slips and muscle fibers attach along the length of the ligamentum nuchae to reach the spinous processes. | Extend and stabilize the cervical spine. |

*Mnemonic to remember the major superficial muscle originating from the Ligamentum Nuchae:*
**TENT** 
**T**rapezius 
**E**xternal occipital protuberance 
**N**uchal line (superior)
**T**hick Ligamentum nuchae 

#### Comparative and Clinical Anatomy
*   **Quadrupeds vs. Humans:** The ligament is notably better developed and highly elastic in large quadrupeds (such as horses and cows). In these animals, the heavy head hangs forward, and the highly elastic ligamentum nuchae functions to passively support the weight of the head against gravity without expending muscle energy.
*   **Clinical Relevance:** Clinical anatomy of the ligamentum nuchae is relevant in cases of whiplash, severe flexion injuries, and cervicogenic headaches, where the fascial and dural connections can generate pain pathways. 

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
