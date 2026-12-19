---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 463
---

# Accessory Hemiazygos Vein

The accessory hemiazygos vein, also known as the superior hemiazygos vein, is a vital vascular structure in the posterior thorax. It acts as the mirror image of the upper part of the [[azygos vein]] on the left side of the body. 

#### Origin and Course
*   **Origin:** It typically begins at the medial end of the 4th or 5th intercostal space.
*   **Descent:** The vein descends along the left side of the vertebral column.
*   **Crossing:** At the level of the 8th thoracic vertebra (T8), it makes a sharp turn to the right.
*   **Posterior Relations:** As it crosses the midline to the right, it passes directly posterior to the [[aorta]] and the [[thoracic duct]].
*   **Termination:** It terminates by joining the azygos vein.

> [!warning] Diagram Alert
> Course and tributaries of the azygos, hemiazygos, and accessory hemiazygos venous system in the posterior thorax

#### Tributaries
The primary function of the accessory hemiazygos vein is to drain the middle segment of the left thoracic wall. 
*   **Primary Tributaries:** Receives the 5th, 6th, 7th, and 8th left posterior intercostal veins.
*   **Variable Tributaries:** It may sometimes receive the left bronchial veins.

#### Topographical Drainage Table: Left Posterior Intercostal Veins
To understand where the accessory hemiazygos vein fits into the drainage of the left chest wall, it helps to view the full left-sided intercostal drainage pattern:

| Intercostal Spaces | Draining Vein | Final Termination |
| :--- | :--- | :--- |
| 1st | Left supreme intercostal vein | Left brachiocephalic vein |
| 2nd, 3rd, 4th | Left superior intercostal vein | Left brachiocephalic vein |
| 5th, 6th, 7th, 8th | **Accessory hemiazygos vein** | Azygos vein |
| 9th, 10th, 11th | [[Hemiazygos vein]] | Azygos vein |

*Mnemonic for Left Posterior Intercostal Drainage:*
**"1 Supreme, 3 Superior, 4 Accessory, 3 Hemi"**
*   **1**st goes to Supreme.
*   Next **3** (2-4) go to Superior.
*   Next **4** (5-8) go to Accessory hemiazygos.
*   Last **3** (9-11) go to Hemiazygos.

#### Anatomical Variations
The azygos venous system is highly variable across different individuals.
*   **Alternative Terminations:** Instead of crossing to join the azygos vein, the accessory hemiazygos vein may terminate directly into the left brachiocephalic vein.
*   **Confluent Drainage:** It may join superiorly with the left superior intercostal vein before draining into the left brachiocephalic vein.
*   **Absent Hemiazygos:** If the inferior hemiazygos vein is absent or underdeveloped, the lower intercostal veins may drain upwards into the accessory hemiazygos vein or directly cross to the azygos vein.

#### Clinical Significance
*   **Collateral Circulation:** The accessory hemiazygos vein, as part of the broader azygos venous system, serves as a critical anastomotic pathway. It is capable of returning venous blood from the lower part of the body back to the [[heart]] in the event that the [[inferior vena cava]] is obstructed or blocked. 
*   **Radiological Identification:** Due to its variability and position, identifying the accessory hemiazygos vein and its crossing point at T8 is essential during thoracic imaging and interpretation of CT scans to differentiate normal vascular variations from mediastinal lymphadenopathy or tumors.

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
