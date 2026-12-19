---
status: pending
tags: []
subject: Gynaecology
topic: Endoscopy In Gynaecology
up: 336
---

# Contact Hysteroscopy

**Contact Hysteroscopy** is a specialized diagnostic technique in gynecology that allows for the visualization of the endocervical canal and uterine cavity by placing the tip of the hysteroscope directly in contact with the tissue. It is distinct from traditional panoramic hysteroscopy as it does not rely heavily on distension media to create a viewing space, making it particularly useful in specific clinical scenarios.

This technique is often synonymous with **Microcolpohysteroscopy**, pioneered by Hamou, which combines the principles of microscopy and endoscopy.

---

### Principles and Mechanism

The core principle of contact hysteroscopy is the **Contact Phenomenon**. 
*   When the optical system (scope tip) is placed directly against the mucosa, it physically displaces blood, mucus, and debris.
*   This allows for clear visualization of the tissue surface even in the presence of active bleeding, which would typically obscure the view in conventional panoramic hysteroscopy.
*   Light is transmitted directly to the tissue, and the reflected image is magnified.

### Instrumentation

The defining instrument for this procedure is the **Hamou Microcolpohysteroscope**.

*   **Structure:** It is a rigid endoscope (4 mm diameter) with a 30-degree oblique angle of view.
*   **Optics:** It features a unique optical system that allows for variable magnification:
    *   **1x (Panoramic):** General overview (requires distension).
    *   **20x (Macroscopic):** For detailed observation of the [[cervical mucosa]] and vascular patterns.
    *   **60x (Microscopic):** For cellular evaluation (requires vital staining).
    *   **150x (Microscopic):** For detailed cellular and nuclear study (contact mode).

> [!warning] Diagram Alert
> Illustration of a Hamou Microcolpohysteroscope showing the eyepiece, light source connection, and the distal tip placed against the uterine wall

### Technique

1.  **Preparation:** No anesthesia or cervical dilation is usually required. The patient is placed in the lithotomy position.
2.  **Insertion:** The instrument is introduced into the [[vagina]] and then the external os under direct vision.
3.  **Observation:** 
    *   The scope is advanced slowly through the endocervical canal.
    *   The tip is kept in contact with the mucosal lining.
    *   Normally, no distension medium is strictly necessary for the "contact" phase, but minimal saline may be used to reduce friction and clear minimal debris.
4.  **Staining (Optional):** For high magnification (60x or 150x), vital stains like **Lugol's iodine** or **Methylene blue** may be applied to the cervix or endometrium to visualize nuclear details (colpomicroscopy).

### Indications

*   **Evaluation of Abnormal Uterine Bleeding (AUB):** Especially when bleeding is active, as the scope can "see through" the blood.
*   **Suspected Endocervical Pathology:** Evaluation of the transformation zone and endocervical lesions (e.g., atypical glandular cells).
*   **Localized Lesions:** Detailed assessment of questionable areas seen on panoramic hysteroscopy.
*   **Intrauterine Device (IUD) Localization:** Locating lost threads within the cervical canal.
*   **Incomplete Abortion:** Inspecting for retained products of conception without full distention.

### Advantages vs. Disadvantages

| Feature | Contact Hysteroscopy | Conventional (Panoramic) Hysteroscopy |
| :--- | :--- | :--- |
| **Visibility in Bleeding** | Excellent (displaces blood) | Poor (blood obscures view) |
| **Distension Media** | Not required / Minimal | Mandatory (Gas or Fluid) |
| **Magnification** | High (up to 150x) | Low (usually up to 4-8x) |
| **Cellular Detail** | Visible (in vivo cytology) | Not visible |
| **Anesthesia** | Rarely needed | Local/General often needed |
| **Global View** | Poor (tunnel vision) | Excellent (full cavity view) |
| **Skill Level** | High learning curve | Moderate learning curve |

### Clinical Findings

*   **Normal Endometrium:**
    *   **Proliferative Phase:** Transparent, smooth mucosa; gland openings are visualized as white points.
    *   **Secretory Phase:** Thicker, irregular surface; gland openings are more prominent with elevated margins.
    *   **Atrophic:** Thin, pale, flattened mucosa; petechial hemorrhages may be seen if the scope presses too hard.

*   **Pathology:**
    *   **[[Endometrial Hyperplasia]]:** Thickened, polypoid mucosa with increased vascularity and dilated gland openings (looks like "Swiss cheese" on magnification).
    *   **Endometrial Carcinoma:** Irregular, anarchic vascular patterns; vegetative growth; atypical cells visible at high magnification.
    *   **Endocervicitis:** Red, inflamed mucosa with prominent vascular patterns.

### Mnemonics

**Advantages of Contact Hysteroscopy: "TOUCH"**

*   **T** - **T**issue detail (high magnification)
*   **O** - **O**ffice procedure (no anesthesia)
*   **U** - **U**seful in bleeding (displaces blood)
*   **C** - **C**ontact method (no distention media)
*   **H** - **H**amou scope (instrument used)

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
