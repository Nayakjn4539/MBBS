---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 819
---

# Posterior Cruciate Ligament

### Posterior Cruciate Ligament (PCL)

The Posterior Cruciate Ligament (PCL) is a very thick and strong intracapsular fibrous band that acts as a direct bond of union between the tibia and femur, playing a crucial role in maintaining the anteroposterior stability of the [[knee joint]]. It is significantly thicker and stronger than the anterior cruciate ligament (ACL).

#### Anatomical Attachments and Course
*   **Tibial Attachment:** The PCL begins from the posterior part of the intercondylar area of the tibia. It attaches to a depression on the posterior adjacent tibia, giving it a broad, fan-like structure.
*   **Course:** From its distal tibial attachment, the ligament passes upwards, forwards, and medially through the intercondylar region.
*   **Femoral Attachment:** It attaches to the anterior part of the lateral surface of the medial condyle of femur, extending up onto the anterior part of the roof of the intercondylar fossa.
*   **Dimensions:** In an adult, the average length of the PCL is 38 mm and the average width is 13 mm. 

> [!warning] Diagram Alert
> sagittal cross-section of the knee joint demonstrating the attachments and crossing orientation of the anterior and posterior cruciate ligaments

#### Morphological Bundles
The PCL is not a single uniform band but is functionally and anatomically divided into two main bundles. These bundles are named according to their femoral attachments (against standard anatomical convention). The ligament is not isometric, meaning the distance between its attachments varies with the position of the knee. 

| Bundle Name | State During Knee Flexion | State During Knee Extension |
| :--- | :--- | :--- |
| **Anterolateral bundle** | Tightens | Slackens |
| **Posteromedial bundle** | Slackens | Tightens |

*Note: As one bundle tightens during movement, the other actively slackens.*

#### Biomechanics and Function
1.  **Primary Restraint:** The PCL is the primary stabilizer against posterior translation of the tibia on the femur. 
2.  **Tension Dynamics:** The ligament as a whole is maximally taut during flexion of the knee. 

#### Relations
*   **Synovial Membrane:** The PCL is almost completely surrounded by the synovial membrane, which reflects posteriorly from the ligament to the adjoining parts of the joint capsule. Consequently, the intercondylar part of the posterior fibrous capsule has no synovial covering.
*   **Accessory Ligaments:** The PCL is intimately related to the meniscofemoral ligaments, which connect the posterior horn of the lateral meniscus to the medial femoral condyle. 
    *   The *anterior meniscofemoral ligament (Ligament of Humphrey)* passes strictly anterior to the PCL.
    *   The *posterior meniscofemoral ligament (Ligament of Wrisberg)* passes posterior to the PCL, attaching proximal to the PCL margin.

> **Mnemonic for Cruciate Ligament Attachments:**
> Remember **LAMP** to recall where the cruciate ligaments attach on the femur:
> *   **L**ateral condyle of femur ➔ **A**nterior cruciate ligament (ACL)
> *   **M**edial condyle of femur ➔ **P**osterior cruciate ligament (PCL)

#### Clinical Anatomy and Applied Aspects
*   **Mechanism of Injury:** The PCL can be torn when a posteriorly directed force is applied to the proximal tibia while the knee is flexed. 
*   **Clinical Testing:** Injury to the PCL is assessed clinically using the posterior drawer sign. When the PCL is torn, the clinician can abnormally push the tibia posteriorly on the fixed femur of a patient. Alternatively, the head of the femur may abnormally move forward on the tibia.
*   **Prognosis:** The PCL ruptures far less commonly than the ACL. When a rupture does occur, the resulting instability is generally better tolerated by patients compared to ACL deficiency.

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
