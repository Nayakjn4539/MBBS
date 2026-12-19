---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 498
---

# Apex of Lung

The apex is the blunt, superior, and conical end of the lung that projects upwards into the root of the neck. It is a critical anatomical region due to its extension beyond the protective bony cage of the thorax and its close proximity to major neurovascular structures.

#### Anatomical Position and Surface Marking
*   **Anterior Extension:** The apex projects above the level of the anterior end of the first rib. It reaches nearly **2.5 cm above the medial one-third of the [[clavicle]]**, situated just medial to the supraclavicular fossa.
*   **Posterior Extension:** Posteriorly, the apex lies level with the vertebral body of **C7 or T1**, or precisely at the C7–T1 intervertebral disc.
*   **Surface Marking:** It coincides completely with the dome of the [[cervical pleura]] and is drawn clinically as a convex line directed upwards, rising 2.5 cm above the medial third of the clavicle. 

#### Coverings and Protection
Despite extending outside the thoracic cage, the apex is firmly protected and encapsulated by two vital layers:
1.  **Cervical pleura:** The dome-like upward continuation of the parietal pleura.
2.  **Suprapleural membrane (Sibson's fascia):** A dense fascial layer that completely covers the cervical pleura, providing structural support to the apex and separating it from the root of the neck.

#### Anatomical Relations
The apex occupies a crowded space at the superior thoracic aperture (thoracic inlet) and shares an intimate relationship with major vessels:
*   **Vascular Grooving:** The apex is prominently grooved by the **subclavian artery** on its medial side and anteriorly. 
*   **Orientation:** The apex lies directly posterior (and posteroinferior) to the first part of the subclavian artery.

> [!warning] Diagram Alert
> coronal section of the root of the neck showing the apex of the lung extending above the first rib and clavicle, covered by the cervical pleura and suprapleural membrane, with the subclavian artery directly grooving its medial and anterior surface

#### Mnemonic
To easily remember the structures intimately related to and covering the apex, use the mnemonic **"ASS"**:
*   **A**rtery (Subclavian artery grooves the medial/anterior aspect)
*   **S**uprapleural membrane (Outer fascial covering)
*   **S**erous membrane (Cervical pleura inner covering)

#### Clinical Anatomy
*   **Vulnerability to Trauma:** Because the apex of the lung and its pleural coverings project 2.5 cm above the clavicle into the root of the neck, stab wounds or penetrating injuries to the lower neck can easily puncture the lung, leading to a pneumothorax (lung collapse).
*   **Apical Lung Tumors (Pancoast Tumors):** A malignant growth at the apex of the lung can locally invade the closely related subclavian artery, the lower trunk of the brachial plexus (causing upper limb pain/weakness), or the cervical sympathetic chain (leading to Horner's syndrome, characterized by ptosis, miosis, and anhidrosis).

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
