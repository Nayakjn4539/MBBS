---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 197
---
# Medullary Carcinoma of the Breast

### **Overview**

Medullary carcinoma of the breast is a rare subtype of invasive breast cancer. It is distinct because, despite having aggressive histological features (high grade), it carries a relatively favorable prognosis compared to the more common infiltrating ductal carcinoma (scirrhous carcinoma).

### **Aetiology and Genetics**

- **Genetic Association:** There is a strong association with mutations in the **BRCA1** gene.
- **Incidence:** It is a rare subtype, accounting for a small percentage of all breast cancers.
- **Age:** Often affects younger women, consistent with the BRCA1 carrier demographic.

### **Pathology**

- **Grade:** Typically presents as a **high-grade** tumor (poorly differentiated).
- **Receptor Status:** Often **Triple Negative** (Estrogen Receptor negative, Progesterone Receptor negative, HER2 negative).
- **Macroscopic Appearance:**
  - Usually well-circumscribed.
  - Can be soft or fleshy in consistency.
- **Microscopic Features:**
  - Syncytial growth pattern (sheets of cells).
  - High mitotic rate.
  - Prominent **lymphoplasmacytic infiltrate** (lymphocytes and plasma cells surround the tumor), which is thought to represent a strong host immune response contributing to the better prognosis.

### **Clinical Features**

- **Lump:** May present as a palpable lump. Due to being well-circumscribed, it can sometimes be clinically mistaken for a benign lesion like a [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]] (though it occurs in an older age group than typical fibroadenomas).
- **Temperature:** A raise in temperature over the breast (warmth) can be observed. While commonly seen in mastitis, this sign can also occur in highly vascular tumors such as medullary carcinoma and sarcoma.
- **Consistency:** Unlike the stony hard feel of scirrhous carcinoma, medullary carcinoma may feel softer or fleshy.

### **Diagnosis**

- **Triple Assessment:**
  1.  **Clinical Examination:** Palpation of the lump and lymph nodes.
  2.  **Imaging:** Mammography and Ultrasound. On ultrasound, it may appear hypoechoic and well-defined, potentially mimicking benign cysts or fibroadenomas.
  3.  **Pathology:** Core needle biopsy is essential for definitive diagnosis and to distinguish it from high-grade infiltrating ductal carcinoma.

### **Prognosis**

- **Paradoxically Good:** Despite being high-grade and poorly differentiated, medullary carcinoma carries a **better prognosis** than scirrhous carcinoma (infiltrating ductal carcinoma NOS).
- **Survival:** Patients generally have better survival rates compared to those with other high-grade breast cancers.

### **Differential Diagnosis**

- Fibroadenoma (due to circumscribed nature).
- Breast abscess or Mastitis (due to potential warmth/vascularity).
- High-grade Infiltrating Ductal Carcinoma (NOS).
- [[Phyllodes tumor]].

### **Summary Table: Medullary vs. Scirrhous Carcinoma**

| Feature             | Medullary Carcinoma                | Scirrhous Carcinoma (IDC)      |
| :------------------ | :--------------------------------- | :----------------------------- |
| **Differentiation** | Poorly differentiated (High Grade) | Variable (often moderate/poor) |
| **Borders**         | Well-circumscribed                 | Infiltrative/Irregular         |
| **Consistency**     | Soft/Fleshy                        | Stony Hard                     |
| **Immune Response** | Prominent lymphocytic infiltration | Minimal                        |
| **Genetics**        | Strong **BRCA1** association       | Varied                         |
| **Prognosis**       | **Better**                         | Worse                          |

### **Management**

- **Surgery:** Breast conservation surgery (BCS) or Mastectomy depending on tumor size and patient preference, with axillary staging (Sentinel Lymph Node Biopsy).
- **Adjuvant Therapy:**
  - **Chemotherapy:** Since these are often triple-negative, chemotherapy is a mainstay of systemic treatment.
  - **Radiotherapy:** Indicated after BCS.
  - **Hormonal Therapy:** Usually not indicated as most are ER/PR negative.

---

**Mnemonic for Medullary Carcinoma Features:**
**"MEDULLARY"**

- **M**istaken for benign (circumscribed)
- **E**xcellent prognosis (relatively)
- **D**istinct boundaries
- **U**nderlying **BRCA1**
- **L**ymphocytic infiltration
- **L**arge, soft, fleshy
- **A**ggressive histology (high grade)
- **R**are
- **Y**oung patients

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
