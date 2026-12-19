---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 616
---

# Superior Epigastric Artery

**Origin and Formation**
*   The superior epigastric artery is one of the two terminal branches of the [[internal thoracic artery]] (the other being the musculophrenic artery). 
*   It arises at the level of the **sixth costal cartilage**.

**Course and Relations**
*   **Thoracoabdominal Transition:** It descends between the costal and sternal parts of the respiratory diaphragm, passing behind the seventh costal cartilage.
*   **Descent into the Abdomen:** It passes anterior to the distal fibres of the transversus thoracis and the proximal fibres of the transversus abdominis.
*   **Within the Abdominal Wall:** It enters the [[rectus sheath]] and runs vertically downwards, lying deep (posterior) to the [[rectus abdominis]] muscle. 
*   **Venous drainage:** It is accompanied by two or more venae comitantes (superior epigastric veins) that drain upwards into the internal thoracic vein.

**Arterial Supply and Distribution**
*   **Musculofascial supply:** Supplies the aponeuroses forming the rectus sheath, as well as the rectus abdominis muscle itself.
*   **Cutaneous supply:** It gives off musculocutaneous perforating vessels (peri-umbilical perforators) that pierce the anterior abdominal wall to supply the overlying subcutaneous tissue and skin of the central proximal abdomen (Surgical Zone 1).

**Anastomoses and Clinical Significance**
*   Within the substance of the rectus abdominis muscle, the superior epigastric artery anastomoses with the [[inferior epigastric artery]] (a branch of the external iliac artery). 
*   *Clinical Importance:* This anastomosis represents a crucial collateral circulatory pathway between the subclavian artery system (via the internal thoracic artery) and the external iliac artery system. In cases of aortic coarctation or inferior vena cava/iliac occlusion, this pathway can greatly enlarge to maintain blood flow to the lower limbs or venous return to the heart.

> [!warning] Diagram Alert
> Course and relations of the superior epigastric artery within the rectus sheath, showing its origin from the internal thoracic artery and anastomosis with the inferior epigastric artery

### Summary Profile of the Superior Epigastric Artery

| Feature | Description |
| :--- | :--- |
| **Parent Artery** | Internal thoracic artery |
| **Origin Level** | 6th costal cartilage |
| **Entry into Abdomen** | Between costal and sternal attachments of the diaphragm (behind 7th costal cartilage) |
| **Major Compartment** | Rectus sheath (posterior to the rectus abdominis muscle) |
| **Major Anastomosis** | Inferior epigastric artery (from the external iliac artery) |
| **Structures Supplied** | Rectus abdominis, rectus sheath aponeuroses, overlying anteromedial abdominal skin/fascia |

**Mnemonic**
To remember the terminal branches of the Internal Thoracic Artery:
**"I Am Super Man"**
**I**nternal thoracic artery gives the **Super**ior epigastric and **M**usculophrenic arteries.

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
