---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 189
---

# Breast - Paget's Disease

### Definition and Overview
Paget's disease of the nipple is a rare form of breast malignancy characterised by an eczematous-like eruption of the nipple and areola. It accounts for approximately 1-4% of all breast cancers.
*   **Key Concept:** It is almost invariably associated with an underlying intraductal carcinoma (DCIS) or invasive ductal carcinoma within the breast parenchyma.
*   **Pathogenesis:** Malignant cells (Paget cells) extend from the lactiferous ducts into the epidermis of the nipple. This theory is known as the **Epidermotropic theory**.

---

### Clinical Features
The presentation is notoriously deceptive, often leading to delays in diagnosis because it is mistaken for benign skin conditions.

*   **Age:** Usually affects post-menopausal women (Peak: 50–60 years).
*   **Laterality:** Almost always **unilateral**.
*   **Symptoms:**
    *   **Itching and burning:** Often the earliest symptoms.
    *   **Eczematous change:** Redness, crusting, and scaling of the nipple.
    *   **Discharge:** Serosanguinous (blood-stained) discharge may be present.
*   **Signs:**
    *   **Surface:** The lesion typically starts at the nipple and spreads to the areola. It appears moist, red, and granular (like a "strawberry").
    *   **Destruction:** The nipple may be flattened, retracted, or completely destroyed/eroded (a distinguishing feature from eczema).
    *   **Lump:** A palpable breast mass is present in approximately 50% of cases. If a lump is palpable, it usually indicates an underlying invasive carcinoma. If no lump is palpable, it is likely Ductal Carcinoma In Situ (DCIS).

> [!warning] Diagram Alert
> Clinical illustration showing unilateral red, crusted nipple with erosion compared to a normal breast

### Pathology
*   **Macroscopy:** The area looks red, raw, and ulcerated.
*   **Microscopy:** The hallmark feature is the presence of **Paget cells**.
    *   **Appearance:** Large, round or ovoid cells with clear, pale, vacuolated cytoplasm and large hyperchromatic (dark) nuclei.
    *   **Location:** These cells are found within the epidermis of the nipple, singly or in clusters. They do not invade the basement membrane in the pure form (carcinoma in situ).
    *   **Staining:** Periodic acid-Schiff (PAS) positive (due to mucin).

---

### Differential Diagnosis: Paget's Disease vs. Eczema
This is a classic exam topic. Misdiagnosis is common.

| Feature | [[Acute Eczematous Dermatitis\|Eczema]] of Nipple | [[Paget's Disease of Bone\|Paget's Disease]] |
| :--- | :--- | :--- |
| **Laterality** | Usually **Bilateral** | Always **Unilateral** |
| **Age/Status** | Younger women; often during **lactation** | Older/Post-menopausal women |
| **Itching** | Severe itching | Mild itching or burning |
| **Nipple** | Intact; may be cracked | **Destroyed** or eroded |
| **Vesicles** | Present (weeping) | Absent (usually) |
| **Boundaries** | Ill-defined | Well-defined edges |
| **Underlying Lump** | Absent | Present in ~50% of cases |
| **Response to Steroids**| Heals rapidly | Does not heal; may temporarily improve |

**Clinical Rule:** Any case of eczema of the nipple that does not respond to topical corticosteroids within 3 weeks must be biopsied to rule out Paget's disease.

---

### Staging (AJCC 8th Edition)
The staging of Paget's disease depends on the presence of an underlying tumor.

*   **Tis (Paget’s):** Paget’s disease of the nipple **not** associated with invasive carcinoma or DCIS in the underlying breast parenchyma.
*   **Note:** If an underlying tumor is found (invasive or DCIS), the cancer is staged according to the size and characteristics of that underlying tumor.

---

### Investigations
1.  **Tissue Diagnosis (Gold Standard):**
    *   **Punch biopsy:** Full-thickness biopsy of the nipple skin.
    *   **Wedge biopsy:** If punch is inconclusive.
    *   **Scraping cytology:** May show Paget cells but less reliable.
    *   **Nipple print cytology:** Pressing a slide against the raw surface.
2.  **Imaging:**
    *   **Mammography:** To detect underlying masses or microcalcifications suggestive of DCIS. A normal mammogram does *not* rule out Paget's.
    *   **Breast MRI:** Highly sensitive for detecting occult underlying malignancy if mammography is negative.
    *   **Ultrasound:** To evaluate axillary lymph nodes and breast parenchyma.

---

### Management
The treatment plan is dictated by the underlying pathology (invasive vs. in situ) and the extent of the disease.

#### 1. Surgical Management
*   **Standard:** **Simple Mastectomy** (Total Mastectomy).
    *   Historically the treatment of choice because the nipple-areola complex (NAC) is involved and multicentric disease is common.
    *   If invasive cancer is present, **axillary lymph node dissection** or **sentinel lymph node biopsy** is added.
*   **Breast Conserving Surgery (BCS):**
    *   **Central Lumpectomy:** Excision of the nipple-areola complex with a cone of underlying breast tissue.
    *   **Indication:** Feasible if the disease is limited to the nipple (Tis) or the underlying tumor is small and centrally located, and clear margins can be achieved with acceptable cosmesis.
    *   Must be followed by **[[Breast - Radiotherapy|Radiotherapy]]**.

#### 2. Adjuvant Therapy
*   **Radiotherapy:** Mandatory after breast-conserving surgery.
*   **[[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]] / Hormonal Therapy:** Depends on the characteristics of the underlying tumor (ER/PR status, HER2 status, and stage). HER2 overexpression is common in Paget's disease.

---

### Mnemonic for Clinical Features
**P A G E T**
*   **P** - **P**ruritus (itching) and burning.
*   **A** - **A**reolar involvement (starts at nipple $\rightarrow$ spreads to areola).
*   **G** - **G**ranular, red appearance.
*   **E** - **E**czema-like (but unilateral).
*   **T** - **T**umor underneath (50% chance).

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
