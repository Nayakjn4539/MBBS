---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Malignancies
up: 304
---


# Primary Fallopian Tube Carcinoma

Primary Fallopian Tube Carcinoma (PFTC) is a rare gynecologic malignancy, historically accounting for 0.1% to 0.5% of all gynecologic cancers. However, recent evidence suggests that many high-grade serous ovarian carcinomas actually originate in the fimbriated end of the fallopian tube. Due to clinical and histological similarities, PFTC, [[ovarian cancer]], and primary peritoneal carcinoma are often managed identically.

### Etiology and Risk Factors

The risk factors are similar to those of epithelial ovarian cancer.
*   **Genetic Susceptibility:** There is a strong association with BRCA1 and BRCA2 mutations.
    *   Risk-reducing salpingo-oophorectomy is recommended for BRCA mutation carriers.
*   **Nulliparity:** Increases risk.
*   **Chronic Inflammation:** Factors like [[Pelvic Inflammatory Disease]] (PID) or tubal infertility may play a role.
*   **Age:** Predominantly affects postmenopausal women (median age 55–60 years).

### Pathogenesis: The STIC Theory

Current research suggests that the distal fallopian tube is the site of origin for a significant proportion of high-grade serous pelvic carcinomas.
*   **Precursor Lesion:** Serous Tubal Intraepithelial Carcinoma (STIC).
*   **Mechanism:** Malignant cells from the tubal fimbriae exfoliate and implant on the ovarian surface or peritoneum, masquerading as primary ovarian cancer. This explains why PFTC and ovarian serous carcinoma share identical molecular profiles (e.g., p53 mutations).

### Pathology

*   **Gross Appearance:** The tube appears fusiform or sausage-shaped with a smooth external surface. The lumen contains papillary tumor growth, often with hydrosalpinx or pyosalpinx.
*   **Location:** Most commonly arises in the **ampulla**.
*   **Histology:**
    *   **Papillary Serous Adenocarcinoma:** Most common type (>90%).
    *   Others: Endometrioid, clear cell, transitional, and undifferentiated.
*   **Diagnostic Criteria (Hu et al.):** To classify a tumor as primary fallopian tube carcinoma:
    1.  The main tumor is in the tube.
    2.  The mucosa is involved (papillary pattern).
    3.  Transition from benign to malignant epithelium is observable.
    4.  The ovaries and uterus are either normal or contain less tumor than the tube.

### Clinical Features

Unlike ovarian cancer, which is often asymptomatic until late stages, PFTC is more likely to present with symptoms due to tubal distention.

**Classic Triad (Latzko’s Triad)**
This pathognomonic triad is seen in only 15–20% of cases:
1.  **Watery Vaginal Discharge:** Known as Hydrops Tubae Profluens. It is intermittent, profuse, and often amber-colored.
2.  **Pelvic Pain:** Colicky pain due to tubal distention and peristalsis attempting to expel fluid/tumor.
3.  **Adnexal Mass:** Palpable pelvic mass.

**Other Symptoms:**
*   Abnormal vaginal bleeding (postmenopausal bleeding).
*   Abdominal distention/ascites (late stage).
*   Urinary urgency or frequency.

**Mnemonic for Latzko's Triad: "Wet Painful Mass"**
*   **Wet:** Watery discharge (Hydrops tubae profluens)
*   **Painful:** Colicky pelvic pain
*   **Mass:** Adnexal mass

### Diagnosis

Diagnosis is rarely made preoperatively (often misdiagnosed as ovarian tumor, hydrosalpinx, or pedunculated fibroid).

*   **Pap Smear:** May show malignant cells or psammoma bodies in the absence of cervical/endometrial disease (positive in ~10–20% cases).
*   **Tumor Markers:** CA-125 is elevated in >80% of patients (similar to ovarian cancer).
*   **Transvaginal Ultrasound (TVS):**
    *   Sausage-shaped, solid, or cystic adnexal mass.
    *   "Cogwheel" appearance.
    *   High vascularity on color Doppler (low resistance flow).
*   **Endometrial Biopsy:** To rule out endometrial carcinoma.
*   **CT/MRI:** Used for staging and assessing the extent of disease (lymphadenopathy, ascites, omental cake).

> [!warning] Diagram Alert
> Illustration showing a sausage-shaped dilated fallopian tube filled with papillary tumor growth, distinct from the ovary

### Staging

Fallopian tube carcinoma is surgically staged according to the **FIGO Staging System** (identical to Ovarian and Peritoneal Cancer).

| Stage | Description |
| :--- | :--- |
| **Stage I** | Tumor confined to the fallopian tubes. |
| **Stage II** | Tumor involves one or both tubes with pelvic extension (uterus, ovaries, or other pelvic tissues). |
| **Stage III** | Tumor involves one or both tubes with microscopic or macroscopic peritoneal metastasis outside the pelvis or retroperitoneal lymph node metastasis. |
| **Stage IV** | Distant metastasis (e.g., liver parenchyma, pleural effusion with positive cytology). |

**Spread Patterns:**
1.  **Transcoelomic:** Most common (peritoneal seeding).
2.  **Lymphatic:** Rich lymphatic drainage of the tube leads to early metastasis to **para-aortic lymph nodes** (often skips pelvic nodes).
3.  **Direct Extension:** To ovary, uterus, sigmoid colon.

### Management

The principles of management are identical to those for epithelial ovarian cancer.

#### 1. Surgical Management
*   **Staging Laparotomy:** The standard of care.
    *   Peritoneal washings for cytology.
    *   Total Abdominal Hysterectomy (TAH) + Bilateral Salpingo-Oophorectomy (BSO).
    *   Infracolic omentectomy.
    *   Pelvic and **para-aortic lymphadenectomy** (crucial due to high rate of nodal spread).
    *   Multiple peritoneal biopsies (diaphragm, gutters).
*   **Cytoreductive Surgery (Debulking):** For advanced disease, the goal is optimal cytoreduction (no visible residual tumor).

#### 2. Chemotherapy
*   Indicated for all stages except Stage IA/IB low grade (though some protocols treat all stages).
*   **Platinum-based combination chemotherapy:** [[Carboplatin]] and [[Paclitaxel]] (Taxol) is the gold standard regimen (usually 6 cycles).
*   Intraperitoneal chemotherapy may be considered for optimally debulked Stage III disease.

### Prognosis

*   Historically considered worse than ovarian cancer, but stage-for-stage, the prognosis is similar.
*   Because symptoms (pain/discharge) may appear earlier than in ovarian cancer, patients might present at an earlier stage.
*   **Overall 5-year survival:** ~35–50% (ranges from 95% in Stage I to <20% in Stage IV).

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
