---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Tumours
up: 286
---

# Endometriod Tumour

# Endometrioid Tumour of the Ovary

### Overview
**Endometrioid tumours** are a subtype of **epithelial ovarian neoplasms** that histologically resemble the **endometrium** of the uterus. They are the second most common malignant epithelial ovarian tumor after serous carcinoma.

*   **Origin:** Arise from the **coelomic epithelium** (surface epithelium) or from **endometriosis**.
*   **Incidence:** Account for approximately **10–15%** of all epithelial ovarian cancers.
*   **Age Group:** Typically occur in **perimenopausal** and **postmenopausal** women (mean age 50–60 years).

---

### Pathogenesis and Genetics
Unlike high-grade serous carcinomas (which often have p53 mutations), endometrioid tumors are generally **genetically stable** and follow a distinct molecular pathway.

#### Molecular Abnormalities
*   **PTEN mutation**: Common in endometrioid carcinomas.
*   **Beta-catenin mutation**: Frequent.
*   **Microsatellite Instability (MSI)**: Associated with defects in mismatch repair genes.
*   **KRAS and BRAF mutations**: Seen in low-grade tumors.

#### Hereditary Syndromes
*   **[[Lynch Syndrome|Lynch Syndrome]] (HNPCC)**: Women with Lynch syndrome have a significantly increased risk of developing both ovarian (specifically endometrioid and clear cell types) and endometrial cancers.

---

### Pathology

#### Gross Appearance
*   **Surface:** Usually smooth surface (unlike serous tumors which often have surface excrescences).
*   **Consistency:** Primarily **cystic** with **solid components**.
*   **Content:** May contain bloody or mucinous fluid.
*   **Laterality:** **Bilateral** in **15–20%** of cases.

#### Microscopic Appearance
*   **Resemblance:** The glandular pattern closely mimics **proliferative endometrium**.
*   **Architecture:** Complex glands, often back-to-back, with stratified columnar epithelium.
*   **Differentiation:**
    *   **Squamous Differentiation**: Very common.
        *   **Adenoacanthoma**: Malignant glands with *benign* squamous metaplasia.
        *   **Adenosquamous Carcinoma**: Malignant glands with *malignant* squamous components.

> [!warning] Diagram Alert
> Histology of Endometrioid Carcinoma showing complex glandular pattern resembling uterine endometrium with potential squamous differentiation

---

### Key Associations (Exam Importance: High)

**1. Association with [[Endometriosis]]**
*   Endometrioid carcinoma is the most common malignancy arising from **endometriosis**.
*   Approximately **15–20%** of cases are associated with endometriosis.
*   **Mnemonic:** **Endo**metrioid loves **Endo**metrosis.

**2. Synchronous Primary Tumors**
*   **Synchronous Endometrial Carcinoma**: About **15–20%** (some sources say up to 20%) of patients with ovarian endometrioid carcinoma have a concurrent separate primary carcinoma in the **uterus** (endometrium).
*   **Prognosis:** These synchronous tumors are usually **low grade** and **early stage**, carrying a **better prognosis** than metastatic disease (e.g., stage III ovarian cancer or stage IV endometrial cancer).
*   **Criteria for Synchronous Primaries (vs. Metastasis):**
    *   Both tumors are confined to their respective organs.
    *   No direct extension between them.
    *   No lymphovascular invasion.
    *   Different molecular profiles (sometimes used).

---

### Clinical Features
*   **Presentation:**
    *   Pelvic mass or pain.
    *   Abdominal bloating or distension.
    *   **Abnormal Uterine Bleeding**: May occur due to concurrent endometrial pathology (hyperplasia or carcinoma).
*   **Tumor Markers:**
    *   **CA-125**: Elevated in >80% of cases, similar to serous carcinoma.

---

### Management

#### 1. Surgical Management
*   **Primary Cytoreductive Surgery (Staging Laparotomy)** is the mainstay of treatment.
*   **Standard Procedure:**
    *   Total Abdominal Hysterectomy (TAH).
    *   Bilateral Salpingo-Oophorectomy (BSO).
    *   **Infracolic Omentectomy**.
    *   **Pelvic and Para-aortic Lymphadenectomy**.
    *   Peritoneal washings and biopsies.
*   **Fertility-Sparing Surgery:**
    *   Considered *only* for Stage IA grade 1 tumors in young women wishing to conceive.
    *   Requires: Unilateral Salpingo-Oophorectomy (USO) + Staging (with endometrial biopsy to rule out synchronous uterine cancer).

#### 2. Adjuvant Therapy
*   **Chemotherapy**: Platinum-based combination chemotherapy (e.g., **[[Carboplatin]]** + **[[Paclitaxel]]**) is indicated for:
    *   Advanced stages (IC and above).
    *   High-grade tumors.
*   **Radiation**: Rarely used now; historically whole abdominal radiation was used but chemotherapy is preferred.

---

### Prognosis
*   **General:** Prognosis is **generally better** than for serous cystadenocarcinoma because endometrioid tumors tend to present at an **earlier stage**.
*   **Stage I:** Excellent 5-year survival (approx. 90%).
*   **Synchronous Tumors:** Patients with synchronous primary endometrial and ovarian cancers generally have a good prognosis compared to those with metastatic disease.

---
### Summary Table: Endometrioid vs. Serous Ovarian Tumors

| Feature | Endometrioid Tumour | Serous Tumour |
| :--- | :--- | :--- |
| **Frequency** | 10–15% | 75% (Most Common) |
| **Origin** | Endometriosis / Surface Epithelium | Surface Epithelium (Tubal type) |
| **Bilaterality** | 15–20% | ~50–65% |
| **Microscopy** | Glands (resembling endometrium) | Papillary structures, **Psammoma bodies** |
| **Key Mutation** | **PTEN**, Beta-catenin, MSI | **p53** (High grade), KRAS/BRAF (Low grade) |
| **Associations** | **Endometriosis**, **Lynch Syndrome** | **BRCA** mutation |
| **Prognosis** | Good (often early stage) | Poor (often late stage) |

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
