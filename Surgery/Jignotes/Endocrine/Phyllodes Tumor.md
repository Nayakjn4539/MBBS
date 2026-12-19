---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 187
---

# Phyllodes Tumor (Cystosarcoma Phyllodes)

### Introduction

Phyllodes Tumorlesion of the breast. Historically known as **Cystosarcoma Phyllodes** (coined by Johannes MÃ¼ller in 1838), this term is largely a misnomer because the majority of these tumours are benign, and "cysto" refers to the cystic spaces seen within the tumour rather than true cysts.

- **Origin:** Arises from the intralobular stroma of the breast (unlike carcinoma breast which arises from ducts/lobules).
- **Incidence:** Rare, accounts for <1% of all breast neoplasms.
- **Age:** Commonly affects women aged **40-50 years** (older than the typical age for [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]]).

### Pathology

The term "Phyllodes" is derived from the Greek word _phullon_, meaning **leaf**, describing the characteristic histological pattern.

- **Gross Appearance:**
  - Large, fleshy, and lobulated.
  - Cut surface shows whorled appearance with clefts and cystic spaces.
  - Often exhibits areas of **necrosis** and **haemorrhage** due to rapid growth.
- **Microscopy:**
  _ **Biphasic tumour:** Contains both epithelial and stromal elements.
  _ **Stromal hypercellularity:** This distinguishes it from a fibroadenoma. \* **Leaf-like pattern:** Projections of stroma covered by epithelium project into cystic spaces
  > [!warning] Diagram Alert
  > histology showing leaf-like stromal projections covered by epithelium.

#### Classification

Based on stromal cellularity, mitotic activity, and nuclear atypia, they are classified into three grades:

1.  **Benign (60-75%):** Resembles fibroadenoma but with higher cellularity.
2.  **Borderline:** Intermediate features.
3.  **Malignant:** Marked stromal overgrowth, high mitotic index (>10 mitoses/10 HPF), and infiltrative borders.

### Clinical Features

The clinical presentation can be dramatic due to the size of the tumour.

- **Lump:**
  - **Rapidly growing**, painless breast mass.
  - **Size:** Often large/massive (can be >5-10 cm).
  - **Consistency:** Variable; usually firm to soft.
  - **Surface:** **Bosselated** (bumpy/lobulated) surface is characteristic.
  - **Mobility:** usually mobile, not fixed to the pectoralis major muscle or chest wall (unless very advanced/malignant).
- **Skin Changes:**
  - **Dilated subcutaneous veins** are frequently seen over the tumour due to high vascularity.
  - **Pressure Necrosis:** The skin may become shiny and thinned out.
  - **Ulceration/Fungation:** Massive tumours may cause pressure atrophy of the overlying skin leading to ulceration.
    - **Important Clinical Sign:** Unlike a fungating carcinoma, the tumour does _not_ infiltrate the skin. A **probe can be passed** underneath the overhanging skin edges of a fungating phyllodes tumour.
- **Lymph Nodes:**
  - Axillary lymphadenopathy is rare (<10% of cases).
  - If nodes are palpable, they are usually reactive due to necrosis or infection of the ulcer.

### Differential Diagnosis

It is often difficult to distinguish clinically from other large breast masses.

| Condition                   | Differentiating Features                                                                   |
| :-------------------------- | :----------------------------------------------------------------------------------------- |
| **Giant Fibroadenoma**  | Occurs in younger age group (15-25 yrs); grows slowly; no fungation.                     |
| **Carcinoma Breast**        | Hard, irregular, fixed to skin/chest wall; _Peau d'orange_; axillary nodes often positive. |
| **Breast Abscess**      | Signs of inflammation (rubor, calor, dolor); systemic fever; fluctuant.                    |
| **Retro-mammary Abscess**   | Pushes breast forward; history of TB or infection.                                         |
| **Soft Tissue Sarcoma** | Rare; lacks epithelial elements on biopsy.                                                 |

### Investigations

A **Triple Assessment** is mandatory.

1.  **Imaging:**
    - **Mammography:** Shows a large, well-defined, rounded/lobulated density with smooth margins. Halo sign may be present. Calcifications are rare.
    - **Ultrasound Breast:** Shows a solid, hypoechoic, well-defined mass with cystic spaces (clefts). Posterior acoustic enhancement may be seen.
2.  **Pathology:**
    - **Fine Needle Aspiration Cytology (FNAC):** May just show stromal cells; often difficult to distinguish from fibroadenoma.
    - **Core Needle Biopsy:** **Investigation of Choice.** It allows evaluation of the stromal architecture and mitotic rate to grade the tumour.
3.  **Staging (for Malignant cases):**
    - **CT Chest/Abdomen:** To look for distant metastasis (Lungs are the most common site).

### Management

The mainstay of treatment is **Surgery**.

#### 1. Wide Local Excision (WLE)

- **Indication:** Benign or borderline tumours where negative margins can be achieved with good cosmetic results.
- **Technique:** Excision of the tumour with a **1 cm margin** of clear normal breast tissue.
- **Rationale:** Enucleation (shelling out) is **contraindicated** because phyllodes tumours have microscopic projections into surrounding tissue, leading to high recurrence rates if not excised widely.

#### 2. Simple Mastectomy

- **Indication:**
  - Huge tumours where WLE would result in significant cosmetic deformity.
  - Recurrent tumours.
  - Malignant phyllodes with infiltrative margins.
  - If the breast is small relative to the tumour size.
- **Procedure:** Removal of the entire breast tissue including the nipple-areola complex.

#### 3. Axillary Lymph Node Dissection (ALND)

- **Status:** **NOT** routinely performed.
- **Reason:** Spread is primarily **haematogenous** (blood-borne). Lymphatic spread to axillary nodes is very rare.
- **Exception:** ALND is performed only if there are clinically palpable nodes that are proven metastatic on biopsy.

#### 4. Adjuvant Therapy

- **Radiotherapy:** May be considered for high-grade malignant tumours or if margins were close/positive to reduce local recurrence.
- **Chemotherapy:** Role is controversial and generally limited; used in metastatic disease (similar protocols to soft tissue sarcomas).
- **Hormonal Therapy:** Not effective (Tumours are usually ER/PR negative).

### Prognosis and Spread

- **Recurrence:** Local recurrence is common, especially if surgical margins were inadequate.
- **Metastasis:**
  - Occurs in malignant varieties.
  - **Route:** Haematogenous spread.
  - **Sites:** **Lungs** (Most common), followed by bone, liver, and brain.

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
