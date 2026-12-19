---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 759
---

# Pubic Symphysis

**Classification and Joint Type**
The pubic symphysis is a midline articulation located between the left and right pubic bones. It is classified anatomically as a secondary cartilaginous joint. 

**Anatomical Position and Planes**
The proper orientation of the bony pelvis relies heavily on the position of the pubic symphysis:
*   **Median Plane:** The symphyseal surface lies anteriorly directly in the median plane of the body.
*   **Coronal Plane:** In the standard anatomical position (with the person standing upright), the anterior superior iliac spines (ASIS) and the pubic symphysis lie in the exact same coronal plane. 
*   **Horizontal Plane:** The upper border of the pubic symphysis and the ischial spine are situated in the same horizontal plane.
*   **Median Vertical Plane:** This surface marking plane passes directly through the suprasternal notch and the pubic symphysis.

*Mnemonic:* To remember the correct anatomical position of the pelvis in the coronal plane, use **ASC**: **A**SIS and **S**ymphysis are **C**oronal.

> [!warning] Diagram Alert
> sagittal view of the male and female pelvis highlighting the pubic symphysis in the median plane and its alignment with the ASIS in the coronal plane

**Role in Pelvic and Perineal Boundaries**
The pubic symphysis serves as a crucial landmark defining the boundaries of both the pelvic cavity and the [[perineum]]:
*   **Bony Pelvis (Lesser Pelvis):** The anterior wall of the lesser (true) pelvis is formed by the pubic symphysis and the bodies of the pubic bones. 
*   **Pelvic Inlet:** The plane of the pelvic inlet extends from the sacral promontory to the upper margin of the pubic symphysis.
*   **Pelvic Outlet & Perineum:** The deep anterior boundary of the perineum (which corresponds to the pelvic outlet) is formed by the upper part of the pubic arch and the arcuate (inferior) pubic ligament lying just below the pubic symphysis. 

**Associated Perineal and Pelvic Ligaments**
Several important ligaments of the pelvis and perineum attach directly to or blend with the pubic symphysis:

| Ligament | Anatomical Description and Attachments |
| :--- | :--- |
| **Arcuate Pubic Ligament** | Also known as the inferior pubic ligament, this structure rounds off the lower margin of the pubic symphysis and forms the apex of the pubic arch. |
| **Suspensory Ligament of the Penis/Clitoris** | A deep ligamentous band that extends from the anterior aspect of the pubic symphysis and blends inferiorly with the deep fascia on each side of the penis or clitoris. |
| **Anterior Pubic Ligament** | Attaches to the rough medial strip of the anterior surface of the pubic body. |

**Biomechanics and Stability**
The skeletal pelvis functions to transmit the weight of the trunk to the lower limbs. The pubic bones and their superior rami form an **anterior arch** that connects the lateral pillars of the pelvis. The pubic symphysis acts as a central "tie beam" within this anterior arch to prevent the separation of the iliac bones and serves as a compression strut against medial femoral thrust. 

**Sex Differences**
The structure of the pubic symphysis and the arch below it varies significantly to accommodate childbearing in females. 

| Feature | Male Pelvis | Female Pelvis |
| :--- | :--- | :--- |
| **Subpubic Angle** | Narrower, measuring approximately 50°–60°. | Much wider, measuring approximately 80°–85°. |
| **Anterior Pubic Ligament Attachment** | Attaches to the anterior surface of the pubic body. | The attachment area on the anterior surface of the pubic body is notably wider. |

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
