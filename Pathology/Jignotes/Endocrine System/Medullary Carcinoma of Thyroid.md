---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 874
---

# Medullary Carcinoma of Thyroid

**Overview**
*   **Definition**: A malignant proliferation of parafollicular C cells (which are neuroendocrine cells) of the [[thyroid gland]].
*   **Incidence**: Comprises approximately 5% of all [[thyroid carcinomas]].

**Pathogenesis and Genetics**
*   **Cell of Origin**: Derived from C cells which normally synthesize and secrete the hormone [[calcitonin]].
*   **Genetic Basis**: Medullary carcinoma can occur sporadically or as a familial syndrome.
    *   **Familial Cases**: Strongly associated with Multiple Endocrine Neoplasia type 2A (MEN 2A) and Multiple Endocrine Neoplasia type 2B (MEN 2B). These syndromes are linked to germline mutations in the RET oncogene (a tyrosine kinase receptor) located on chromosome 10q.
    *   **Prophylaxis**: Detection of the RET mutation in family members warrants prophylactic thyroidectomy.

> [!warning] Diagram Alert
> flowchart showing the differentiation of C cells, RET oncogene mutation, and progression to sporadic vs. familial medullary carcinoma

**Clinical Features and Secretory Syndromes**
*   **Presentation**: Most commonly presents as a solitary thyroid nodule or an enlarged cervical lymph node (regional metastasis is common).
*   **Hormonal Effects**: The tumor cells secrete calcitonin, which normally lowers serum calcium by increasing renal calcium excretion. High levels produced by the tumor can occasionally lead to clinical [[hypocalcemia]].
*   **Other Peptides**: The tumor may also elaborate other bioactive peptides such as [[prostaglandins]], histaminase, [[somatostatin]], [[vasoactive intestinal peptide]] (VIP), and [[Adrenocorticotropic Hormone|ACTH]].
*   **Paraneoplastic Syndromes**: Due to these ectopic secretions, patients may present with [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]], [[Cushing Syndrome|Cushing's syndrome]], and severe watery [[Epidemiology & control of acute diarrheal disease\|diarrhea]].

**Clinical Subtypes: Sporadic vs. Familial**

| Feature | Sporadic Medullary Carcinoma | Familial Medullary Carcinoma |
| :--- | :--- | :--- |
| **Frequency** | More common (majority of cases) | Less common (part of MEN 2A or MEN 2B) |
| **Age of Onset** | Middle to old age (5th-6th decades) | Younger age (2nd-3rd decades) |
| **Laterality** | Generally unilateral | Usually bilateral and multicentric |
| **Associated Lesions** | Absent | Multicentric C-cell hyperplasia in the surrounding thyroid |
| **Prognosis** | Generally better than familial | Worse (especially those associated with MEN 2B) |

**Morphology**
*   **Gross Appearance**:
    *   Appears as a firm to hard, grey-white to yellow-brown, well-defined mass.
    *   Large lesions often exhibit areas of hemorrhage and [[Tissue Necrosis|necrosis]].
*   **Microscopic Appearance**:
    *   **Tumor Cells**: Polygonal to spindle-shaped cells arranged in an organoid pattern forming nests, trabeculae, or solid sheets. Rarely, small, anaplastic cells may predominate.
    *   **Stroma**: The stroma characteristically contains abundant amyloid deposits. This amyloid stroma represents altered, stored calcitonin (prohormone) derived from the neoplastic C cells.
    *   **Special Stains**: The amyloid deposits are vividly demonstrated using Congo red stain, which imparts a pink-red color under light microscopy and a characteristic **apple-green birefringence** under polarizing microscopy.
*   **Electron Microscopy**:
    *   Reveals membrane-bound, electron-dense neurosecretory granules within the cytoplasm.

**Diagnosis and Tumor Markers**
*   **Tumor Markers**:
    *   **Calcitonin**: The primary and most specific tumor marker.
    *   **Carcinoembryonic antigen (CEA)**: Elevated and useful, especially in calcitonin-negative tumors.
*   **Prognosis**: 10-year survival is approximately 60-70%. Distant metastases are relatively rare compared to regional lymphatic spread.

*Mnemonic Note*: **M**edullary carcinoma = **M**EN 2A/2B, **M**utant RET, **M**ulticentric (in familial), a**M**yloid stroma.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
