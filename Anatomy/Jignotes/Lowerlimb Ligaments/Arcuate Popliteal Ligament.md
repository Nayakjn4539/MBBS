---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 823
---

# Arcuate Popliteal Ligament

### Overview and Location
The arcuate popliteal ligament is an important extracapsular ligament located at the posterolateral aspect of the [[knee joint]]. It acts as a thick, fibrous band that reinforces the posterior portion of the joint capsule and serves as a critical structural component of the posterolateral corner of the knee. 

### Anatomical Attachments
The ligament has a distinct, arching trajectory across the posterior knee:
*   **Inferior (Distal) Attachment:** It originates as a posterior expansion from the short lateral ligament, attaching securely to the posterior aspect of the head of the [[fibula]].
*   **Course:** From its fibular attachment, the ligament extends backwards and arches medially and superiorly.
*   **Superior (Proximal) Attachment:** It ultimately attaches to the posterior border of the intercondylar area of the [[tibia]].

### Structural Relations
*   **Popliteus Tendon:** The defining anatomical feature of the arcuate popliteal ligament is its relationship with the popliteus muscle. As the ligament arches upwards and medially from the fibula to the tibia, it creates a distinct fibrous archway directly over the tendon of the popliteus muscle as the tendon exits the joint capsule.
*   **Fibrous Capsule:** It blends seamlessly with the posterior aspect of the fibrous (articular) capsule of the knee joint, significantly enhancing its strength.

### Functions & Clinical Significance
1.  **Posterolateral Stability:** Together with the fibular collateral ligament and the popliteus tendon, it stabilizes the posterolateral corner of the knee against rotational and varus forces.
2.  **Capsular Reinforcement:** It reinforces the posterior capsule, helping to prevent potentially damaging hyperextension of the knee joint.
3.  **Tendon Protection:** The arch formed by the ligament protects and guides the popliteus tendon during its dynamic actions, specifically during the "unlocking" lateral rotation of the femur on the tibia.

### Summary of the Arcuate Popliteal Ligament

| Feature | Description |
| :--- | :--- |
| **Joint** | Knee joint (Posterolateral aspect) |
| **Origin / Inferior Attachment** | Head of the fibula (posterior expansion of short lateral ligament) |
| **Insertion / Superior Attachment** | Posterior border of the intercondylar area of the tibia |
| **Key Relation** | Arches directly over the tendon of the popliteus muscle |
| **Primary Function** | Reinforces the posterior joint capsule and stabilizes the posterolateral knee |

> [!warning] Diagram Alert
> posterior view of the knee joint illustrating the arcuate popliteal ligament arching over the popliteus tendon from the fibular head to the intercondylar area of the tibia

### Study Mnemonic
To easily recall its unique course and relationship, remember: **"The ARC of POP"**
*   **ARC**: **Arc**uate ligament forms a literal **arch**.
*   **POP**: It arches perfectly over the **Pop**liteus tendon.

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
