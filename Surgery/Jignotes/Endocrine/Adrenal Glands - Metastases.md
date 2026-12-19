---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 150
---

# Adrenal Glands - Metastases

## Introduction
The [[Adrenal Glands - Anatomy and Physiology|adrenal glands]] are a common site for metastatic disease, likely due to their rich sinusoidal blood supply. Metastases to the adrenal glands are frequently found during the staging of primary malignancies or as an [[Adrenal Glands - Incidentaloma#Adrenal Incidentaloma|adrenal incidentaloma]] (a mass found incidentally on imaging performed for other reasons).

## Common Primary Sites
Metastases can arise from carcinomas in various organs. The most common primary tumors spreading to the adrenal glands include:

*   [[Lung carcinoma]] (Most common)
*   [[Renal cell carcinoma]]
*   [[Breast carcinoma]]
*   [[Colorectal carcinoma]]
*   Gastric carcinoma
*   [[Melanoma]]
*   [[Lymphoma]]

**Note:** In a patient with a known extra-adrenal malignancy who presents with an adrenal mass, there is a **30–50%** probability that the mass is a metastasis. However, it is vital not to assume; benign non-functioning adenomas are still very common in this population.

## Clinical Presentation
*   **Asymptomatic:** The vast majority of adrenal metastases are clinically silent and detected radiologically.
*   **Adrenal Insufficiency (Addisonian Crisis):** This is rare and typically requires destruction of more than **90%** of both adrenal cortices. It may present as [[Postural Hypotension|hypotension]], electrolyte imbalance (hyponatremia, hyperkalemia), and hyperpigmentation if the onset is insidious. It can occur with bilateral metastases or massive adrenal hemorrhage (Waterhouse-Friderichsen syndrome).
*   **Pain:** Large metastases may cause flank or abdominal pain due to capsular distension or hemorrhage.

## Diagnostic Evaluation

The diagnostic goal is to determine if the mass is an isolated metastasis (potentially resectable) or part of widespread disseminated disease, and to rule out a functioning primary adrenal tumor.

### 1. Biochemical Screening (Functional Status)
Before any invasive procedure (biopsy) or surgery, **functioning tumors must be excluded**. Even in patients with known cancer, a concurrent [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] or [[Cushing Syndrome|Cushing's syndrome]] must be ruled out.

*   **Rule out Pheochromocytoma:** Plasma free metanephrines or 24-hour urinary metanephrines.
*   **Rule out Cushing’s:** Overnight 1-mg dexamethasone suppression test or 24-hour urinary free cortisol.
*   **Rule out Conn’s (if hypertensive):** Plasma aldosterone/renin ratio.

### 2. Imaging Characteristics
Imaging is used to distinguish benign adenomas from malignant lesions (metastases or adrenocortical carcinoma).

> [!warning] Diagram Alert
> CT scan appearance of adrenal metastasis showing irregular margins, central necrosis, and high density compared to a smooth, low-density benign adenoma

| Feature | Benign Adenoma | Malignant (Metastasis/Carcinoma) |
| :--- | :--- | :--- |
| **Size** | Usually < 4 cm | Often > 4–6 cm |
| **Margins** | Smooth, regular | Irregular, inhomogenous |
| **Density (CT)** | Lipid-rich (< 10 Hounsfield Units) | High density (> 10 HU) |
| **Contrast Washout** | Rapid washout (> 60% absolute washout) | Delayed/Slow washout |
| **Calcification** | Rare | Can be present |
| **Necrosis** | Absent | Present (central necrosis) |

*   **CT Scan:** The primary modality. Metastases typically have a density similar to or slightly higher than normal renal parenchyma but possess a thick wall or irregular borders.
*   **MRI:** Chemical shift MRI loses signal intensity on out-of-phase images in lipid-rich adenomas. Metastases (lipid-poor) show no signal change.
*   **FDG-PET/CT:** Highly sensitive for distinguishing benign from malignant lesions. Metastases usually show high uptake (SUVmax > liver uptake). It is crucial for staging to exclude occult disease elsewhere.

### 3. Image-Guided Biopsy
*   **Indication:** Biopsy is **not** routine. It is indicated only if:
    1.  The diagnosis is uncertain after imaging.
    2.  The patient has a known history of cancer, and confirming metastasis will alter the treatment plan (e.g., systemic chemotherapy vs. surgery).
    3.  To obtain tissue for molecular profiling.
*   **Contraindication:** **Absolute contraindication** if pheochromocytoma has not been biochemically ruled out, as biopsy can precipitate a hypertensive crisis.
*   **Technique:** CT or Ultrasound-guided fine-needle aspiration cytology (FNAC). Note that FNAC often cannot distinguish between primary adrenocortical carcinoma and benign adenoma but is good for identifying non-adrenal tissue (metastasis).

## Management

### Surgical Management ([[Adrenal Glands - Open adrenalectomy|Adrenalectomy]])
Surgery is considered if the metastasis is isolated (oligometastatic disease), particularly from renal cell carcinoma or colorectal cancer, where resection may offer a survival benefit.

*   **Indications for Surgery:**
    *   Isolated adrenal metastasis.
    *   Primary tumor is resectable or controlled.
    *   Patient is fit for surgery.
    *   Absence of other metastatic sites (confirmed by PET-CT).
*   **Approach:**
    *   **Laparoscopic Adrenalectomy:** Preferred for smaller tumors (< 6 cm) and those without clear local invasion. Approaches include transperitoneal (most common) or retroperitoneal.
    *   **Open Adrenalectomy:** Required for large tumors (> 6-8 cm) or those with evidence of local invasion into surrounding structures (kidney, liver, IVC).

### Medical/Palliative Management
If there is widespread metastatic disease:
*   **Systemic Chemotherapy/Immunotherapy:** Tailored to the primary tumor type.
*   **Palliative Radiotherapy:** May be used for pain control.
*   **Steroid Replacement:** If bilateral metastases cause [[adrenal insufficiency]].

---
**Mnemonic for causes of Adrenal Mass (INCIDENTAL)**
*   **I**ncidentaloma (Non-functioning adenoma)
*   **N**eoplasia (Metastasis - Lung, Breast, Kidney, etc.)
*   **C**arcinoma (Adrenocortical)
*   **I**nfection (TB, Histoplasmosis)
*   **D**isease (MEN syndromes)
*   **E**ndocrine (Pheochromocytoma, Conn's, Cushing's)
*   **N**odular hyperplasia
*   **T**rauma (Hematoma)
*   **A**ldosteronoma
*   **L**ipoma/Myelolipoma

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
