---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Tumours
up: 290
---
# Granulosa cell tumours

# Granulosa Cell Tumors

**Granulosa Cell Tumors** are malignant neoplasms arising from the sex cord-stromal cells of the ovary. They are the most common type of malignant sex cord-stromal tumors and are clinically significant due to their hormonal activity (estrogen production).

### Classification
These tumors are classified into two histologic types based on age of onset and clinical behavior:
1.  **Adult Granulosa Cell Tumors:** Account for 95% of cases. Typically seen in postmenopausal women.
2.  **Juvenile Granulosa Cell Tumors:** Account for 5% of cases. Seen in prepubertal girls and young women (usually < 20 years).

### Pathophysiology and Hormonal Activity
These are "functioning tumors" that secrete hormones:
*   **Estrogen:** The tumor produces significant amounts of [[estrogen]]. This hormonal activity drives the majority of the clinical symptoms.
*   **Inhibin:** Specifically Inhibin B, which serves as a highly sensitive and specific **tumor marker**.

### Clinical Features
The clinical presentation depends largely on the age of the patient and the estrogenic effects.

**1. Prepubertal Girls (Juvenile Type)**
*   **Isosexual [[precocious puberty]]:** Due to excess estrogen.
    *   Breast development (Thelarche).
    *   Vaginal bleeding.
    *   Development of secondary sexual characteristics.
*   Somatic growth acceleration.

**2. Reproductive Age**
*   Menstrual irregularities: Menorrhagia, oligomenorrhea, or secondary [[amenorrhea]].
*   Infertility: Due to anovulation caused by high estrogen and inhibin levels disrupting the HPO axis.
*   Adnexal mass: Palpable mass causing pain or abdominal distension.

**3. Postmenopausal Women (Adult Type - Most Common)**
*   **Postmenopausal bleeding (PMB):** The most specific complaint.
*   Breast tenderness/fullness.
*   **Endometrial Pathology:** Due to chronic unopposed estrogen stimulation:
    *   [[Endometrial hyperplasia]].
    *   **Endometrial carcinoma:** Approximately 5–20% of cases are associated with well-differentiated endometrial adenocarcinoma (Type I).

### Pathology

#### Gross Appearance
*   **Size:** Variable, can be large.
*   **Consistency:** Usually solid tumors, but often contain cystic areas caused by degeneration or hemorrhage.
*   **Color:** Yellow or yellow-orange on the cut section (due to lipid/steroid content in the cells).
*   **Capsule:** Usually intact (Stage I at diagnosis is common).

#### Microscopic Features
*   **Call-Exner Bodies:** Small, gland-like cystic spaces filled with eosinophilic material (fluid) surrounded by granulosa cells giving a follicular appearance. **Pathognomonic** feature.
*   **Coffee Bean Nuclei:** The granulosa cells have longitudinal nuclear grooves (resembling a coffee bean).
*   **Cell Arrangement:** Cells may be arranged in trabecular, insular, or diffuse patterns.

> [!warning] Diagram Alert
> Microscopic view showing Call-Exner bodies (rosette-like arrangement) and cells with longitudinal nuclear grooves (Coffee bean nuclei)

### Investigations and Diagnosis
1.  **Tumor Markers:**
    *   **[[Inhibin]] (A and B):** The most useful marker for diagnosis and monitoring recurrence.
    *   **Estradiol:** Elevated.
    *   **CA-125:** Generally not useful (more specific to epithelial tumors), though can be elevated.
2.  **Imaging:**
    *   **Ultrasound (USG):** Shows a solid or solid-cystic adnexal mass. May show thickened endometrium.
3.  **Endometrial Sampling:**
    *   [[Endometrial biopsy]] or D&C is mandatory in adult women to rule out concomitant endometrial hyperplasia or cancer.

### Staging
Staging is surgical, following the **FIGO classification** for ovarian cancer (similar to epithelial tumors).
*   **Stage I:** Growth limited to ovaries.
*   **Stage IA:** Limited to one ovary; capsule intact.
*   **Stage IB:** Limited to both ovaries; capsule intact.
*   **Stage IC:** Tumor limited to one or both ovaries with ruptured capsule, surface tumor, or malignant cells in ascites/washings.

### Management

**Surgery** is the mainstay of treatment.

| Patient Status | Surgical Approach | Procedure Details |
| :--- | :--- | :--- |
| **Young Women / Fertility Desired** | Fertility-sparing Surgery | **Unilateral Salpingo-oophorectomy (USO)** + Staging. <br> *Prerequisite:* Disease must be confined to one ovary (Stage IA). |
| **Family Complete / Postmenopausal** | Comprehensive Staging | **Total Abdominal [[Hysterectomy]] (TAH)** + **Bilateral Salpingo-oophorectomy (BSO)** + Omentectomy + Peritoneal washings + Lymph node sampling. |

*Note: Granulosa cell tumors have a propensity to metastasize to the opposite ovary first, then to the peritoneum.*

**Adjuvant Therapy**
*   **Stage IA (Grade 1):** Observation only (prognosis is excellent).
*   **Stage IC and higher / High Grade:** Adjuvant **[[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]]** is recommended.
    *   **Regimen:** Platinum-based chemotherapy. **BEP** (Bleomycin, Etoposide, Cisplatin) or Carboplatin/Paclitaxel.
*   **Radiation:** Limited role, may be used for palliation or pelvic recurrence.

### Prognosis and Recurrence
*   **Prognosis:** Generally favorable compared to epithelial ovarian cancer. Because they present early (due to bleeding), 90% are diagnosed at Stage I.
*   **Recurrence:** A unique characteristic is **Late Recurrence**. Recurrences can occur 10–20 years after the initial diagnosis.
*   **Follow-up:** Long-term surveillance is required using clinical exam and serum Inhibin levels.

---
### Mnemonics

**Features of Granulosa Cell Tumor: "GRANULOSA"**
*   **G** - **G**rooved nuclei (Coffee bean)
*   **R** - **R**ecurrence is late
*   **A** - **A**dult type (common)
*   **N** - **N**eoplasm of sex cord
*   **U** - **U**nilateral (usually)
*   **L** - **L**ow grade malignancy
*   **O** - **O**range/Yellow cut section
*   **S** - **S**ecretes Estrogen & Inhibin
*   **A** - **A**ssociated with Endometrial Ca

**Pathognomonic Finding:**
*   **"Call Exner"** sounds like **"Call Extra"** -> Extra hormones (Estrogen).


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
