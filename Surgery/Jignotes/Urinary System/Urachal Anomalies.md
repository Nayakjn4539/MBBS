---
status: pending
tags: []
subject: Surgery
topic: Urinary System
up: 414
---

# Urachal Anomalies

### Overview
The Urachus is an embryological remnant of the Allantois that connects the bladder dome to the umbilicus. Failure of this structure to obliterate completely results in various anomalies. While often benign, they carry significant clinical implications, particularly regarding infection and malignant transformation.

### Classification of Anomalies
The spectrum of urachal anomalies depends on which portion of the track fails to close:

*   **Patent Urachus (Urachal Fistula):** A completely open communication between the bladder and the umbilicus. This presents as a urinary discharge from the umbilicus.
*   **Urachal Cyst:** Fluid-filled cavity along the urachal tract with no communication to the bladder or umbilicus.
*   **Urachal Sinus:** A blind-ending tract opening at the umbilicus.
*   **Urachal Diverticulum:** A blind-ending outpouching arising from the bladder dome.

> [!warning] Diagram Alert
> sagittal section of the abdomen showing the four types of urachal anomalies: patent urachus, urachal cyst, urachal sinus, and vesicourachal diverticulum

### Clinical Features
*   **Umbilical Discharge:** In cases of a Urachal Fistula or infected sinus, patients may present with fluid leaking from the umbilicus. If the fistula is patent, the discharge is urine.
*   **Mass:** A Urachal Cyst may present as a palpable mass in the infra-umbilical region, particularly if infected.
*   **Pain:** Suprapubic or umbilical pain, often associated with infection.
*   **Hematuria:** May occur if a calculus forms within the urachal remnant or if malignancy develops.

### Malignancy Risks
A Persistent Urachus is a known risk factor for the development of bladder cancer.

| Feature | Characteristics |
| :--- | :--- |
| **Type of Cancer** | **[[Adenocarcinoma]]** (Unlike the typical Transitional Cell Carcinoma of the bladder) |
| **Location** | **Dome of Bladder** (Vertex) |
| **Risk Factor** | Chronic irritation and infection within the persistent remnant |

### Diagnosis
*   **Clinical Exam:** Inspection of the umbilicus for discharge or granuloma. Palpation for a midline infra-umbilical mass.
*   **Imaging:**
    *   **Ultrasound/CT:** To delineate the cyst or track.
    *   **Fistulogram/Sinogram:** Injection of contrast into the umbilical opening to visualize connections to the bladder.
    *   **Cystoscopy:** To rule out communication with the bladder or intra-vesical pathology (e.g., tumor at the dome).

### Differential Diagnosis
Conditions mimicking urachal anomalies (specifically umbilical discharge/mass) include:
*   Umbilical Granuloma
*   Pilonidal Sinus of the umbilicus
*   Omphalomesenteric Duct remnants (Vitello-intestinal duct)

### Management
*   **Surgical Excision:** The treatment of choice for symptomatic urachal anomalies (cysts, sinuses, fistulas) is complete excision.
*   **Malignancy:** If Adenocarcinoma develops, it requires aggressive surgical management, typically involving partial or radical cystectomy with en-bloc resection of the urachus and umbilicus.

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
