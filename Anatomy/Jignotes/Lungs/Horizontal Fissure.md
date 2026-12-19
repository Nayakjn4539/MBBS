---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 497
---

# Horizontal Fissure

### Horizontal Fissure of the Lung

**Definition and Location**
* The **horizontal fissure** is a major anatomical cleft normally found exclusively in the [[Right lung]].
* It runs transversely across the costal surface of the lung, serving to separate the Superior lobe from the wedge-shaped Middle lobe. 

**Anatomical Course and Surface Marking**
The surface projection of the horizontal fissure is highly relevant for clinical examinations and can be traced using the following thoracic landmarks:
1. **Anterior Origin:** It begins at the anterior border of the right lung, at the level of the **fourth costal cartilage** (right sternal border).
2. **Lateral Course:** It runs horizontally backwards and laterally across the chest wall.
3. **Termination:** It intersects and meets the [[Oblique fissure]] in the **midaxillary line** at the level of the **fifth rib**.

**Regional Relationships**
The horizontal fissure acts as a boundary for the lobes and their respective bronchopulmonary segments on the anterior and lateral aspects of the right lung.

| Location Relative to Fissure | Lobe | Bronchopulmonary Segments Included |
| :--- | :--- | :--- |
| **Superior** | Superior Lobe | Apical, Posterior, Anterior |
| **Inferior** | Middle Lobe | Lateral, Medial |

**Anatomical Variations**
The development and completeness of the horizontal fissure are highly variable among individuals:
* **Incomplete or Absent:** The right horizontal fissure is atypical (either incomplete or entirely absent) in a vast majority of cases, ranging from 62% to 88% of individuals. 
* **Left-Sided Variant:** Although typically absent on the left, an occasional left horizontal fissure can present as a normal anatomical variant.

**Clinical and Radiological Significance**
* **Radiographic Appearance:** In a standard frontal (PA) chest radiograph, the horizontal fissure is usually visible as a fine transverse line in the mid-right lung field. On high-resolution CT scans, it is identifiable as a delicate curvilinear band extending from the lateral costal surface toward the hilum.
* **Surgical Importance:** Preoperative identification of the completeness of the horizontal fissure is crucial prior to a lobectomy. Patients with an incomplete fissure are more prone to developing postoperative air leaks across the lobar boundary and may require further procedures, such as surgical stapling.

**Mnemonic**
To remember which lung has the horizontal fissure (and thus 3 lobes) vs. the heart valves:
* **"Right is Tri, Left is Bi"**
The **Tri**cuspid valve and **Tri**-lobed lung (which requires the horizontal fissure) are on the **Right** side of the body. 
The **Bi**cuspid valve and **Bi**-lobed lung (which lacks the horizontal fissure) are on the **Left** side.

> [!warning] Diagram Alert
> anterior and lateral views of the right lung showing the course of the horizontal and oblique fissures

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
