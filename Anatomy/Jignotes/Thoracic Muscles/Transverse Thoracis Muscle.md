---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Muscles
up: 474
---

# Transverse Thoracis Muscle

### Transversus Thoracis Muscle

The transversus thoracis is an intrinsic muscle of the chest wall. It belongs to a muscle group sometimes collectively referred to as the transversus thoracis group, which is divisible into three parts: the subcostalis, the intercostalis intimi (innermost intercostals), and the [[sternocostalis]].

#### Anatomical Location and Relations
*   **Location:** The muscle is situated on the internal (posterior) aspect of the anterior [[thoracic wall]]. It can be exposed by removing the parietal pleura and endothoracic fascia from the back of the [[sternum]] and costal cartilages.
*   **Anterior Relations:** It lies posterior to the first six costal cartilages, the [[internal intercostal muscles]], and the terminations of the first six intercostal nerves. 
*   **Posterior Relations:** It separates the intercostal neurovascular bundle—including the [[internal thoracic artery]] and internal thoracic vein—from the costal part of the parietal pleura. Below the second or third cartilage, a strong layer of fascia separates the internal thoracic artery from the parietal pleura, and below this level, the transversus thoracis provides that separation.
*   **Inferior Relations:** The inferiormost portion of the muscle is in direct contact with the superior part of the transversus abdominis in the anatomical interval between the sternal and costal origins of the respiratory diaphragm.

#### Attachments
| Attachment | Description |
| :--- | :--- |
| **Origin** | Arises from the posterior surface of the body of the sternum, the posterior surface of the xiphoid process, and the posterior surfaces of the costal cartilages of the lower 3 or 4 true ribs (near the sternum). |
| **Insertion** | The fibers extend outward and upward to attach to the inner surfaces of the second to sixth ribs. |

#### Fiber Orientation
The muscle fibers fan out from their central origin, creating distinct directional orientations:
1.  *Superiormost fibers:* Run almost vertically.
2.  *Intermediate fibers:* Run obliquely.
3.  *Inferiormost fibers:* Run horizontally and are completely contiguous with the superiormost fibers of the transversus abdominis.

#### Anatomical Variations
The transversus thoracis is highly variable in its anatomical attachments. These variations are frequently noted between different individuals and can even be asymmetrical on opposite sides of the same individual's thoracic cavity. 

#### Clinical and Radiological Significance
*   **Radiological Mimicry:** On CT imaging, the normal appearance of the transversus thoracis muscle may falsely mimic pleural thickening.
*   **Mammography Confounders:** Uncommon anatomical variants related to this musculature, such as the sternalis muscle and rectus thoracis bifurcalis, hold significant clinical importance. They can mimic a focal density on medial breast craniocaudal mammograms. 
*   **Surgical Relevance:** Because of its location and potential variants, surgeons must be cautious of this muscle layer during reconstructive surgery of the [[breast]] and anterior chest wall.

> [!warning] Diagram Alert
> A posterior view looking at the internal aspect of the anterior thoracic wall, illustrating the origin of the transversus thoracis from the posterior sternum and xiphoid process, and its fan-like insertion onto the 2nd to 6th ribs.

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
