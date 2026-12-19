---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 429
---

# Second Rib

**Classification and Overview**
*   **Type:** The Second Rib is classified as an **Atypical Rib** (along with the 1st, 10th, 11th, and 12th ribs). 
*   **Category:** It belongs to the group of **True Ribs** (or [[vertebrosternal ribs]]), meaning its costal cartilage articulates directly with the [[Sternum]].

> [!warning] Diagram Alert
> Superior view of the second rib showing its head, neck, tubercle, angle, and shaft with muscular attachments

**Anatomical Features**
*Note: Specific detailed surface features of the second rib are not fully described in the provided sources and have been supplemented with standard anatomical knowledge.*
*   **Shaft:** The shaft is strongly curved but not twisted. It is roughly twice the length of the [[First Rib]] (not in sources).
*   **Angle and Tubercle:** The angle of the rib and the tubercle are situated close together.
*   **Outer Surface:** Presents a prominent rough area (tuberosity) near the middle of the shaft (not in sources).
*   **Inner Surface:** Smooth and contains a short costal groove along its lower part posteriorly to house the intercostal nerve and intercostal vessels.

**Articulations**
The Second Rib forms multiple joints both anteriorly and posteriorly to integrate into the thoracic cage. 

| Part of Rib | Articulates With | Joint Type |
| :--- | :--- | :--- |
| **Anterior End** | Second costal cartilage connecting to the Sternal Angle | Synovial joint |
| **Head (Posterior)** | Vertebral bodies of T1 and T2 | [[Costovertebral joint]] (Synovial) *(not in sources)* |
| **Tubercle (Posterior)** | Transverse process of T2 | [[Costotransverse joint]] (Synovial) |

*   **Anterior Articulation Details:** The anterior end connects to the second costal cartilage, which joins the Sternum precisely at the level of the **Sternal Angle** (or Angle of Louis). The articulation specifically occurs at the articular demifacets shared by the Manubrium and the Body of Sternum. 

**Muscle Attachments**
*The following specific muscle attachments on the second rib are drawn from general anatomical knowledge, as they are not explicitly detailed in the provided text:*
*   **[[Serratus Anterior]]**: A significant portion of its origin arises from the prominent tuberosity on the outer surface of the shaft.
*   **[[Scalenus Posterior]]**: Inserts into the rough area on the outer surface, situated behind the attachment of the Serratus Anterior.
*   **Intercostal Muscles**: The upper border gives attachment to the intercostal muscles of the first intercostal space, while the lower border provides attachment to the muscles of the second space.

**Clinical Anatomy & Surface Landmarks**
*   **Rib Counting:** Because the [[Clavicle]] obscures the first rib, the second costal cartilage at the Sternal Angle is the most reliable clinical landmark to begin counting ribs and localizing intercostal spaces.
*   **Clinical Procedures:** Accurate identification of the Second Rib is crucial for determining the correct intercostal spaces for auscultation, Paracentesis Thoracis (pleural tapping), and the placement of electrocardiograph leads.

**Mnemonic**
To remember the atypical ribs in the human body:
**"1, 2, 10, 11, 12 are Atypical!"** 
*Think:* **"1, 2, buckle my shoe, 10, 11, 12, atypical too!"**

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
