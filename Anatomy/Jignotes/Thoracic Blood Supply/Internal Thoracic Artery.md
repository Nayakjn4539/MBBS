---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Blood Supply
up: 479
---

# Internal Thoracic Artery

### Origin and Extent
The internal thoracic artery (previously known as the internal mammary artery) is a major blood vessel that supplies the anterior chest wall and the breasts. 

*   **Origin:** It arises from the inferior aspect of the first part of the subclavian artery, approximately 2 cm above the sternal end of the [[clavicle]].
*   **Termination:** It terminates in the 6th intercostal space by bifurcating into its two terminal branches: the [[superior epigastric artery]] and the [[musculophrenic artery]].

> [!warning] Diagram Alert
> Anatomy and course of the internal thoracic artery showing its origin from the subclavian artery, descent parallel to the sternum, and its terminal branches

### Course and Relations
*   **Cervical part:** From its origin, it descends anteromedially, passing posterior to the sternal end of the clavicle, the [[internal jugular vein]], and the brachiocephalic vein. As it enters the thoracic cavity, the [[phrenic nerve]] crosses it obliquely from lateral to medial. 
*   **Thoracic part:** It runs almost vertically downwards, about 1 to 2 cm lateral to the margin of the [[sternum]]. 
*   **Anterior Relations:** It passes posterior to the upper six costal cartilages, the [[internal intercostal muscles]], and the terminations of the upper six intercostal nerves.
*   **Posterior Relations:** In its upper course, it rests directly on the costal parietal pleura and the endothoracic fascia. Lower down (below the 2nd or 3rd costal cartilage), it is separated from the pleura by the transversus thoracis muscle.
*   **Venous Drainage:** The artery is accompanied by venae comitantes which unite at the level of the 3rd costal cartilage to form a single internal thoracic vein that drains into the ipsilateral brachiocephalic vein.

---

### Branches and Distribution

The internal thoracic artery gives off several important branches to supply the thoracic and abdominal walls, as well as mediastinal structures.

| Branch Name | Area of Distribution |
| :--- | :--- |
| **Pericardiacophrenic artery** | Runs with the phrenic nerve to supply the fibrous and parietal layers of the [[serous pericardium]] and the respiratory diaphragm. |
| **Mediastinal arteries** | Small branches that supply the thymus gland and fat in the [[anterior mediastinum]]. |
| **[[Anterior intercostal arteries]]** | Two arteries for each of the upper six intercostal spaces. They supply the muscles of the spaces and the parietal pleura. |
| **Perforating arteries** | Pierce the anterior thoracic wall to supply the skin and muscles. In females, the branches of the 2nd, 3rd, and 4th spaces are significantly enlarged to supply the mammary gland. |
| **Superior epigastric artery** *(Terminal)* | Enters the [[rectus sheath]] to supply the rectus abdominis muscle and overlying tissues. It anastomoses with the [[inferior epigastric artery]] (a branch of the [[external iliac artery]]). |
| **Musculophrenic artery** *(Terminal)* | Supplies the respiratory diaphragm and provides the anterior intercostal arteries for the 7th, 8th, and 9th intercostal spaces. |

---

### Applied and Clinical Anatomy

*   **Coronary Artery Bypass Grafting (CABG):** The internal thoracic artery (often referred to clinically as the LIMA/RIMA - Left/Right Internal Mammary Artery) is the gold-standard vessel of choice for myocardial revascularization. It demonstrates excellent long-term patency compared to venous grafts.
*   **Breast Reconstruction:** It is a commonly selected recipient vessel for free flap transfers (such as the DIEP or TRAM flap) in chest wall reconstruction and breast reconstruction. Surgeons routinely access it by removing a small portion of the 3rd costal cartilage or by using a rib-sparing approach between the ribs.
*   **[[Thoracocentesis]] and Biopsy Risks:** During a CT-guided lung biopsy or mediastinal biopsy, the needle must be placed at least 2 cm lateral to the sternal margin. Accidental puncture of the internal thoracic artery by a Tru-Cut needle can lead to massive haemothorax and fatal exsanguination. 
*   **Pericardiocentesis:** When draining pericardial fluid via the parasternal approach (usually in the 4th or 5th intercostal space left of the sternum), care must be taken to stay close to the sternal border but far enough to avoid this artery, which lies roughly 1 cm lateral to the sternal edge.

---

### Mnemonic for Origin
To remember the branches of the 1st part of the Subclavian Artery, think of **VITamin C**:
*   **V** = [[Vertebral artery]]
*   **I** = **Internal thoracic artery**
*   **T** = [[Thyrocervical trunk]]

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
