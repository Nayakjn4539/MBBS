---
status: pending
tags: []
subject: Gynaecology
topic: Breast
up: 57
---

# Fibroadenoma

### **Definition and Epidemiology**

- **Definition**: A [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]] is a benign, biphasic tumor of the breast composed of both epithelial and stromal elements. It is an aberration of normal lobular development rather than a true neoplasm.
- **Incidence**: It is the most common benign breast mass in young women.
- **Age**: Commonly occurs in the reproductive age group, peaking between 20 and 30 years of age. It is less common in postmenopausal women unless they are on [[hormone replacement therapy]].

### **Etiology and Pathogenesis**

- **Hormonal Influence**: Fibroadenomas are **estrogen-dependent**. They typically grow during pregnancy or with exogenous estrogen use and may regress after [[menopause]].
- **ANDI Concept**: Classified under **Aberrations of Normal Development and Involution (ANDI)**. It represents a hyperplasia of a single lobule.

### **Pathology**

#### **Gross Appearance**

- **Capsule**: Well-circumscribed, encapsulated, and clearly demarcated from surrounding tissue.
- **Consistency**: Firm or rubbery.
- **Cut Surface**: Greyish-white, uniform, and bulging with slit-like spaces.
- **Size**: Usually 1–3 cm. If >5 cm or >500 g, it is termed a **Giant Fibroadenoma** (common in adolescents).

> [!warning] Diagram Alert
> Gross pathology of a fibroadenoma showing a well-circumscribed, grey-white solid mass with slit-like spaces

#### **Microscopic Appearance**

The tumor consists of proliferation of both connective tissue (stroma) and glandular tissue (epithelium).

- **Intracanalicular**: Stroma proliferates and compresses the ducts into slit-like clefts.
- **Pericanalicular**: Stroma proliferates around the ducts, maintaining their round or oval shape.
- _Note_: Both patterns often coexist in the same tumor and have no clinical significance.

### **Clinical Features**

- **Symptoms**:
  - Usually presents as a painless, slowly growing lump in the breast.
  - May cause discomfort or mastalgia prior to [[menstruation]].
- **Physical Examination**:
  - **Consistency**: Firm to rubbery.
  - **Mobility**: Highly mobile within the breast tissue. Due to this extreme mobility, it is classically termed the **"Breast Mouse"**.
  - **Borders**: Smooth, well-defined, and distinct.
  - **Solitary vs. Multiple**: Usually solitary, but can be multiple or bilateral in 10–15% of cases.

### **Diagnostic Evaluation: The Triple Assessment**

Diagnosis requires concordance of three elements: Clinical examination, Imaging, and Pathology.

#### **1. Imaging**

- **Ultrasound (USG)**:
  - _Modality of choice_ for women <35 years.
  - **Findings**: Well-circumscribed, homogeneous, hypoechoic solid mass. It is typically wider than it is tall. Differentiates solid mass from a cyst.
- **Mammography**:
  - Usually not indicated in young women due to dense breast tissue.
  - **Findings**: Well-defined soft tissue opacity.
  - **Calcification**: In older women, degenerating fibroadenomas may show coarse, large, **"Popcorn calcifications"**.

> [!warning] Diagram Alert
> Mammogram showing classic 'popcorn calcification' of an involuting fibroadenoma

#### **2. Tissue Diagnosis (Biopsy)**

- **Fine Needle Aspiration Cytology (FNAC)**: Sheets of epithelial cells (antler horn pattern) with bare nuclei in the background.
- **Core Needle Biopsy (CNB)**: Preferred over FNAC as it provides histological architecture and differentiates from phyllodes tumor. It has high sensitivity (97–99%).

### **Differential Diagnosis**

| Condition                | Differentiating Features                                                                  |
| :----------------------- | :---------------------------------------------------------------------------------------- |
| **Phyllodes Tumor**      | Rapidly growing, older age group (40s), leaf-like pattern on histology. Can be malignant. |
| **Breast Cyst**      | Fluctuant, anechoic on ultrasound (fluid-filled).                                         |
| **[[Breast Carcinoma]]** | Hard, irregular borders, fixed to skin/chest wall, microcalcifications on mammography.    |
| **Hamartoma**        | "Breast within a breast" appearance on imaging.                                           |

### **Management**

#### **Conservative Management (Observation)**

- **Indications**:
  - Small, asymptomatic masses.
  - Diagnosis confirmed as benign by **Triple Assessment** (Clinical + Imaging + Biopsy).
  - Patient is compliant with follow-up.
- **Protocol**: Regular follow-up with ultrasound (e.g., every 6 months) to monitor size stability.

#### **Surgical Excision**

- **Indications**:
  - Large size (>2–3 cm) or rapid growth.
  - Symptomatic (pain or discomfort).
  - Cosmetic deformity.
  - Patient anxiety or preference.
  - Suspicion of phyllodes tumor or indeterminate biopsy results.
  - Age >35–40 years (to rule out malignancy definitively).
- **Procedure**: Simple enucleation (excision biopsy) via a circumareolar incision (for cosmetic reasons) if the tumor is near the areola, or an incision directly over the mass following Langer's lines.

#### **Minimally Invasive Therapies**

- **Cryoablation**: An office-based procedure using extreme cold to destroy the fibroadenoma. Approved by the FDA for fibroadenomas that are visible on ultrasound and biopsy-proven.
- **Vacuum-Assisted Biopsy**: Can be used to completely remove small fibroadenomas.

> [!warning] Diagram Alert
> Flowchart showing management of a palpable breast lump: Triple test -> Benign -> Observation vs Excision based on size/symptoms

### **Special Scenarios**

#### **Fibroadenoma in Pregnancy**

- May increase in size due to high levels of [[estrogen]] and [[progesterone]].
- Risk of **Red Degeneration** (hemorrhagic infarction) due to rapid growth outstripping blood supply (similar to uterine fibroids).
- Management is usually conservative unless there is suspicion of malignancy or massive growth.

#### **Complex Fibroadenoma**

- Contains cysts >3 mm, sclerosing adenosis, epithelial calcifications, or papillary apocrine changes.
- Associated with a slightly increased risk of [[breast cancer]] compared to simple fibroadenomas.

#### **Giant Fibroadenoma**

- Defined as >5 cm in diameter or >500 g.
- More common in adolescents.
- Requires surgical excision to prevent breast asymmetry and deformity.

---

**Mnemonic for Fibroadenoma Features:**
**P** - Painless
**R** - Rubber/Firm
**O** - Oestrogen dependent
**M** - Mobile (Breast Mouse)
**P** - Popcorn calcification (involuted)
**T** - Twenty to Thirty years old (common age)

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
