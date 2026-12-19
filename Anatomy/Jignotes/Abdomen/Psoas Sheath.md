---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 599
---

# Psoas Sheath

### Formation and Extent
The **psoas sheath** (or psoas fascia) is the fascial covering that encloses the **Psoas major muscle**. 
*   **Origin:** It arises from the **lumbar vertebrae** and the intervening intervertebral discs, mirroring the origin of the muscle it envelops. 
*   **Superior Relations:** Anterolaterally, it is intimately related to the medial arcuate ligament (medial lumbocostal arch).
*   **Downward Course:** The sheath forms a continuous tubular fascial envelope that extends downwards from the posterior abdominal wall, passing deep to the **[[inguinal ligament]]**, and terminating in the upper medial part of the thigh.

> [!warning] Diagram Alert
> Pathway of a psoas abscess tracking down the psoas sheath from the lumbar vertebrae into the femoral triangle

### Clinical Anatomy: Psoas Abscess
The anatomical continuity of the psoas sheath from the abdomen to the thigh holds significant clinical importance, particularly in the spread of infections.

*   **Pathogenesis:** Infections, most classically tuberculosis of the lumbar spine (affecting the vertebrae and intervertebral discs), can result in the formation of pus.
*   **Tracking of Pus:** The infection spreads anteriorly and anterolaterally from the affected discs into the psoas muscle sheath. 
*   **Presentation:** Bounded by the strong fascial walls of the sheath, the pus is forced to track downwards along the muscle's course. It eventually emerges below the inguinal ligament, presenting as a soft swelling in the **[[femoral triangle]]** of the upper medial thigh.
*   **Associated Symptoms:** Patients typically present with a history of chronic, dull low backache along with radiographic evidence of vertebral pathology. 

### Differential Diagnosis of Swelling in the Upper Medial Thigh
When a soft swelling appears in the upper medial part of the thigh (femoral triangle), a psoas abscess must be differentiated from other common conditions. 

*Mnemonic:* **HAVe Psoas** (**H**ernia, **A**denopathy, **V**aricose veins, **Psoas** abscess).

| Condition | Distinguishing Clinical Features |
| :--- | :--- |
| **Psoas Abscess** | Accompanied by a history of low backache; X-ray reveals lumbar vertebral pathology. |
| **Enlarged Lymph Nodes (Adenopathy)** | Can be excluded if the swelling resolves after a prescribed course of antibiotics. |
| **Hernia** | Characteristically protrudes upon coughing due to the sudden increase in intra-abdominal pressure. |
| **Varicose Veins** | Can be identified by observing associated venous varicosities in the rest of the lower limb. |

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
