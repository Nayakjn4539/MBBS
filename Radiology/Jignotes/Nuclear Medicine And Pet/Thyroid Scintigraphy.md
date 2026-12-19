---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 198
---

# Thyroid Scintigraphy

Thyroid scintigraphy is a functional nuclear medicine imaging modality used to evaluate the physiological and anatomical status of the thyroid gland. It involves the administration of a radiopharmaceutical that is targeted to the thyroid tissue, followed by image acquisition using a Gamma camera to detect the distribution of the radiotracer.

### Radiopharmaceuticals Used in Thyroid Imaging
The ideal radiopharmaceutical should emit gamma rays with sufficient energy to exit the body but low enough for proper collimation, and have a short half-life to minimize radiation exposure. 

| Radiopharmaceutical | Half-life | Principal Emission | Biological Behavior | Primary Clinical Application |
| --- | --- | --- | --- | --- |
| **Technetium-99m (99mTc) Pertechnetate** | 6 hours | 140 keV (Gamma) | Actively *trapped* by the thyroid gland but **NOT organified**. | Routine imaging. It is cheap, readily available, and offers a low radiation dose. |
| **Iodine-123 (123I)** | 13.2 hours | 159 keV (Gamma) | Actively *trapped* and *organified* into thyroid hormones. | Preferred for imaging retrosternal or ectopic thyroid tissue, neonatal hypothyroidism, and post-thyroidectomy follow-up. |
| **Iodine-131 (131I)** | 8.06 days | 364 keV (Gamma) <br> 192 keV (Beta) | Actively *trapped* and *organified*. Emits highly destructive beta particles. | Systemic targeted therapy for hyperthyroidism and differentiated thyroid cancer (papillary/follicular). Used for imaging metastases after total thyroid ablation. |

### Patient Preparation and Contraindications
*   **Contraindications:** Pregnancy and lactation. Both iodide and pertechnetate freely cross the placental barrier and are secreted into breast milk, posing a high radiation risk to the fetus or infant.
*   **Dietary and Contrast Iodine Load:** Recent administration of iodine-containing radiographic contrast media heavily suppresses thyroid radiotracer uptake for up to a month. Patients must avoid such contrast prior to the scan. 
*   **Medications:** 
    *   Thyroid supplements (Thyroxine/T4) should be switched to T3 a month prior, and then T3 stopped a few days before the study to avoid suppressing TSH and subsequent tracer uptake.
    *   Amiodarone contains a massive iodine load and can drastically impair imaging.
    *   Antithyroid drugs (like Carbimazole) interfere with iodine *organification* but do not block *trapping*. Therefore, they do not need to be stopped if imaging is being performed using 99mTc-Pertechnetate (which only relies on trapping).

### Clinical Indications
Thyroid scintigraphy serves as a vital problem-solving tool, especially in distinguishing the etiology of thyrotoxicosis and evaluating thyroid nodules.
1.  Distinguishing **Graves' Disease** (diffuse toxic goitre) from **Plummer's Disease** (toxic multinodular goitre or autonomous toxic nodule).
2.  Assessing the functional status (hot, warm, cold) of palpable thyroid nodules.
3.  Locating ectopic thyroid tissue (e.g., lingual thyroid, struma ovarii, or mediastinal extensions).
4.  Detecting functioning metastases in differentiated thyroid cancers after total thyroidectomy.
5.  Evaluating neonatal hypothyroidism to rule out thyroid agenesis or ectopic glands.

### Evaluation of Thyroid Nodules
Nodules are categorized based on their radiotracer uptake compared to the surrounding normal thyroid parenchyma.

#### 1. The "Cold" (Photopenic) Nodule
A cold nodule demonstrates absent or significantly reduced radiotracer uptake compared to normal tissue. 
*   **Clinical Significance:** A solitary cold nodule carries the highest risk of malignancy (approximately 20%).
*   **Management:** Fine Needle Aspiration Cytology (FNAC) is mandatory to rule out cancer.
*   *Mnemonic for causes of a COLD nodule:* **CANCER**
    *   **C**ysts (Colloid cysts)
    *   **A**denoma (Non-functioning benign adenoma)
    *   **N**odular goitre (Prominent inactive nodule in MNG)
    *   **C**arcinoma (Papillary, Follicular, Medullary)
    *   **E**xtraneous Artefact / Abscess
    *   **R**iedel’s Thyroiditis or localized Subacute Thyroiditis

#### 2. The "Hot" (Hyperfunctioning) Nodule
A hot nodule shows intensely increased focal radiotracer uptake, often with complete suppression of the surrounding normal thyroid gland due to negative TSH feedback.
*   **Clinical Significance:** Almost exclusively benign. The risk of malignancy in a purely hot nodule is extremely rare (<1%).
*   **Pathology:** Typically represents a functioning autonomous toxic adenoma (Plummer's disease).

#### 3. The "Warm" (Indeterminate) Nodule
Shows radiotracer uptake equal to the surrounding normal thyroid tissue. The malignancy risk is intermediate (around 5%), and further evaluation may be needed depending on clinical suspicion.

### Scintigraphic Patterns in Diffuse Thyroid Diseases

*   **Graves' Disease (Diffuse Toxic Goitre):** 
    *   Presents with uniformly increased, intense radiotracer uptake across both enlarged lobes.
    *   A prominent, hyperactive **Pyramidal Lobe** is frequently visible.
*   **Multinodular Goitre (MNG):**
    *   Demonstrates an asymmetrically enlarged gland with a patchy, heterogeneous distribution of radiotracer. It features a mixture of hot, warm, and cold nodules interspersed with normal tissue.
*   **Hashimoto's Thyroiditis:**
    *   In early stages, it can show diffusely increased or patchy uptake.
    *   In late/end-stage disease, the gland becomes fibrotic, resulting in diffusely reduced or completely absent uptake.
*   **Subacute (De Quervain's) Granulomatous Thyroiditis:**
    *   Presents clinically with a very painful, tender neck following a viral illness.
    *   Scintigraphy reveals diffusely reduced or absent radiotracer uptake ("blank neck"). This occurs because pre-formed thyroid hormones leak out of the inflamed gland, suppressing TSH, and the damaged follicular cells lose their ability to trap iodine/pertechnetate.

### Special Technique: The Perchlorate Discharge Test
*   **Purpose:** To differentiate between a defect in iodine *trapping* versus a defect in iodine *organification* (e.g., Pendred's syndrome or Hashimoto's early phase).
*   **Mechanism:** 
    1. A diagnostic dose of 131I is administered. 
    2. Two hours later, potassium perchlorate is administered. Perchlorate competitively blocks further iodine trapping and rapidly washes out any unbound (non-organified) iodine.
*   **Interpretation:** A normal thyroid gland immediately binds (organifies) the iodine, so activity remains high. If an organification defect is present, the perchlorate will suddenly discharge the trapped but unbound iodine, causing a sharp drop in gland radioactivity.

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
