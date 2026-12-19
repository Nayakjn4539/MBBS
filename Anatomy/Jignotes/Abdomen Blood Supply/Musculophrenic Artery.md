---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 617
---

# Musculophrenic Artery

**Origin and Formation**
* The musculophrenic artery is one of the two terminal branches of the [[internal thoracic artery]] (the other being the superior epigastric artery).
* It arises deep to the costal margin at the level of the **6th intercostal space**.

**Course and Relations**
* The artery is directed inferolaterally, running behind the cartilages of the false ribs along the costal margin. 
* It passes through the diaphragm to reach the abdominal region via a minor diaphragmatic opening known as the **Space of Larry**, which is a muscular gap located between the slips of origin of the 7th and 8th ribs. 

**Branches and Distribution**
The musculophrenic artery supplies essential structures in the lower thoracic and upper abdominal regions through several branches:
* **Anterior Intercostal Arteries:** It gives off two anterior intercostal branches for each of the **7th, 8th, and 9th intercostal spaces**. These branches anastomose with the posterior intercostal arteries to ensure a robust collateral blood supply to the lower thoracic wall.
* **Phrenic Branches:** It supplies the muscular fibers of the anterior and lateral portions of the [[diaphragm]].
* **Abdominal Branches:** It gives off small terminal branches that supply the superficial muscles of the anterolateral abdominal wall. 

**Table: Anatomical Summary of the Musculophrenic Artery**

| Feature | Description |
| :--- | :--- |
| **Origin** | Internal thoracic artery |
| **Level of Bifurcation** | 6th intercostal space |
| **Passageway** | Space of Larry (between diaphragmatic slips of the 7th and 8th ribs) |
| **Major Branches** | Anterior intercostal arteries (for the 7th, 8th, and 9th spaces) |
| **Structures Supplied** | Lower intercostal spaces, diaphragm, anterolateral abdominal muscles |

> [!warning] Diagram Alert
> flowchart showing the branching of the internal thoracic artery into the superior epigastric and musculophrenic arteries and their respective distribution areas

**Clinical Significance**
* **Herniation Risk:** The gaps between the sternal and costal slips of the diaphragm (where structures like the musculophrenic and superior epigastric vessels pass) represent weak points. These gaps can be the site of congenital diaphragmatic hernias (e.g., Hernia of Morgagni) where abdominal contents can protrude into the thoracic cavity. 
* **Collateral Circulation:** In cases of aortic coarctation or thoracic vascular blockages, the musculophrenic artery serves as an essential collateral pathway, bridging the subclavian arterial system (via the internal thoracic artery) with the lower intercostal and abdominal blood supply.

**Mnemonic**
To remember the two terminal branches of the Internal Thoracic Artery, use the simple abbreviation **"I M S"**: 
* **I**nternal thoracic artery divides into the 
* **M**usculophrenic artery and 
* **S**uperior epigastric artery.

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
