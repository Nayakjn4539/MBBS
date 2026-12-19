---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Blood Supply
up: 485
---

# Anterior Intercostal Veins

The anterior intercostal veins are paired, small blood vessels responsible for draining deoxygenated blood from the anterior aspect of the [[thoracic wall]] and the intercostal spaces. They accompany the [[anterior intercostal arteries]] and channel blood toward the central systemic venous circulation. 

#### Anatomical Course and Relations
* **Arrangement in the Space:** Within each typical intercostal space, the neurovascular structures lie safely tucked in the costal groove along the inferior border of the upper rib. 
* **VAN Sequence:** From superior to inferior, the neurovascular bundle is arranged as Vein, Artery, and Nerve (VAN). The intercostal vein is the most superior structure, sitting highest in the subcostal groove.
* **Quantity and Distribution:** There are typically two anterior intercostal veins per space, running alongside the two anterior intercostal arteries. Because only the first ten ribs extend to the front of the body, there are only nine anterior intercostal spaces in total.
* **Anastomosis:** Laterally, near the costochondral junction, the anterior intercostal veins anastomose freely with the [[posterior intercostal veins]]. 

#### Venous Drainage Pattern
The termination of the anterior intercostal veins depends strictly on the level of the intercostal space they drain.

| Intercostal Space | Immediate Drainage | Ultimate Termination |
| :--- | :--- | :--- |
| **1st to 6th Spaces** | Internal thoracic vein (Internal mammary vein) | Ipsilateral brachiocephalic vein |
| **7th to 9th Spaces** | Musculophrenic vein | Internal thoracic vein |
| **10th and 11th Spaces** | *Absent* (Only posterior intercostal veins exist here) | N/A |

> [!warning] Diagram Alert
> flowchart showing the venous drainage hierarchy from the anterior intercostal spaces to the musculophrenic and internal thoracic veins, culminating in the brachiocephalic veins

#### Clinical Applied Anatomy
* **Pleural Tap / Thoracentesis:** When performing an aspiration of [[pleural fluid]] or inserting a chest tube, the needle or drain must be introduced safely to avoid the neurovascular bundle. The instrument is always passed over the *upper border* of the lower rib. If inserted along the inferior border of the upper rib, the needle can easily lacerate the intercostal vein or artery, leading to a massive hemothorax.
* **Parasternal Procedures:** The anterior intercostal veins from the upper six spaces drain into the internal thoracic vein, which travels vertically about 1 cm to 1.25 cm lateral to the sternal margin. Procedures like sternal puncture, pericardiocentesis, or the harvesting of the internal thoracic artery for a coronary artery bypass graft (CABG) must carefully navigate this region to avoid catastrophic venous bleeding.
* **Collateral Venous Circulation:** Due to their extensive anastomoses with the posterior intercostal veins, the anterior intercostal veins form vital collateral pathways. In the event of superior vena cava obstruction or inferior vena cava thrombosis, blood can be shunted through the intercostal network, reversing flow to bypass the blockage and return venous blood to the heart.

#### Mnemonic
To easily recall the vertical orientation of structures hidden under the costal groove in an intercostal space (from superior to inferior):
**VAN**
* **V**ein (Intercostal vein — highest, most protected)
* **A**rtery (Intercostal artery)
* **N**erve (Intercostal nerve — lowest, most exposed and vulnerable to injury)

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
