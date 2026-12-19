---
status: pending
tags: []
subject: Gynaecology
topic: Gestational Trophoblastic Diseases
up: 311
---

# Placental Site trophoblastic tumours

# Placental Site Trophoblastic Tumors (PSTT)

### Introduction and Definition
Placental site trophoblastic tumor (PSTT) is a rare form of [[gestational trophoblastic neoplasia]] (GTN) that arises from the **intermediate trophoblasts** at the placental implantation site. Unlike hydatidiform moles, PSTT belongs to the category of nonmolar trophoblastic neoplasms, which also includes [[choriocarcinoma]] and epithelioid trophoblastic tumors.

### Pathogenesis and Histopathology
PSTT originates from the **intermediate trophoblast cells** (specifically the implantation site intermediate trophoblasts). This is distinct from choriocarcinoma, which arises from villous trophoblast, and [[hydatidiform mole]], which involves abnormal chorionic villi.

**Key Pathological Features:**
*   **Absence of Villi:** Like choriocarcinoma, PSTT lacks chorionic villi.
*   **Invasion:** The tumor cells infiltrate the myometrium and dissect between individual smooth muscle fibers and lymphatic channels.
*   **Vascularity:** Unlike choriocarcinoma, which causes extensive hemorrhage and necrosis, PSTT is less vascular and exhibits less necrosis.

**Immunohistochemistry (IHC):**
This is crucial for differential diagnosis.
*   **Human Placental Lactogen (hPL):** The tumor cells stain diffusely positive for hPL.
*   **[[Human Chorionic Gonadotropin]] (hCG):** The cells show weak or focal focal staining for beta-hCG.
*   **Melanoma Cell Adhesion Molecule (Mel-CAM):** Used to distinguish intermediate trophoblasts.

> [!warning] Diagram Alert
> Histopathology of PSTT showing intermediate trophoblast cells infiltrating between smooth muscle bundles of the myometrium, staining positive for hPL

### Clinical Features
PSTT is the rarest form of GTN. It can develop following any type of antecedent pregnancy, including:
*   Term pregnancy (most common)
*   [[Abortion]] (spontaneous or induced)
*   Hydatidiform mole

**Signs and Symptoms:**
1.  **Vaginal bleeding:** The most common presenting symptom.
2.  **[[Amenorrhea]]:** Some patients may present with absence of menses.
3.  **Uterine Enlargement:** The uterus may be irregularly enlarged due to myometrial infiltration.
4.  **Low hCG Levels:** Unlike choriocarcinoma, serum **beta-hCG levels are relatively low** in proportion to the tumor burden.

### Diagnosis
Diagnosis is often retrospective following a [[hysterectomy]] or curettage for presumed retained products of conception, as specific hCG criteria used for other GTNs may not be met due to low hormone secretion.

**Diagnostic Workup:**
*   **Serum Markers:** Elevated hPL and low/mildly elevated beta-hCG.
*   **Transvaginal Ultrasonography (TVS):** May show an echogenic mass within the myometrium or endometrium, but findings are nonspecific.
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI):** Useful to assess the depth of myometrial invasion and local extension.

### Differentiating PSTT from Choriocarcinoma

| Feature | Placental Site Trophoblastic Tumor (PSTT) | Choriocarcinoma |
| :--- | :--- | :--- |
| **Cell Origin** | Intermediate Trophoblasts | Cytotrophoblasts & Syncytiotrophoblasts |
| **Beta-hCG Level** | Low to Moderate | Very High |
| **hPL Expression** | High (Diffuse) | Low (Focal) |
| **Vascularity** | Less vascular | Highly vascular (Hemorrhagic) |
| **Primary Spread** | Lymphatic spread is more common | Hematogenous (Early to lungs) |
| **Chemosensitivity** | **Chemo-resistant** | Highly Chemo-sensitive |
| **Primary Treatment** | **Surgery (Hysterectomy)** | Chemotherapy |

### Staging and Prognostic Factors
PSTT is staged using the **FIGO staging system** for gestational trophoblastic neoplasia. However, the WHO prognostic scoring system used for other GTNs is **not valid** for PSTT because of its distinct biological behavior and resistance to chemotherapy.

**Poor Prognostic Factors:**
1.  **Interval from Antecedent Pregnancy:** An interval of **>2 to 4 years** from the last known pregnancy is the most significant adverse prognostic factor.
2.  **Mitotic Index:** High mitotic count (>5 mitoses/10 HPF) indicates aggressive behavior.
3.  **Deep Myometrial Invasion:** Extension to the serosa.

### Management
Management of PSTT differs significantly from other forms of GTN due to its relative resistance to chemotherapy.

#### 1. Surgical Management
*   **Hysterectomy:** This is the **treatment of choice** for localized (Stage I) disease.
*   **Lymphadenectomy:** Because PSTT has a higher propensity for lymphatic spread compared to other GTNs, pelvic and para-aortic lymph node sampling may be considered, especially if nodes are enlarged or in high-risk cases.
*   **Fertility Preservation:** In highly selected young patients with focal disease, fertility-sparing surgery (local resection) may be attempted, but this is controversial and carries a risk of recurrence.

#### 2. Chemotherapy
*   **Indication:** Reserved for metastatic disease (Stage III/IV) or recurrent disease.
*   **Regimen:** Because of resistance to single-agent therapy (like methotrexate), **multi-agent chemotherapy** is required. The **EMA-CO regimen** (Etoposide, Methotrexate, Actinomycin D, Cyclophosphamide, Oncovin/Vincristine) or EMA-EP (Etoposide, Methotrexate, Actinomycin D, Etoposide, Cisplatin) is typically used.

### Follow-up
*   Long-term surveillance is essential as late recurrences can occur.
*   Monitor serum **beta-hCG** levels (though levels are low, they still serve as a marker).
*   Recurrences are treated with aggressive chemotherapy or surgical resection of metastases.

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
