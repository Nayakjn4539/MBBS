---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 176
---
# Multiple Endocrine Neuroplasia type 2A

# Multiple Endocrine Neoplasia Type 2A (MEN 2A)

Also known as **Sipple's Syndrome**.

### Overview and Genetics
Multiple Endocrine Neoplasia type 2A is a rare, autosomal dominant inherited disorder characterized by the development of tumors in specific endocrine glands.

*   **Genetic Defect:** Caused by a germline mutation in the **RET proto-oncogene** located on **chromosome 10**.
*   **Mutation Type:** Gain-of-function mutation.
*   **Specific Mutation:** Mutations in **codon 634** of the RET gene are commonly associated with MEN 2A.
*   **Pattern:** Transmission is autosomal dominant with high penetrance.

> [!warning] Diagram Alert
> schematic representation of chromosome 10 showing the RET proto-oncogene locus

### Clinical Components (The Triad)
MEN 2A is defined by the association of three specific conditions.

**Mnemonic:** **MPH** (Medullary thyroid cancer, Pheochromocytoma, Hyperparathyroidism) or **2 Ps and 1 M**.

| Component | Frequency | Key Features |
| :--- | :--- | :--- |
| **Medullary Thyroid Carcinoma (MTC)** | ~100% | Usually the first manifestation. Generally multicentric and bilateral. Preceded by C-cell hyperplasia. |
| **Phaeochromocytoma (PCC)** | ~50% | Tumor of the [[adrenal medulla]]. Often bilateral (>50%). Rarely malignant in MEN 2. Preceded by adrenal medullary hyperplasia. |
| **[[Hyperparathyroidism#Primary Hyperparathyroidism\|Primary Hyperparathyroidism]] (PHPT)** | 20–30% | Usually due to parathyroid hyperplasia. Often mild and asymptomatic. |

### Detailed Clinical Features

#### 1. Medullary Thyroid Carcinoma (MTC)
*   **Pathophysiology:** Arises from the parafollicular C-cells of the [[thyroid gland]], which secrete [[calcitonin]].
*   **Presentation:** Typically presents as a thyroid swelling or nodule. In familial cases, it occurs at a younger age compared to sporadic cases.
*   **Aggressiveness:** MTC is the main determinant of survival in MEN 2 syndromes.
*   **Biochemical Marker:** Elevated serum calcitonin (basal or stimulated).

#### 2. Phaeochromocytoma (PCC)
*   **Pathophysiology:** Catecholamine-secreting tumor of the adrenal medulla.
*   **Presentation:** May present with paroxysmal or continuous [[Systemic hypertension|hypertension]], headache, palpitations, and sweating.
*   **Safety Critical:** It is extremely important to exclude phaeochromocytoma prior to any surgical intervention for MTC or PHPT to avoid hypertensive crisis.
*   **Biochemical Markers:** Elevated plasma free metanephrines or 24-hour urinary fractionated metanephrines.

#### 3. Primary Hyperparathyroidism (PHPT)
*   **Pathophysiology:** Hyperplasia of the [[parathyroid glands]].
*   **Presentation:** Often asymptomatic with mild [[hypercalcemia]]. If symptomatic, may present with "bones, stones, abdominal groans" (e.g., renal calculi).

### Variants and Associations
There are specific subtypes and associated conditions linked to MEN 2A:

*   **Familial Medullary Thyroid Carcinoma (FMTC):** A variant where MTC occurs in isolation without phaeochromocytoma or hyperparathyroidism. It generally has a better prognosis.
*   **Hirschsprung's Disease (Megacolon):** Associated with MEN 2A (more common in type 2A than 2B) due to RET mutations affecting enteric nervous system development.
*   **Cutaneous Lichen Amyloidosis:** Pruritic, scaly, lichenified papules located over the upper back (interscapular region); strongly associated with specific RET codon 634 mutations.

### Diagnosis and Screening
*   **[[Molecular Diagnostics|Genetic Testing]]:** Analysis for *RET* mutations is the gold standard. Screening should be offered to first-degree relatives.
*   **Biochemical Screening:**
    *   **MTC:** Serum calcitonin and CEA.
    *   **PCC:** Plasma/Urinary metanephrines.
    *   **PHPT:** Serum [[Calcium]] and [[Parathyroid Hormone]] (PTH).

### Management Strategy

The sequence of management is critical to patient safety.

#### 1. Phaeochromocytoma (Priority #1)
*   **Rule:** If a patient has both MTC and PCC, the **phaeochromocytoma must be treated first**.
*   **Surgery:** Adrenalectomy.
    *   Because the condition is often bilateral (>50%), bilateral adrenalectomy may be required.
    *   **Cortical-sparing adrenalectomy** (subtotal adrenalectomy) is an option to avoid permanent steroid dependence (Addisonian state), provided the tumors are small (<3cm).

#### 2. Medullary Thyroid Carcinoma (Priority #2)
*   **Surgery:** Total Thyroidectomy is the treatment of choice.
*   **Prophylactic Surgery:** In gene carriers identified by screening, prophylactic thyroidectomy is recommended. The timing depends on the specific *RET* mutation aggressiveness (often performed in early childhood).
*   **Lymph Nodes:** Central neck dissection is usually required.

#### 3. Hyperparathyroidism (Priority #3)
*   **Surgery:** Usually performed concomitantly with thyroidectomy if indicated.
*   **Approach:** Since the disease is due to hyperplasia, a conservative stance is often adopted. Grossly enlarged glands are resected, but parathyroid tissue should be preserved where possible (often with a marking stitch) to avoid permanent [[hypoparathyroidism]].

> [!warning] Diagram Alert
> flowchart showing the management algorithm for a patient diagnosed with MEN 2A, highlighting the order of surgeries: Adrenal -> Thyroid

### Difference between MEN 2A and MEN 2B

| Feature | MEN 2A (Sipple's) | MEN 2B |
| :--- | :--- | :--- |
| **Medullary Thyroid Carcinoma** | Present (~100%) | Present (~100%), more aggressive |
| **Phaeochromocytoma** | Present (~50%) | Present (~50%) |
| **Parathyroid Hyperplasia** | **Present (20-30%)** | **Rare / Absent** |
| **Physical Phenotype** | Normal appearance | **Marfanoid habitus** |
| **Mucosal Neuromas** | Absent | **Present** (lips, tongue, eyelids) |
| **RET Mutation** | Codon 634 (common) | Codon 918 (common) |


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
