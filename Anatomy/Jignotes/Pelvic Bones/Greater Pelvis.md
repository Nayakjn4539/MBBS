---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 674
---

# Greater Pelvis

### Greater Pelvis (False Pelvis)

The **greater pelvis**, commonly referred to as the **false pelvis**, is the expanded, superior portion of the bony pelvis that lies above the pelvic brim. Although it is formed by pelvic bones, it functionally and anatomically forms the lower part of the abdominal cavity and protects the lower abdominal viscera.

#### Anatomical Boundaries
The greater pelvis is characterized by a wide, basin-like structure with the following boundaries:
*   **Posteriorly:** The base of the sacrum and the lower lumbar vertebrae.
*   **Laterally:** The wide, concave iliac fossae (the alae or wings of the ilia).
*   **Anteriorly:** It is largely deficient in bony structures, bounded only by the lower anterior abdominal wall. This is due to the natural pelvic inclination.
*   **Inferiorly:** It is separated from the lesser (true) pelvis by the pelvic inlet, which is demarcated by the linea terminalis.

> [!warning] Diagram Alert
> boundaries of the greater pelvis and the pelvic brim separating it from the lesser pelvis

#### The Line of Demarcation
The boundary dividing the greater pelvis from the lesser pelvis is an oblique plane passing through the sacral promontory posteriorly and the *linea terminalis* laterally and anteriorly. 

**Components of the Linea Terminalis:**
1.  **Iliac arcuate line:** The smooth rounded border on the internal surface of the ilium.
2.  **Pectineal line (Pecten pubis):** The ridge on the superior ramus of the pubis.
3.  **Pubic crest:** The thickened anterior border of the pubic body.

> **Mnemonic for Linea Terminalis Components:**
> Remember **"A Perfect Pelvis"** 
> **A**rcuate line
> **P**ectineal line
> **P**ubic crest

#### Structural and Functional Significance
*   **Weight Transmission:** The junctional zone of the greater pelvis is structurally massive. It forms powerful bony arches extending from the acetabular fossae to the vertebral column, functioning to efficiently transmit the weight of the upper body to the lower limbs.
*   **Visceral Support:** Unlike the lesser pelvis which holds the true pelvic organs (e.g., urinary bladder, rectum, reproductive organs), the greater pelvis primarily supports and contains lower abdominal viscera, such as the ileum and the sigmoid colon.
*   **Muscular Attachments:** The extensive surface area of the iliac fossae provides a broad attachment site for the iliacus muscle, a powerful flexor of the hip joint.

#### Comparison: Greater Pelvis vs. Lesser Pelvis

| Feature | Greater Pelvis (False Pelvis) | Lesser Pelvis (True Pelvis) |
| :--- | :--- | :--- |
| **Location** | Superior to the pelvic inlet. | Inferior to the pelvic inlet. |
| **Bony Enclosure** | Incomplete (deficient anteriorly). | Complete bony ring (sacrum, ischium, pubis). |
| **Cavity Type** | Forms part of the abdominal cavity. | Forms the true pelvic cavity. |
| **Contents** | Abdominal viscera (e.g., ileum, sigmoid colon). | Pelvic viscera (e.g., bladder, rectum, uterus/prostate). |
| **Obstetric Role** | Supports the enlarged pregnant uterus. | Forms the bony birth canal. |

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
