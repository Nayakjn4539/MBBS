---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 455
---

# Peripheral-T cell Lymphoma

### Peripheral T-Cell Lymphoma, Not Otherwise Specified (PTCL, NOS)

**Overview**
Peripheral T-cell lymphoma, unspecified is considered a "wastebasket" diagnosis that encompasses a heterogeneous group of mature T-cell neoplasms that do not fit neatly into other defined subtypes of T-cell lymphomas. It constitutes approximately 25% of all peripheral T-cell lymphomas. 

**Clinical Features**
*   **Age:** Predominantly affects adults or the elderly (typically presenting in the fifth to seventh decade of life). 
*   **Presentation:** Patients classically present with generalized lymphadenopathy. 
*   **Primary Site:** Mainly involves the [[lymph nodes]].

---

### Morphology and Microscopy

> [!warning] Diagram Alert
> Microscopic features of Peripheral T-cell Lymphoma showing diffusely effaced lymph node architecture, a pleomorphic mixture of variably sized malignant T-cells, interspersed reactive eosinophils and macrophages, and brisk neoangiogenesis

*   **Lymph Node Architecture:** Diffusely effaced normal architecture.
*   **Infiltration Pattern:** Paracortical or diffuse infiltration by neoplastic T-cells.
*   **Tumor Cells:**
    *   Composed of a pleomorphic mixture of variably sized malignant T cells (small, intermediate, or large).
    *   Cytoplasm can be sparse or abundant; it may appear clear, eosinophilic, or basophilic.
    *   Nuclei are vesicular or hyperchromatic with prominent nucleoli.
*   **Background / Reactive Infiltrate:** There is often a prominent infiltrate of reactive cells such as [[Neutrophil Structure and Function|eosinophils]] and [[macrophages]], which are likely attracted by tumor-derived cytokines.
*   **Vascularity:** Brisk neoangiogenesis (new blood vessel formation) may be frequently observed.

---

### Immunophenotype and Molecular Diagnosis

Accurate diagnosis relies heavily on the identification of specific surface antigens and molecular profiling to differentiate it from reactive processes and other lymphomas.

| Feature Category | Findings in PTCL, NOS |
| :--- | :--- |
| **Lineage Origin** | Derived from mature T cells. |
| **Positive Markers** | Express pan T-cell markers such as CD2, CD3, and CD5. |
| **Receptor Expression** | Express either αβ or γδ T-cell receptors (TCR). |
| **Subsets** | Some tumors express CD4 or CD8, indicating helper T-cell or cytotoxic T-cell origin, respectively. |
| **Negative Markers** | Lack Terminal deoxynucleotidyl transferase (TdT), which is a marker for immature T-cells and helps distinguish it from lymphoblastic lymphoma. |
| **Molecular Studies** | DNA analysis is utilized in difficult cases to confirm the presence of clonal T-cell receptor gene rearrangements to distinguish it from florid reactive proliferations. |

---

### Differential Diagnosis

Because PTCL, NOS is a diagnosis of exclusion, it must be differentiated from other specific T-cell lymphomas.

| Differential Diagnosis | Key Differentiating Immunophenotype / Features |
| :--- | :--- |
| **Angioimmunoblastic T-cell lymphoma** | CD4+ or mixed CD4/8, CD10+/-, BCL6+/-, CXCL13+, PD1+, hyperplasia of follicular dendritic cells (FDC), presence of EBV+CD20+ B blasts. |
| **Adult T cell leukaemia/lymphoma** | CD4+, CD25+, CD7-, CD30-/+, CD15-/+, FoxP3+/-. Associated with HTLV-1 infection. |

---

### Prognosis and Treatment

*   **Clinical Course:** Highly aggressive disease.
*   **Response to Therapy:** Shows poor response to standard therapy.

> **Mnemonic for PTCL, NOS: "POOR T-CELL"**
> **P**leomorphic mixture of cells
> **O**lder age group (5th-7th decade)
> **O**therwise Not Specified (Wastebasket diagnosis)
> **R**eactive cells present (Eosinophils, macrophages)
> **T**-cell markers positive (CD2, CD3, CD5)
> **C**lonal TCR rearrangements 
> **E**ffaced lymph node architecture
> **L**ymphadenopathy (Generalized)
> **L**acks TdT (Mature T cells, not immature)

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
