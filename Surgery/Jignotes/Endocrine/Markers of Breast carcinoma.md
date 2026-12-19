---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 198
---

# Breast - Markers of Breast carcinoma
In the management of [[breast carcinoma]], markers play a pivotal role in diagnosis, prognosis, and determining the appropriate therapeutic regimen. These can be broadly classified into tissue markers (Immunohistochemistry), serum markers, and genetic markers.

## 1. Tissue Markers (Immunohistochemistry)

These are assessed on the biopsy specimen (Core needle biopsy or surgical specimen) and are mandatory for all invasive carcinomas.

### A. Hormone Receptors (ER and PR)
Estrogen Receptor (ER) and Progesterone Receptor (PR) are nuclear receptors. They are cytosolic glycoproteins present in the breast and tumor tissue.

*   **Assessment:** Measured using the **Allred Score** (Score 0–8).
    *   Score depends on the percentage of cells staining positive and the intensity of the stain.
*   **Significance:**
    *   **ER Positive (+ve):** Defined as >1% of tumor cells staining positive.
    *   **ER Negative (-ve):** <1% staining.
*   **Clinical Implications:**
    *   **Prevalence:** ER positivity is more common in [[Chronic Cystitis#Postmenopausal Women|postmenopausal women]] (60%) compared to premenopausal women (30%).
    *   **Prognosis:** ER+ tumors generally have a **better prognosis** (less aggressive).
    *   **Prediction:** ER status predicts the response to hormonal therapy (Endocrine therapy).
        *   **ER+ patients:** Respond well to Tamoxifen (SERM) and [[Aromatase Inhibitors]] (e.g., Letrozole, Anastrozole).
        *   **ER- patients:** Poor response to hormonal therapy; generally require chemotherapy.

### B. HER2/neu Receptor (c-erbB-2)
HER2/neu is a transmembrane growth factor receptor. Overexpression indicates aggressive tumor behavior.

*   **Assessment:** Measured via [[Immunohistochemistry]] (IHC) on a scale of 0 to 3+.
*   **IHC Scoring System:**
    *   **Score 0 or 1+:** Negative.
    *   **Score 2+:** **Equivocal** (Borderline). Requires confirmation via [[Fluorescence In Situ Hybridization]] (FISH).
        *   If FISH shows amplification: Treated as Positive.
        *   If FISH shows non-amplification: Treated as Negative.
    *   **Score 3+:** Positive.
*   **Clinical Implications:**
    *   **Prognosis:** HER2+ tumors are biologically aggressive and have a poorer prognosis if untreated.
    *   **Prediction:** Predicts response to targeted monoclonal antibody therapy.
    *   **Drugs:** [[Trastuzumab]] (Herceptin), Pertuzumab, and [[Lapatinib]].

### C. Ki-67 (Proliferation Index)
Ki-67 is a nuclear protein associated with cellular proliferation (cell division).
*   **Significance:** It determines the "aggressiveness" or growth rate of the tumor.
*   **Utility:** Helps distinguish between **Luminal A** (low proliferation) and **Luminal B** (high proliferation) subtypes.
*   **Cut-off:** Values >14% or >20% (varying guidelines) are considered high proliferation.

---

## 2. Molecular Classification of Breast Cancer

Based on the gene expression profiling and the IHC markers (ER, PR, HER2, Ki-67), breast cancer is divided into molecular subtypes which guide systemic therapy.

> [!warning] Diagram Alert
> flow chart showing the classification of breast cancer molecular subtypes based on receptor status

| Molecular Subtype | ER / PR Status | HER2 Status | Ki-67 (Proliferation) | Prognosis | Treatment Approach |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Luminal A** | Positive | Negative | Low | **Best** | Hormonal Therapy |
| **Luminal B** | Positive | +/- | High | Intermediate | Hormonal + Chemotherapy |
| **HER2 Enriched** | Negative | **Positive** | High | Poor | Targeted Therapy + Chemo |
| **Basal-like (Triple Negative)**| **Negative** | **Negative** | High | **Worst** | Chemotherapy |

*   **Triple Negative Breast Cancer (TNBC):**
    *   Lacks expression of ER, PR, and HER2.
    *   More common in young patients and those with BRCA1 mutation.
    *   **TNBC Paradox:** Shows good initial response to chemotherapy but has a high rate of early recurrence and aggressive behavior.

---

## 3. Serum Tumour Markers

These are biochemical indicators found in the blood. They are **not** used for primary diagnosis due to low sensitivity and specificity in early disease but are valuable for monitoring.

### A. CA 15-3 (Carbohydrate Antigen 15-3)
*   Most specific marker for breast carcinoma.
*   **Utility:**
    *   Monitoring response to treatment in metastatic disease.
    *   Detecting recurrence during follow-up (rise in levels may precede clinical recurrence).
    *   Levels may be elevated in advanced stage (Stage III/IV).

### B. Carcinoembryonic Antigen (CEA)
*   Non-specific marker (also raised in colon, stomach, pancreas, lung cancers).
*   Used in conjunction with CA 15-3 to monitor metastatic breast cancer.

### C. Other Emerging Markers
*   **Circulating Cell-free Tumor DNA (cfDNA):** Liquid biopsy technique to detect mutations.
*   **Circulating Tumor Cells (CTCs):** Presence in peripheral blood predicts poor prognosis.

---

## 4. Genetic Markers

Genetic testing is crucial for assessing hereditary risk and determining eligibility for specific therapies (e.g., PARP inhibitors).

*   **BRCA 1:**
    *   Location: Long arm of **Chromosome 17**.
    *   Associated with: Poorly differentiated, invasive ductal carcinoma, Triple Negative Breast Cancer, and [[Ovarian cancer]].
*   **BRCA 2:**
    *   Location: Long arm of **Chromosome 13**.
    *   Associated with: Well-differentiated carcinoma, ER+ tumors, and Carcinoma of Male Breast.
*   **p53:** Tumor suppressor gene mutation associated with Li-Fraumeni syndrome and aggressive breast cancers.

---

## 5. Genomic Profiling Tests

These are multigene assays performed on tumor tissue to predict the risk of recurrence and the benefit of chemotherapy in early-stage, ER-positive, HER2-negative breast cancer.

*   **Oncotype DX:** 21-gene assay. Provides a Recurrence Score (RS).
    *   Low score: Hormone therapy alone.
    *   High score: Chemotherapy + Hormone therapy.
*   **MammaPrint:** 70-gene signature.
*   **EndoPredict:** 12-gene assay.

---

### Mnemonic for Molecular Subtypes
**"L A** is **L**azy (Low Ki67, Best prognosis), **B**asal is **B**ad (Triple negative, Worst prognosis)"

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
