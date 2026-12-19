---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1049
---
# Vomer

### Classification and Location
* The vomer is an unpaired bone of the facial skeleton or viscerocranium.
* It is centrally located within the skull and forms the posteroinferior portion of the [[nasal septum]]. 
* Its primary role is to divide the nasal cavity into right and left halves, specifically separating the two posterior nasal apertures (choanae) in the midline.

### Anatomical Features and Articulations
The vomer is a flat, plow-shaped bone that presents with distinct borders, each articulating with surrounding cranial and facial bones:

*   **Superior Border:** This is the thickest part of the bone. It splits into two divergent wings known as the **alae**. These alae articulate with the rostrum of the [[sphenoid bone]].
*   **Inferior Border:** It articulates with the midline of the bony palate (specifically formed by the nasal crests of the maxillary and palatine bones).
*   **Lateral Border of Alae:** The lateral border of each ala of the vomer comes into relationship with the vaginal process of the medial pterygoid plate. It overlaps this process from above to enclose the **vomerovaginal canal**.

### Associated Canals
| Canal | Formation | Contents |
| :--- | :--- | :--- |
| **Vomerovaginal canal** | Formed by the articulation between the lateral border of the vomer's ala and the vaginal process of the medial pterygoid plate. | Transmits a branch of the pharyngeal nerve and vessels. |

### Clinical Significance
* The vomer, alongside the perpendicular plate of the ethmoid bone and the septal cartilage, constructs the structural foundation of the nasal septum.
* Congenital or traumatic deviation of these midline structures can result in a deviated nasal septum. This causes one nasal cavity to become significantly narrower than the other, which can lead to airflow obstruction and breathing difficulties.

> [!warning] Diagram Alert
> sagittal section of the nasal cavity showing the vomer, perpendicular plate of the ethmoid bone, and septal cartilage forming the nasal septum

***Mnemonic*** 
To remember the three main components that make up the nasal septum, remember:
**V**ery **E**pic **S**eptum!
*   **V**omer
*   **E**thmoid (Perpendicular plate)
*   **S**eptal cartilage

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
