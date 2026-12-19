---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 563
---

# Subcostal Plane

The **subcostal plane** is a significant horizontal (transverse) imaginary plane used in clinical anatomy and surface marking to map the abdominal cavity and its underlying viscera. 

#### Anatomical Landmarks and Level
*   **Anteriorly:** It connects the lowest points of the costal margin on the right and left sides. This lowest point corresponds to the inferior border of the 10th costal cartilage.
*   **Posteriorly:** It passes through the upper border or the body of the L3 vertebra (third lumbar vertebra).

#### Role in Abdominal Topography
*   The subcostal plane serves as a major horizontal reference line. 
*   In various clinical and anatomical classification systems, the abdomen is divided into nine regions using two horizontal and two vertical (midclavicular) planes. The subcostal plane frequently serves as the **upper horizontal plane** in this grid (often acting as an alternative to the transpyloric plane).
*   When used in this nine-region model, the subcostal plane separates the superior row of regions (*epigastric and right/left hypochondriac regions*) from the middle row of regions (*umbilical and right/left lumbar regions*).

#### Key Visceral Relations
Several important abdominal structures lie on or are intersected by the subcostal plane:
1.  **Stomach:** The lowest limit of the greater curvature of the stomach descends to the level of the subcostal plane.
2.  **Intestines:** The third (horizontal) part of the [[duodenum]] lies directly on the subcostal plane, passing from right to left.
3.  **Urinary System:** The lower pole of the left [[kidney]] rests at the level of the subcostal plane. *(Note: The right kidney is positioned slightly lower due to the liver, with its lower pole typically resting at the umbilical plane)*.
4.  **Vascular Structures:** The origin of the inferior mesenteric artery from the abdominal aorta typically occurs at the L3 vertebral level, which directly correlates with the subcostal plane.

> [!warning] Diagram Alert
> Anterior view of the abdomen demonstrating the subcostal plane connecting the 10th costal cartilages across the body of the L3 vertebra, highlighting the horizontal part of the duodenum and lower pole of the left kidney

#### Mnemonic
To easily remember the defining landmarks of the Subcostal plane, remember the **"10 / 3 Rule"**:
*   **10**th Rib (Costal margin)
*   L**3** Vertebra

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
