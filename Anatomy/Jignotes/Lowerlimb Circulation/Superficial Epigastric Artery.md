---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 828
---

# Superficial Epigastric Artery

### Origin
The superficial epigastric artery is one of the three superficial branches of the [[femoral artery]]. It arises anteriorly from the femoral artery, approximately 1 cm distal to the inguinal ligament within the femoral triangle.

### Course
The path of the superficial epigastric artery is directed upwards towards the abdomen,:
*   After its origin, it pierces and traverses the cribriform fascia.
*   It ascends anterior to the inguinal ligament.
*   It continues its upward course running within the subcutaneous tissue of the anterior abdominal wall, reaching almost as high as the umbilicus.

### Distribution
The superficial epigastric artery is responsible for vascularizing the following superficial structures,:
*   Skin and subcutaneous tissues of the anterior abdominal wall over the epigastric region.
*   [[superficial inguinal lymph nodes]] located in the groin.

### Anastomoses
To ensure adequate collateral circulation to the abdominal wall, this artery forms the following important anastomotic connections:
*   Anastomoses with the branches of the deeply situated [[inferior epigastric artery]].
*   Anastomoses with its contralateral fellow (the superficial epigastric artery of the opposite side of the body).

### Associated Structures
*   The artery is accompanied closely by the superficial epigastric vein throughout its course.

> [!warning] Diagram Alert
> Diagram mapping the origin of the superficial epigastric artery from the femoral artery, its course through the cribriform fascia, and its terminal distribution around the umbilicus in the anterior abdominal wall

### Mnemonic for the Superficial Branches of the Femoral Artery
To remember the three superficial branches of the femoral artery (which include the superficial epigastric), use the mnemonic **S**ome **E**xtra **C**ash:
*   **S**uperficial **E**pigastric
*   **S**uperficial **E**xternal pudendal
*   **S**uperficial **C**ircumflex iliac

### Summary of the Superficial Epigastric Artery

| Feature | Anatomical Description |
| :--- | :--- |
| **Parent Vessel** | Femoral artery |
| **Level of Origin** | Approximately 1 cm distal to the inguinal ligament |
| **Fascia Pierced** | Cribriform fascia |
| **Primary Supply** | Superficial inguinal lymph nodes, skin, and subcutaneous tissue of the abdominal wall |
| **Major Anastomoses** | Inferior epigastric artery and the contralateral superficial epigastric artery |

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
