---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 186
---

# [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]] of the Breast

### Introduction and Definition

Fibroadenoma is a benign tumor of the breast arising from the epithelium and stroma of the terminal duct lobular unit TDLU. It is considered an **aberration of normal development and involution** (ANDI) rather than a true neoplasm. It is the most common benign tumor of the breast and the most common cause of a breast lump in young women.

### Epidemiology

- **Age:** Most common in the age group of **15–25 years**. It can occur up to age 30.
- **Incidence:** It is the most common benign tumor.

### Aetiology and Pathogenesis

- **Hormonal Dependence:** It is an [[estrogen]]-dependent tumor.
  - They tend to enlarge during pregnancy and lactation.
  - They involute (shrink) during menopause.
- **Origin:** Arises from the stromal tissue present between the TDLUs. The tumor consists of hyperplasia of a single lobule.

### Clinical Features

- **Presentation:** Usually presents as a painless lump in the breast.
- **Number:** Can be single or multiple (10-15%).
- **Consistency:** Firm, rubbery, and lobulated.
- **Mobility:** It is encapsulated and moves freely within the breast tissue. Due to this extreme mobility, it is clinically termed the **"Breast Mouse"**.
- **Surface:** Smooth surface.
- **Tenderness:** Usually non-tender, unlike inflammatory swellings.
- **Relations:** Free from overlying skin and underlying muscle.

> [!warning] Diagram Alert
> Clinical palpation of a breast lump showing mobility

### Variants and Classification

| Type                       | Description             | Key Features                                                                                                                  |
| :------------------------- | :---------------------- | :---------------------------------------------------------------------------------------------------------------------------- |
| **Simple Fibroadenoma**    | Standard benign lesion  | Smooth, firm, mobile.                                                                                                         |
| **Giant Fibroadenoma** | Large size              | Size **> 5 cm**.                                                                                                             |
| **Complex Fibroadenoma**   | Histological variations | Contains cysts >3mm, sclerosing adenosis, epithelial calcifications, or papillary apocrine changes. Staged as BIRADS III/IVa. |
| **Juvenile Fibroadenoma**  | Occurs in adolescents   | Rapid growth, skin ulceration absent (unlike phyllodes).                                                                      |

### Diagnosis and Investigations

A **Triple Assessment** is required.

#### 1. Imaging

- **Ultrasound Breast (USG):** Investigation of choice (IOC) for young women (<35 years).
  - **Findings:** Smooth, well-defined tumor, wider than it is tall, with no increase in vascularity.
- **Mammography:** Usually done in older women.
  - **Findings:** Well-localized smooth regular shadow.
  - **Calcification:** In older patients/involution, they present with characteristic **"Popcorn Calcification"** (coarse calcification).

> [!warning] Diagram Alert
> Mammogram showing popcorn calcification

#### 2. Pathology

- **FNAC (Fine Needle Aspiration Cytology):** Shows benign epithelial cells in honeycomb sheets.
  - _Scoring:_ C2 (Benign cells).
- **Core Needle Biopsy (CNB):** The confirmatory test. Essential to differentiate from [[Phyllodes tumor]].

### Differential Diagnosis

1.  **Phyllodes Tumor (Cystosarcoma Phyllodes):** Rapidly growing, variegated consistency, occurs in 4th/5th decade.
2.  **Carcinoma Breast (Medullary/Circumscribed):** Hard, irregular, fixed.
3.  **Breast Cyst:** Fluctuant (though tense cysts feel hard), non-mobile.
4.  **Fibroadenosis (Fibrocystic Disease):** Tender, nodular, cyclical pain.
5.  **[[Lipoma]]:** Soft, subcutaneous.

### Management

Management depends on the size, age, and patient anxiety.

#### Conservative Management

- **Indications:**
  - Small size (< 3 cm).
  - Single lesion.
  - Age < 30 years.
  - Confirmed benign on Triple Assessment (BIRADS II).
- **Plan:** Reassurance and regular follow-up with USG (e.g., at 6-month intervals).

#### Surgical Management

- **Indications for Surgery:**
  1.  Increase in size / Rapid growth.
  2.  Family history of breast cancer.
  3.  Painful fibroadenoma.
  4.  **Giant Fibroadenoma** (> 5 cm).
  5.  Patient anxiety/desire for removal.
  6.  Suspicious features (Complex/Atypical on biopsy).

- **Procedures:**
  1.  **Enucleation/Excision:**
      - _Incision:_ **Periareolar** (cosmetic) or directly over the lump (avoided if possible).
      - _Technique:_ The capsule is incised, and the tumor is shelled out.
      - _Closure:_ Subcuticular sutures.
  2.  **Vacuum-Assisted Breast Biopsy (VABB):** A minimally invasive, scarless technique for removal.

### Complications

1.  **Calcification:** Occurs in long-standing cases.
2.  **Infarction:** Can occur, especially during pregnancy.
3.  **Malignancy:** Extremely rare. If it occurs, it is usually Lobular Carcinoma in Situ (LCIS) within the fibroadenoma.

---

### **Mnemonic for Surgical Indications:** **"Giant SPACE"**

- **Giant** type (>5cm)
- **S**ize increasing
- **P**ain
- **A**nxiety of patient
- **C**ancer family history
- **E**quivocal diagnosis (Complex type)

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
