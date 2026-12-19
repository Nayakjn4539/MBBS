---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1121
---
# Scalenovertebral Triangle

The scalenovertebral triangle is a critical anatomical space situated at the root of the neck. It is formed by an inverted V-shaped interval between the diverging medial borders of the [[Scalenus anterior]] and the Longus colli muscles. 

> [!warning] Diagram Alert
> boundaries and contents of the scalenovertebral triangle at the root of the neck

#### Boundaries
The borders defining the scalenovertebral triangle are highly specific and contain important musculoskeletal and vascular landmarks.

| Border/Boundary | Anatomical Structure |
| :--- | :--- |
| **Medial** | Lower oblique part of the Longus colli muscle. |
| **Lateral** | Medial border of the Scalenus anterior muscle. |
| **Apex** | Transverse process of the 6th cervical (C6) vertebra. |
| **Base** | 1st part of the Subclavian artery. |
| **Posterior Wall (Floor)** | Transverse process of the 7th cervical (C7) vertebra, ventral ramus of the 8th cervical (C8) nerve, neck of the 1st rib, and the cupola of the pleurae (cervical pleura). |

#### Contents
The triangle serves as a major conduit for neurovascular structures entering and exiting the cervical region. The primary contents include:
*   **First Part of the Vertebral Artery:** The [[Vertebral artery]] runs vertically upwards and backwards through this triangular space, passing from the base to the apex to enter the foramen transversarium of the C6 vertebra.
*   **Cervical Sympathetic Trunk:** The cervical part of the [[Sympathetic trunk]] is located within this space, ascending along the prevertebral region.

#### Important Relations
The neurovascular structures within the triangle (specifically the first part of the vertebral artery) have the following immediate anatomical relations:
*   **Anterior Relations:** Crossed by the carotid sheath and its contents (including the common carotid artery), the vertebral vein, the inferior thyroid artery, and, exclusively on the left side, the thoracic duct.
*   **Posterior Relations:** The transverse process of the C7 vertebra, the stellate ganglion, and the ventral rami of the C7 and C8 spinal nerves.

***Mnemonic to remember the main contents:*** 
**V**ery **S**pecial **T**riangle 
*   **V**ertebral artery
*   **S**ympathetic **T**runk 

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
