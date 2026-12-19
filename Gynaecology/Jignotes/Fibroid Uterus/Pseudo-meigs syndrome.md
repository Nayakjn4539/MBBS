---
status: pending
tags: []
subject: Gynaecology
topic: Fibroid Uterus
up: 93
---

### Pseudo-Meigs' Syndrome

**Pseudo-Meigs' syndrome** is a rare clinical entity defined by the presence of a benign pelvic tumor (other than an ovarian fibroma or thecoma) accompanied by [[ascites]] and [[pleural effusion]]. In the context of uterine pathology, it is most notably associated with specific types of **uterine leiomyomas** (fibroids).

#### Definition and Etiology
While classic **Meigs' syndrome** strictly refers to the triad of a benign [[ovarian fibroma]] (or fibrous tumor like a thecoma), ascites, and pleural effusion, **Pseudo-Meigs' syndrome** presents with the same clinical triad but arises from different tumor types.

*   **Associated Tumors:**
    *   **Uterine Fibroids:** Specifically **pedunculated subserous fibroids**.
    *   **Ovarian Tumors:** Brenner tumor, Granulosa cell tumor, and potentially other benign ovarian neoplasms.

#### Pathophysiology
The exact mechanism for fluid accumulation mimics that of Meigs' syndrome:

1.  **Production of Ascites:**
    *   **Transudation:** Large tumors, particularly pedunculated fibroids, may undergo edema or degenerative changes (such as myxoid degeneration). Fluid transudes from the tumor surface into the peritoneal cavity.
    *   **Peritoneal Irritation:** A mobile, heavy pedunculated fibroid can mechanically irritate the peritoneum, stimulating fluid production.
    *   **Venous/Lymphatic Obstruction:** Pressure on pelvic vessels or twisting (torsion) of the pedicle can cause congestion and fluid leakage.

2.  **Formation of Pleural Effusion (Hydrothorax):**
    *   **Transdiaphragmatic Transport:** The ascitic fluid moves from the abdominal cavity into the pleural cavity through congenital pores or lymphatic channels in the diaphragm.
    *   **Location:** The effusion is typically **right-sided**, likely due to the anatomy of the liver and diaphragm promoting fluid movement to the right hemithorax.

#### Clinical Features
Patients typically present with symptoms related to the fluid accumulation or the pelvic mass:
*   **Abdominal distension:** Due to massive ascites.
*   **Respiratory distress:** [[Common Respiratory symptoms#Dyspnea|Dyspnea]] caused by significant pleural effusion.
*   **Palpable mass:** A firm, irregular pelvic or abdominal mass (the fibroid).
*   **Fatigue and weight loss:** May mimic malignancy (pseudo-malignancy).

> [!warning] Diagram Alert
> Illustration showing a pedunculated subserous fibroid on the uterus, accumulation of fluid in the abdomen (ascites), and fluid in the right pleural space (hydrothorax) with arrows indicating fluid movement through the diaphragm

#### Diagnosis
*   **Imaging (Ultrasound/[[Computed Tomographyscan|CT Scan]]):** Confirms the presence of a pelvic mass, ascites, and pleural fluid. It helps characterize the mass as uterine (fibroid) or adnexal.
*   **Paracentesis/Thoracentesis:** Analysis of the fluid usually reveals a **transudate** or exudate, but crucially, it is **negative for malignant cells**.
*   **Exclusion:** Malignancy (e.g., [[ovarian cancer]], uterine sarcoma) must be ruled out, as the clinical picture strongly resembles advanced cancer.

#### Differential Diagnosis: Meigs' vs. Pseudo-Meigs'

| Feature | **Meigs' Syndrome** | **Pseudo-Meigs' Syndrome** |
| :--- | :--- | :--- |
| **Tumor Origin** | Ovarian Fibroma or Thecoma | **Uterine Fibroid** (Leiomyoma), Brenner Tumor, Granulosa Cell Tumor |
| **Clinical Triad** | Tumor + Ascites + Pleural Effusion | Tumor + Ascites + Pleural Effusion |
| **Nature** | Benign | Benign |
| **Resolution** | Fluid resolves after tumor removal | Fluid resolves after tumor removal |

#### Management and Prognosis
*   **Treatment:** Surgical removal of the tumor is curative.
    *   For fibroids: **[[Myomectomy#Myomectomy|Myomectomy]]** or **[[Hysterectomy]]**.
    *   For ovarian causes: **Oophorectomy** or **Cystectomy**.
*   **Prognosis:** **Excellent**. The hallmark of this syndrome is the **spontaneous resolution** of both ascites and pleural effusion rapidly after the tumor is excised.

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
