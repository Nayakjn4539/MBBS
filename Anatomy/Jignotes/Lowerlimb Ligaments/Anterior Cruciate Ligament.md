---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 818
---

# Anterior Cruciate Ligament

### Anatomical Overview
The **Anterior Cruciate Ligament (ACL)** is a very thick and strong fibrous band that acts as a direct bond of union between the [[tibia]] and the [[femur]]. It is a critical intra-articular structure that maintains the anteroposterior stability of the [[knee joint]]. Like its posterior counterpart, the ACL is named according to its specific attachment site on the tibia.

> [!warning] Diagram Alert
> Sagittal and anterior views of the knee joint showcasing the attachments, twisting course, and spatial relationship of the anterior cruciate ligament relative to the lateral femoral condyle and meniscus

### Attachments and Course
The ACL runs an oblique course within the intercondylar region of the knee, connecting the tibia to the femur. 

*   **Tibial (Distal) Attachment:** The ligament begins from the anterior part of the intercondylar area of the tibia. It attaches just anterior and slightly lateral to the medial intercondylar tubercle. At this insertion site, its fibers partly blend with the anterior horn of the [[lateral meniscus]].
*   **Course:** From its tibial origin, the ligament ascends posterolaterally, twisting on itself and fanning out as it travels superiorly.
*   **Femoral (Proximal) Attachment:** The fibers attach high on the posteromedial aspect of the lateral femoral condyle, specifically on a smooth impression on its posterior part.

### Structural Bundles
Macroscopically, the ACL is composed of distinct functional fiber bundles that are named based on their specific tibial attachment sites. 
*   **Anteromedial band:** Primarily responsible for resisting anterior translation of the tibia during flexion.
*   **Posterolateral band:** Works in conjunction with the anteromedial band to provide rotational stability.
*   **Intermediate band:** A transitional bundle sometimes identified between the two primary bands.

### Biomechanics and Functions
The ACL is an essential stabilizer during dynamic lower limb movements. 

*   **Extension restraint:** The ligament is maximally taut during the extension of the knee. 
*   **Preventing posterior femoral translation:** In the locked, fully extended knee, the anterodistal femoral articular surfaces press onto the anterior horns of the menisci, pushing the femur posteriorly; the tension in the ACL prevents the femur from sliding or rolling back any further. 
*   **Anteroposterior stability:** It firmly resists the anterior translation of the tibia relative to the femur.

### Clinical Anatomy
The ACL is highly susceptible to sports injuries and mechanical trauma. 

*   **Mechanism of Injury:** The ACL is more commonly damaged than the posterior cruciate ligament. Tears frequently occur during violent hyperextension of the knee or from severe anteriorly directed forces. 
*   **Associated Injuries:** A torn ACL is rarely an isolated event in severe trauma. An ACL rupture is often accompanied by tears to the menisci and the fibular (or tibial) collateral ligaments. 
*   **Diagnostic Testing (Anterior Drawer Sign):** When the anterior cruciate ligament is completely torn, the head of the femur can move abnormally backward on the tibia. Clinically, this is tested by pulling the tibia forward on a fixed femur; excessive anterior translation denotes a positive anterior "drawer" sign. The anteromedial band of the ACL is the primary structure responsible for preventing this drawer sign during knee flexion.

### Summary Tables

**Table 1: Anatomical Summary of the Anterior Cruciate Ligament**

| Feature | Description |
| :--- | :--- |
| **Distal Attachment** | Anterior intercondylar area of the tibia (blends with the lateral meniscus) |
| **Proximal Attachment** | Posterior part of the medial surface of the lateral femoral condyle |
| **Fiber Direction** | Ascends upwards, backwards, and laterally |
| **Fiber Bundles** | Anteromedial, posterolateral, and intermediate bands |
| **Primary Function** | Prevents anterior translation of the tibia; taut in knee extension |

**Table 2: Clinical Assessment**

| Clinical Feature | Description |
| :--- | :--- |
| **Common Injury Mechanism** | Violent hyperextension or traumatic anterior force |
| **Clinical Test** | Anterior Drawer Test |
| **Positive Sign** | Tibia can be pulled excessively forward on the fixed femur |

### Mnemonic
To easily remember the femoral attachments of the cruciate ligaments, use the mnemonic **AL-PM**:
*   **A**nterior cruciate ligament attaches to the **L**ateral femoral condyle.
*   **P**osterior cruciate ligament attaches to the **M**edial femoral condyle.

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
