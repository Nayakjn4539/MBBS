---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 597
---

# Rectouterine Pouch

**Definition and Anatomical Significance**
The rectouterine pouch, commonly referred to as the Pouch of Douglas, is a deep extension of the peritoneal cavity situated in the female lesser pelvis. Its primary anatomical and clinical significance lies in the fact that it is the most dependent (lowest) portion of the abdominopelvic cavity when a female is in the upright or supine position. 

> [!warning] Diagram Alert
> midsagittal section of the female pelvis showing the peritoneal reflections and the location of the rectouterine pouch between the uterus and rectum

**Anatomical Boundaries**
The pouch is created by the draping of the pelvic peritoneum over the pelvic viscera. Its specific boundaries are:
*   **Anteriorly:** The posterior surface of the uterus and the upper part of the vagina (specifically the posterior vaginal fornix).
*   **Posteriorly:** The anterior surface of the rectum.
*   **Inferiorly (Floor):** The rectovaginal fold of the peritoneum. 

**Topographical Measurements**
*   The floor of the rectouterine pouch is relatively superficial when accessed from below, lying approximately **5.5 cm** from the anal orifice (skin of the perineum).

**Comparison of Dependent Pelvic Pouches**
| Feature | Female Pelvis | Male Pelvis |
| :--- | :--- | :--- |
| **Dependent Pouch** | Rectouterine Pouch (Pouch of Douglas) | Rectovesical Pouch |
| **Location** | Between rectum and uterus/vagina | Between rectum and urinary bladder |
| **Distance from Anus** | ~ 5.5 cm | ~ 7.5 cm |

**Clinical Anatomy and Applications**
*   **Gravitation of Fluids:** Due to its dependent anatomical position, any free fluid in the peritoneal cavity—such as inflammatory exudate from peritonitis, pus from a ruptured appendix, blood from a ruptured ectopic pregnancy, or malignant ascites—will naturally gravitate to and pool within this pouch. 
*   **Digital Palpation:** Pathological collections (like a pelvic abscess or tumor) within the pouch can be easily palpated by a physician during a per vaginal (PV) or per rectal (PR) digital examination.
*   **Surgical Drainage (Colpotomy):** When an abscess forms in the rectouterine pouch, it can be safely and effectively drained from below. This procedure, known as a posterior colpotomy, involves making a surgical incision through the posterior vaginal fornix directly into the pouch, avoiding the need for an abdominal incision.
*   **Involvement in Prolapse:** In cases of severe pelvic floor weakness, such as full-thickness rectal prolapse or uterine procidentia, the peritoneal lining of the rectouterine pouch may descend abnormally into the vaginal or rectal lumen (often presenting as an enterocele if small bowel loops also fall into the expanded pouch).

**Mnemonic**
To remember the anterior-to-posterior arrangement of the female pelvic viscera and the pouches that separate them, use the acronym **B-U-R**:
*   **B**ladder *(Vesico-uterine pouch)*
*   **U**terus *(Recto-uterine pouch)*
*   **R**ectum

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
