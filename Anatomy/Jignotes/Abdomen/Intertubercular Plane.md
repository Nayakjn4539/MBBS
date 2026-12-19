---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 565
---

# Intertubercular Plane

### Intertubercular Plane (Transtubercular Plane)

The **intertubercular plane** (frequently referred to as the **transtubercular plane**) is a major transverse anatomical plane used for the clinical and anatomical mapping of the human abdomen. 

#### Anatomical Position and Level
*   **Surface Landmark:** It passes horizontally across the abdomen, connecting the bilateral tubercles of the iliac crests (which are bony prominences located about 5 cm posterior to the anterior superior iliac spines).
*   **Vertebral Level:** Posteriorly, this plane corresponds to the upper border of the body of the L5 vertebra.

#### Role in Abdominal Division
The transtubercular plane serves as the lower horizontal line in the grid used to divide the abdominal cavity into nine functional regions. 
*   It operates in conjunction with the upper horizontal plane (usually the transpyloric or subcostal plane) and the two vertical right and left midclavicular (lateral) planes.
*   **Regions Separated:** It forms the boundary that separates the middle row of abdominal regions (the right lumbar, umbilical, and left lumbar regions) from the lower row of abdominal regions (the right iliac, hypogastric/pubic, and left iliac regions).

> [!warning] Diagram Alert
> nine anatomical regions of the anterior abdominal wall showing the horizontal and vertical planes

#### Key Anatomical Landmarks & Intersections
The intersection of the transtubercular plane with the right lateral (midclavicular) plane is an extremely high-yield topographical landmark for several structures in the right iliac fossa:
*   **Ileocaecal valve (Orifice):** Surface marking is located exactly at the point of intersection between the transtubercular plane and the right lateral plane.
*   **Base of the Appendix:** Located approximately 2 cm below the intersection of the transtubercular and right lateral planes.
*   **Root of the Mesentery:** The attachment of the mesentery of the small intestine is marked by an oblique line extending from the duodenojejunal flexure (1 cm below the transpyloric plane) down to the junction of the right lateral and transtubercular planes.
*   **Superior Mesenteric Artery:** The surface projection of this artery forms a curve that terminates near the intersection of the transtubercular and right lateral planes.
*   **Inferior Vena Cava:** The formation of the IVC (by the union of the right and left common iliac veins) occurs just below the transtubercular plane at the L5 vertebral level.

#### Comparison of Major Horizontal Abdominal Planes

| Feature | Transtubercular Plane | Transpyloric Plane (of Addison) | Subcostal Plane |
| :--- | :--- | :--- | :--- |
| **Bony Landmark** | Tubercles of the iliac crests | Tips of the 9th costal cartilages | Just below the 10th ribs (lowest point of costal margin) |
| **Vertebral Level** | Upper border of L5 | Lower border of L1 | Upper border of L3 |
| **Zonal Boundary** | Separates middle and lower abdominal regions | Separates upper and middle abdominal regions | Alternative to the transpyloric plane for upper/middle separation |

*Mnemonic:* To remember the vertebral levels of the major abdominal planes, use **"1, 3, 5 - Odd planes keep you alive"**:
*   Transpyloric = L**1**
*   Subcostal = L**3**
*   Transtubercular = L**5**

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
