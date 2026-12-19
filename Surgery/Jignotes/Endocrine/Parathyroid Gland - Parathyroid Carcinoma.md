---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 140
---
# Parathyroid Gland - Parathyroid Carcinoma

Parathyroid carcinoma is a rare malignancy accounting for less than 1% of all cases of [[Hyperparathyroidism#Primary Hyperparathyroidism|Primary hyperparathyroidism]] (PHPT). Unlike benign Parathyroid adenoma, these tumors are often slow-growing but clinically aggressive due to the severe metabolic complications of [[Hypercalcemia]] rather than tumor burden.

#### Etiology and Risk Factors
*   **Radiation:** A history of prior Neck irradiation is the only known environmental risk factor.
*   **Genetic Syndromes:**
    *   Hyperparathyroidism-jaw tumor syndrome (HPT-JT).
    *   Familial isolated hyperparathyroidism.
    *   Multiple Endocrine Neoplasia (MEN type 1 and MEN type 2A).

#### Clinical Features
Clinically, Parathyroid carcinoma mimics Primary hyperparathyroidism but the presentation is typically more severe.

| Feature | Parathyroid Adenoma | Parathyroid Carcinoma |
| :--- | :--- | :--- |
| **Serum Calcium** | Mildly elevated (<11–12 mg/dL) | **Severe elevation** (>14 mg/dL or >3.5 mmol/L) |
| **Palpable Mass** | Rare (<5%) | **Common** (approx. 50% of patients) |
| **Target Organs** | "Bones, stones, groans" (often asymptomatic) | **Severe bone disease** (Osteitis fibrosa cystica), renal stones, and renal failure are common. |
| **Local Invasion** | Absent | May present with **hoarseness** (Recurrent laryngeal nerve palsy) or [[Dysphagia]]. |

**Mnemonic for Clinical Clues:** **"Hard and High"**
*   **Hard** palpable neck mass.
*   **High** [[Calcium]] and [[Parathyroid Hormone]] (PTH) levels.

#### Diagnostic Evaluation

**1. Biochemistry**
*   **Serum Calcium:** Usually >14 mg/dL.
*   **Serum PTH:** Significantly elevated (often >3–10 times the upper limit of normal).
*   **Alkaline Phosphatase:** Elevated (indicates high bone turnover).
*   **hCG subunits:** Alpha and beta subunits may be elevated in functioning carcinomas.

**2. Imaging**
> [!warning] Diagram Alert
> Axial CT scan of the neck showing a heterogeneous mass invading the thyroid gland
*   **Ultrasound Neck:** Shows a hypoechoic mass, often large (>3 cm), with ill-defined margins or invasion into the [[Thyroid gland]].
*   **Sestamibi Scan**: Useful for localization but cannot reliably distinguish carcinoma from adenoma.
*   **CT/MRI Neck:** Essential to assess local invasion into the trachea, esophagus, or major vessels and to detect lymphadenopathy.

**3. Biopsy**
*   **Contraindication:** Fine Needle Aspiration Cytology (FNAC) is generally **contraindicated** if carcinoma is suspected because it can cause capsular rupture and tumor seeding (Parathyromatosis) along the needle track.
*   Differentiation between adenoma and carcinoma on cytology is extremely difficult.

#### Histopathology
Diagnosis is often retrospective (after surgery) because frozen sections are difficult to interpret. The **WHO criteria** emphasize invasion.

**Histological Features (Schantz and Castleman Criteria):**
*   **Trabecular architecture** of tumor cells.
*   **Thick fibrous bands** traversing the tumor.
*   **Capsular invasion** (absolute criterion).
*   **Vascular invasion** (absolute criterion).
*   **Mitotic figures** (frequent mitosis).

**Immunohistochemistry (Molecular Markers):**
These are crucial for differentiating difficult cases (atypical adenoma vs. carcinoma).
*   **Parafibromin:** Loss of expression (negative staining) has 100% specificity for carcinoma.
*   **PGP 9.5 (Protein Gene Product 9.5):** Upregulated (positive staining) in carcinoma.
*   **Ki-67:** High proliferation index.

#### Management

**A. Surgical Management**
Surgery is the only potentially curative treatment. The initial operation offers the best chance of cure.

*   **Principle:** **En bloc resection**.
*   **Procedure:**
    *   Avoid rupturing the tumor capsule (prevents local seeding).
    *   Excision of the tumor with the ipsilateral Thyroid lobe (Hemithyroidectomy).
    *   Removal of adjacent involved soft tissues/muscles.
    *   **Lymph Node Dissection:**
        *   **Central Compartment:** Performed if nodes are palpable or suspicious.
        *   **Lateral Neck Dissection:** Performed if lateral nodes are involved.
    *   *Note:* Prophylactic radical neck dissection is not routinely recommended unless nodes are clinically involved.

**B. Medical Management (Control of Hypercalcemia)**
Used for inoperable disease, preparation for surgery, or acute crisis.
*   **Hydration:** Aggressive IV saline to promote calciuresis.
*   **[[Bisphosphonates]]:** IV Pamidronate or Zoledronic acid to inhibit osteoclasts.
*   **[[Cinacalcet]]:** Calcimimetic agent; targets the calcium-sensing receptor to lower PTH secretion (Dosage: 30–90 mg QID).
*   **[[Denosumab]]:** RANKL inhibitor for refractory hypercalcemia.

**C. Adjuvant Therapy**
*   **[[Breast - Radiotherapy|Radiotherapy]]:** Generally radioresistant. However, adjuvant radiation to the neck and mediastinum may be considered in high-risk cases to reduce local recurrence, though survival benefit is limited.
*   **[[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]]:** Limited efficacy. Regimens like Dacarbazine have been tried with minimal success.

#### Prognosis and Follow-up
*   **Recurrence:** High rate of local recurrence (up to 50%). Recurrence is often signaled by a rise in serum Calcium and PTH levels.
*   **Metastasis:** Spreads via lymphatics (cervical nodes) and blood (Lung > Liver > Bone).
*   **Survival:** 5-year survival is approximately 85%, but 10-year survival drops significantly. Death is usually caused by uncontrollable Hypercalcemia rather than tumor mass effect.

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
