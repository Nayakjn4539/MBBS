---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 431
---

# Eleventh Rib

#### Classification
*   **Atypical Rib**: The eleventh rib is classified as an atypical rib because it lacks several standard features found in typical ribs (such as a distinct neck and tubercle).
*   **Floating Rib** (also known as a **Vertebral Rib**): Its anterior end does not articulate with the [[sternum]] or the costal cartilage of the rib above it. Instead, the anterior end floats freely within the lateral abdominal musculature.

#### Identifying Features
The eleventh rib can be easily distinguished from typical ribs and specifically from the twelfth rib by observing its bony landmarks:
*   **Head of rib**: Possesses a **single, complete circular facet** that articulates exclusively with the body of the T11 vertebra.
*   **Neck**: Absent.
*   **Tubercle**: Absent. Consequently, there is no articulation with the transverse process of the T11 vertebra (it lacks a [[costotransverse joint]]).
*   **Angle**: Present but slight.
*   **Costal Groove**: Present but very shallow and poorly defined.
*   **Anterior End**: Pointed and capped with a small, free tip of costal cartilage.

| Feature | Typical Rib | Eleventh Rib | [[Twelfth Rib]] |
| :--- | :--- | :--- | :--- |
| **Head Facets** | Two demifacets | Single complete facet | Single complete facet |
| **Neck** | Present | Absent | Absent |
| **Tubercle** | Present | Absent | Absent |
| **Angle** | Distinct | Slight | Absent |
| **Costal Groove** | Distinct | Shallow/Slight | Absent |
| **Anterior End** | Attaches to sternum/cartilage | Free and pointed | Free and pointed |

> [!warning] Diagram Alert
> posterior and medial view of the eleventh rib showing its single articular facet and lack of neck and tubercle

#### Articulations
*   **[[Costovertebral joint]]**: The single circular facet on the head forms a synovial joint strictly with the corresponding body of the T11 vertebra.
*   *Note:* Because there is no tubercle, it does *not* form a costotransverse joint. Furthermore, because it is a floating rib, it does *not* form a sternocostal joint.

#### Anatomical Relations and Clinical Importance
*   **[[Spleen]] Relation**: The left eleventh rib lies in intimate relation to the Spleen. The long axis of the spleen corresponds to the axis of the left 10th and 11th ribs, while its width spans the 9th, 10th, and 11th ribs. 
*   **[[Kidney]] Relation**: The posterior portions of the 11th and 12th ribs lie directly posterior to the upper poles of the [[Kidneys]].
*   **Parietal Pleura**: The inferior margin of the pleural cavity (the costodiaphragmatic reflection) crosses the 10th rib in the midaxillary line and the 12th rib near the vertebral column. Thus, the 11th rib is closely related to the pleural space and lungs.
*   **Clinical Pearl**: Severe blunt trauma or fractures to the lower left ribs (specifically the 9th, 10th, and 11th ribs) carry a very high risk of puncturing the highly vascular Spleen, leading to profuse internal hemorrhage.

#### Mnemonic
To easily remember the defining features of the floating ribs (11th and 12th):
**"Floating ribs are NO NONSENSE"**
*   **NO** Neck
*   **NO** Nodule (Tubercle)
*   **NO** Naming (Attachment) to the Sternum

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
