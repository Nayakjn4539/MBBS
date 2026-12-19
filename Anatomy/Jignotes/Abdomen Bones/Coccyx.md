---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 547
---

# Coccyx

### Anatomical Features of the Coccyx

The coccyx, commonly referred to as the tailbone, is the terminal portion of the human vertebral column. 

*   **Composition:** It is typically formed by the fusion of four rudimentary coccygeal vertebrae.
*   **Shape and Orientation:** The bone is distinctly triangular in shape and is directed downwards and forwards into the pelvic cavity.
*   **Articulations:** Its broad base articulates superiorly with the apex of the sacrum, forming the sacrococcygeal joint, while its apex points inferiorly and is free. 
*   **Bony Landmarks:** The dorsal surface features the **coccygeal cornua** (horns), which project superiorly to articulate with the sacral cornua.

### Structural Relations and Attachments

The coccyx serves as a crucial anchor point for various ligaments and muscles that support the pelvic floor and perineal structures. 

1.  **Ligaments:**
    *   The [[sacrospinous ligament]] is a thick, triangular band that attaches medially to the lateral margins of the sacrococcygeal junction.
    *   The sacrotuberous ligament also shares attachments along the lateral margins of the sacrum and the coccyx.
2.  **Blood Vessels:** 
    *   The median sacral artery, which represents the direct continuation of the primitive dorsal aorta, descends on the anterior surface of the sacrum and ends directly in front of the coccyx.
3.  **Pelvic Boundaries:** 
    *   The coccyx forms the posterior boundary of the pelvic outlet (inferior aperture of the pelvis).

### Ossification

Unlike the rest of the vertebral column which has a complex ossification pattern, the developmental sequence of the coccyx is relatively straightforward:
*   The bone ossifies from **4 primary centers** (one for each of the four coccygeal segments).

### Surface Anatomy and Clinical Significance

The coccyx acts as a major skeletal landmark for both surface anatomy and clinical examinations in the abdominopelvic region. 

*   **Palpation:** The tip of the coccyx can be felt deeply near the center of the intergluteal (natal) cleft. It is easily palpable during a routine physical examination.
*   **Perineal Division:** An imaginary line drawn between the two ischial tuberosities connects with the pubic symphysis anteriorly and the coccyx posteriorly. The coccyx forms the posterior-most point of the diamond-shaped [[perineum]], dividing it into an anterior urogenital triangle and a posterior anal triangle.

> [!warning] Diagram Alert
> posterior and lateral views of the sacrum and coccyx demonstrating the sacrococcygeal articulation, the coccygeal cornua, and the attachment sites for the sacrospinous and sacrotuberous ligaments

### Mnemonic for the Coccyx
To remember the number of vertebrae that fuse to form the coccyx and its common anatomical name, remember: **"4 Fused Tails"**
*   **4** = Four coccygeal vertebrae
*   **Fused** = They fuse together
*   **Tails** = It forms the Tailbone

### Summary Table: Overview of the Coccyx

| Feature | Description |
| :--- | :--- |
| **Number of Vertebrae** | 4 (fused) |
| **Shape** | Triangular |
| **Direction** | Downwards and forwards |
| **Arterial Relation** | Median sacral artery (terminates anteriorly) |
| **Ossification** | 4 primary centers |
| **Palpation Point** | Deep center of the intergluteal cleft |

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
