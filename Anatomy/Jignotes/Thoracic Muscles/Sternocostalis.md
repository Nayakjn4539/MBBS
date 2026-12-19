---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Muscles
up: 475
---

# Sternocostalis

The sternocostalis is an intrinsic muscle of the anterior chest wall. It is classically described as one of the three distinct muscular components that make up the transversus thoracis muscle group. 

#### Classification within the Thoracic Wall
The transversus thoracis muscle is divided into three specific parts based on their anatomical locations and fiber orientations:

| Component of Transversus Thoracis Muscle | Anatomical Location |
| :--- | :--- |
| **Sternocostalis** | Anterior part of the inner [[thoracic wall]]. |
| **Intercostalis intimi** | The deepest muscular layer of the intercostal spaces, also known as the innermost intercostal muscle. |
| **Subcostalis** | Posterior part of the inner thoracic wall. |

#### Anatomical Attachments
*   **Medial Attachments (Origin):** The muscle fibers arise from the posterior surface of the lower body of the sternum and the posterior surface of the xiphoid process.
*   **Lateral Attachments (Insertion):** The fibers pass superiorly and laterally to insert into the posterior surface of the costal cartilages of the lower 3 or 4 true ribs adjacent to the [[sternum]].

#### Crucial Anatomical Relations
The sternocostalis plays a vital role as a soft-tissue partition in the anterior thorax. 
*   **Anterior Relations:** It lies directly posterior to the [[internal thoracic artery]] and its accompanying veins, as well as the terminations of the first six intercostal nerves. 
*   **Posterior Relations:** It separates these overlying neurovascular structures from the deeper costal parietal pleura and the intervening endothoracic fascia. 

> [!warning] Diagram Alert
> transverse section of the anterior thoracic wall demonstrating the sternocostalis muscle acting as a physical barrier between the internal thoracic vessels anteriorly and the parietal pleura posteriorly

#### Clinical and Radiological Anatomy
*   **Imaging Pitfall:** When viewing cross-sectional CT imaging of the chest, the normal muscular slips of the transversus thoracis (including the sternocostalis) can mimic pathological pleural thickening. It is critical for clinicians and radiologists to differentiate this normal anatomical musculature from conditions like pleuritis or mesothelioma.
*   **Surgical Landmark:** Because it physically separates the internal thoracic artery from the pleural cavity, surgeons must carefully navigate this muscle layer when harvesting the internal thoracic artery for a coronary artery bypass graft (CABG) to avoid puncturing the costal parietal pleura.

#### Mnemonic
To remember the three components that make up the deeper transversus thoracis muscle complex, think of the acronym **SIS**:
*   **S** – Sternocostalis
*   **I** – Intercostalis intimi
*   **S** – Subcostalis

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
