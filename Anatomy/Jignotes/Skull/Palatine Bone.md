---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1050
---
### The Palatine Bone

The palatine bones are a pair of L-shaped bones situated in the posterior region of the [[nasal cavity]]. They are critical structural components of the facial skeleton (viscerocranium) that bridge the neurocranium and the face. 

#### Major Contributions to Skull Cavities
Each palatine bone contributes significantly to the formation of multiple regions in the skull:
*   **Nasal Cavity:** Forms the posterior aspect of the lateral wall and the floor of the nasal cavity.
*   **Oral Cavity:** Forms the posterior portion of the roof of the mouth, specifically contributing to the [[hard palate]].
*   **Orbit:** Forms the posterior-most part of the floor of the [[orbit]].
*   **Fossae:** Contributes to the boundaries of the [[pterygopalatine fossa]].

#### Structural Components
Structurally, each palatine bone is uniquely L-shaped, consisting of **two primary plates** and **three associated processes**.

> [!warning] Diagram Alert
> L-shaped palatine bone highlighting its perpendicular and horizontal plates, and the pyramidal, orbital, and sphenoidal processes

**1. Plates of the Palatine Bone**
*   **Horizontal Plate:**
    *   Extends medially to form the posterior one-fourth of the bony palate.
    *   It possesses two surfaces (nasal and palatine) and four borders.
    *   The posterior border is free and gives rise to the prominent posterior nasal spine in the midline.
*   **Perpendicular Plate:**
    *   An oblong, vertically oriented bony plate that forms part of the lateral wall of the nasal cavity.
    *   It has two surfaces and four borders.
    *   It articulates anteriorly with the maxilla. Behind the maxillary hiatus, this articulation encloses the greater palatine canal, which runs downwards and forwards.

**2. Processes of the Palatine Bone**
*   **Pyramidal Process:** Projects downwards and backwards from the exact junction where the horizontal and perpendicular plates meet. Its inferior surface is perforated by the lesser palatine foramina.
*   **Orbital Process:** Projects upwards and laterally from the superior border of the perpendicular plate. Its superior, triangular surface forms the posterior part of the floor of the orbit.
*   **Sphenoidal Process:** Projects upwards and medially from the superior border of the perpendicular plate. Its lateral surface directly articulates with the medial pterygoid plate of the sphenoid bone. The superior surface forms the inferior boundary of the palatinovaginal canal.

> **Mnemonic to remember the Palatine Processes:**
> **"POS"** -> **P**yramidal, **O**rbital, **S**phenoidal processes.
> *(Think of the Palatine bone acting like a central "Point Of Sale" connecting the nasal cavity, orbit, and mouth)*.

#### Associated Foramina and Canals
The palatine bone houses or helps form several important passageways for major neurovascular structures:

| Foramen / Canal | Location / Formation | Transmitted Structures |
| :--- | :--- | :--- |
| **Greater Palatine Canal & Foramen** | Formed by the articulation between the perpendicular plate of the palatine bone and the maxilla. | Greater palatine nerve, anterior, middle, and posterior palatine nerves, and greater palatine vessels. |
| **Lesser Palatine Foramina** | Pierces the inferior surface of the pyramidal process. | Lesser palatine nerve and vessels. |
| **Palatinovaginal Canal** | Formed by the upper surface of the sphenoidal process articulating with the vaginal process of the medial pterygoid plate. | Pharyngeal branch of the pterygopalatine ganglion and small pharyngeal branch of the maxillary artery. |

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
