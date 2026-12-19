---
status: pending
tags: []
subject: Gynaecology
topic: Diseases Of Uterine Ligaments
up: 190
---

# Paraovarian Cysts

### **Definition and Origin**
Paraovarian cysts are benign, fluid-filled sacs found in the **broad ligament** between the fallopian tube and the ovary. They constitute approximately 10–20% of all adnexal masses.

*   **Origin:** They typically arise from embryonic remnants within the mesosalpinx:
    *   **Wolffian duct** (Mesonephric) remnants: Most common.
    *   **Müllerian duct** (Paramesonephric) remnants.
    *   Mesothelial inclusions.

### **Anatomy and Pathology**
These cysts are located within the leaves of the broad ligament.
*   **Location:** Situated in the mesosalpinx, distinct from the ovary.
*   **Relation to Fallopian Tube:** As the cyst enlarges, the fallopian tube often becomes stretched over the dome of the cyst.
*   **Relation to Ovary:** The ovary is usually visualized separately from the cyst, which is a key diagnostic feature.
*   **Contents:** They are typically unilocular, thin-walled, and filled with clear, serous fluid.
*   **Size:** They vary greatly in size, ranging from small incidental findings to large masses up to 15 cm.

> [!warning] Diagram Alert
> Illustration of the broad ligament showing the position of a paraovarian cyst between the fallopian tube and ovary, demonstrating the stretching of the tube over the cyst.

### **Clinical Features**
Most paraovarian cysts are asymptomatic and are found incidentally during pelvic exams or ultrasound for other reasons. However, they can present with symptoms similar to ovarian cysts.

*   **Asymptomatic:** Small cysts are usually silent.
*   **Pelvic Pain:** Dull ache or heaviness if the cyst is large. Acute severe pain suggests complications like torsion.
*   **Abdominal Mass:** Large cysts may be palpable per abdomen or on bimanual examination. They can be clinically mistaken for an ovarian cyst.
*   **Menstrual Disturbances:** Usually absent, as the ovaries are functionally normal.
*   **Pressure Symptoms:** Very large cysts may cause bladder or bowel pressure symptoms.

### **Complications**
Although benign, complications can occur, necessitating surgical intervention.
*   **Adnexal Torsion:** The cyst can twist on its pedicle, often involving the fallopian tube and sometimes the ovary, causing acute ischemia and pain.
*   **Rupture:** Spontaneous or traumatic rupture can lead to pain.
*   **Hemorrhage:** Bleeding into the cyst can cause acute pain.
*   **Malignancy:** Malignant transformation in a paraovarian cyst is extremely **rare**.

### **Diagnosis**
Differentiation from ovarian masses is crucial for management.

| Modality | Findings |
| :--- | :--- |
| **Physical Exam** | Unilateral, cystic, mobile adnexal mass. Difficult to distinguish from ovarian cyst clinically. |
| **[[Ultrasonography]] (USG)** | **Primary diagnostic tool.** <br> • Shows a simple, anechoic cyst separate from the ipsilateral ovary. <br> • **Split Sign:** The ability to visualize the cyst and ovary separately when pressure is applied with the probe. <br> • No solid components or septations usually seen (unless complicated). |
| **[[Magnetic Resonance Imaging\|MRI]]** | Useful if ultrasound is indeterminate. Can clearly delineate the cyst's location within the broad ligament and its separation from the ovary. |

### **Management**
Treatment depends on the size of the cyst, presence of symptoms, and complications.

#### **Conservative Management**
*   **Indications:** Small (< 5 cm), asymptomatic, simple cysts.
*   **Approach:** Observation with serial ultrasound monitoring to ensure stability.

#### **Surgical Management**
*   **Indications:**
    *   Symptomatic cysts (pain, pressure).
    *   Large cysts (> 5 cm) due to risk of torsion.
    *   Complications (torsion, rupture).
    *   Uncertain diagnosis (suspicion of malignancy).
*   **Procedure:** **Cystectomy** (Enucleation).
    *   **Route:** **Laparoscopy** is the preferred method. Laparotomy may be needed for very large masses or adhesions.
    *   **Technique:** The peritoneum of the broad ligament is incised, and the cyst is enucleated (shelled out) without removing the tube or ovary. Care must be taken to protect the blood supply of the fallopian tube.
    *   **Torsion:** If torsion occurs, the adnexa is untwisted. If the tissue is viable, cystectomy is performed. If gangrenous, adnexectomy may be required.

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
