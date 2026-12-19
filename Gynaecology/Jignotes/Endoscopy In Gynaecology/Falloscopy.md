---
status: pending
tags: []
subject: Gynaecology
topic: Endoscopy In Gynaecology
up: 338
---
# Falloscopy

**Definition**
Falloscopy is a microendoscopic technique used for the direct visual exploration of the lumen of the fallopian tube. Unlike laparoscopy, which visualizes the external surface of the tube, or [[hysterosalpingography]] (HSG), which provides a radiographic outline, falloscopy allows for the assessment of the intraluminal environment, including the mucosa and potential obstructions.

**Principles and Utility**
*   **Goal:** To evaluate the entire length of the fallopian tube, from the uterotubal ostium to the fimbria.
*   **Significance:** It bridges the diagnostic gap between HSG and laparoscopy. While HSG may show tubal block and laparoscopy shows peritubal adhesions, falloscopy identifies intrinsic luminal pathology (e.g., flattened mucosal folds, intratubal adhesions) which determines the prognosis for natural conception or tubal surgery.

**Indications**
1.  **Evaluation of Tubal Factor Infertility:** To assess the health of the endosalpinx (tubal lining).
2.  **Proximal Tubal Occlusion:** To differentiate between true pathological occlusion (fibrosis) and debris/mucus plugs or spasm.
3.  **Unexplained Infertility:** To rule out subtle intratubal pathology not seen on HSG.
4.  **Pre-operative Assessment:** To determine if tubal microsurgery or tuboplasty will be successful or if the patient should proceed directly to In Vitro Fertilization (IVF).

**Instrumentation and Technique**
The procedure is technically demanding and is typically performed via a transcervical approach, often in conjunction with [[hysteroscopy]] or laparoscopy.

> [!warning] Diagram Alert
> Schematic representation of the Linear Eversion Catheter system or coaxial system entering the tubal ostium through a hysteroscope

*   **Approach:** Transcervical (most common).
*   **Equipment:**
    *   **Flexible Microendoscope:** Extremely thin fiberoptic scopes (outer diameter ranging from 0.5 mm to 1.2 mm).
    *   **Hysteroscope:** Used as a delivery system to visualize the tubal ostium.
    *   **Guidewire/Catheter System:** Often utilizes a "linear eversion catheter" (LEC) or a coaxial cannulation set to navigate the tortuous tubal lumen without causing trauma.
    *   **Light Source and Camera:** High-resolution video chain.
    *   **Irrigation:** Continuous fluid irrigation (e.g., Ringer's lactate) is required to distend the tube and wash away debris/mucus.

**Steps:**
1.  Patient is placed in the lithotomy position under anesthesia.
2.  A operative hysteroscope is introduced into the uterine cavity.
3.  The tubal ostium is identified.
4.  The falloscope/catheter system is threaded through the working channel of the hysteroscope and guided into the ostium.
5.  The scope is advanced carefully through the **interstitial**, **isthmic**, and **ampullary** segments up to the **fimbria**.

**Falloscopic Findings**

| Finding | Description | Clinical Significance |
| :--- | :--- | :--- |
| **Normal** | Pink mucosa with longitudinal folds (plicae) floating in fluid. | Good prognosis for fertility. |
| **Mild Disease** | Flat areas of mucosa, vascular patterns intact. | Reduced fertility potential. |
| **Severe Disease** | Intratubal adhesions, fibrosis, complete loss of mucosal folds, pallor. | Poor prognosis; IVF recommended over tubal surgery. |
| **Obstruction** | Debris, mucus plugs, or polyps (proximal); agglutination (distal). | May be treatable by cannulation (if debris) or surgery. |
| **Salpingitis** | Erythema, edema, purulent exudate. | Active infection/[[Pelvic Inflammatory Disease]]. |

**Advantages vs. Limitations**

| Advantages | Limitations |
| :--- | :--- |
| Direct visualization of the tubal mucosa (endosalpinx). | Technically difficult and requires a steep learning curve. |
| Can differentiate spasm from true occlusion. | Equipment is fragile and expensive. |
| Allows for grading of tubal disease to guide treatment (Surgery vs. IVF). | Risk of tubal perforation. |
| Can be therapeutic (flushing debris/cannulation). | Limited availability in routine practice. |

**Comparison of Tubal Evaluation Methods**

*   **Hysterosalpingography (HSG):** Indirect assessment; shows patency and contour but not mucosal health; uses ionizing radiation.
*   **Laparoscopy:** Gold standard for *external* tubal assessment (adhesions, endometriosis) but cannot see inside the lumen.
*   **Falloscopy:** Only method to visualize the *internal* lumen and mucosal quality.

**Complications**
*   **Tubal Perforation:** Mechanical injury to the tube wall.
*   **Infection:** Risk of introducing ascending infection.
*   **Failure to Cannulate:** Due to severe stenosis or anatomical tortuosity.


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
