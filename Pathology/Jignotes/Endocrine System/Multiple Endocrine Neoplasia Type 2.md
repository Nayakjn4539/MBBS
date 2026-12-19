---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 903
---

# Multiple Endocrine Neoplasia Type 2

### Multiple Endocrine Neoplasia Type 2 (MEN 2)

Multiple Endocrine Neoplasia (MEN) syndromes are a group of inherited disorders characterized by hyperplasias, adenomas, and carcinomas of multiple endocrine organs. MEN type 2 syndrome, historically known as Sipple's syndrome, presents with a specific and distinct combination of neuroendocrine tumors. 

#### Aetiology and Pathogenesis
*   **Genetic Inheritance:** Inherited as an autosomal dominant trait.
*   **Molecular Defect:** The underlying genetic abnormality in almost all cases is a point mutation in the RET gene. 
*   **Mechanism:** The RET proto-oncogene, located on chromosome 10, encodes a receptor tyrosine kinase. A gain-of-function mutation in this gene leads to constitutive activation of the receptor, promoting uncontrolled cellular proliferation and tumor development.

#### Classification and Clinicopathological Features
MEN type 2 syndrome is divided into two distinct clinical subtypes: MEN type 2A and MEN type 2B.

##### 1. MEN Type 2A
This is the most common variant of MEN 2 and is characterized by the classic triad of:
*   **[[Medullary carcinoma of thyroid]] (MTC):** A malignant tumor derived from the parafollicular C-cells of the thyroid. In the context of MEN 2, MTC typically occurs at a younger age (2nd-3rd decades) and is characteristically bilateral and multicentric. The tumor cells often secrete [[calcitonin]], which deposits as amyloid in the tumor stroma.
*   **[[Pathology/Jignotes/Endocrine System/Pheochromocytoma]]:** A catecholamine-secreting tumor of the chromaffin cells in the [[adrenal medulla]]. While sporadic pheochromocytomas follow the "rule of 10s" (10% bilateral), those associated with MEN 2 are frequently bilateral.
*   **[[Hyperparathyroidism]]:** Results from parathyroid hyperplasia or parathyroid adenoma.

*Subvariants of MEN 2A include:*
*   MEN 2A with familial medullary carcinoma of thyroid (FMTC).
*   MEN 2A with cutaneous lichen amyloidosis.
*   MEN 2A with Hirschsprung's disease.

##### 2. MEN Type 2B
This variant is more rare and clinically aggressive. It shares the thyroid and adrenal features of MEN 2A but differs in its extra-endocrine manifestations and lacks parathyroid involvement:
*   **Medullary carcinoma of thyroid:** Often more aggressive than in MEN 2A.
*   **Pheochromocytoma**.
*   **Mucosal neuromas:** Benign nerve tumors frequently presenting on the lips, tongue, and oral mucosa.
*   **Intestinal ganglioneuromatosis:** Can cause gastrointestinal motility issues.
*   **Marfanoid features:** Patients have a distinct physical appearance resembling Marfan syndrome (tall stature, long extremities, arachnodactyly), termed a marfanoid habitus.

#### Comparative Summary: MEN 2A vs. MEN 2B

| Clinical Feature | MEN 2A | MEN 2B |
| :--- | :--- | :--- |
| **Medullary carcinoma of thyroid** | Present | Present (more aggressive) |
| **Pheochromocytoma** | Present | Present |
| **Parathyroid hyperplasia / Hyperparathyroidism** | Present | Absent |
| **Mucosal neuromas & Intestinal ganglioneuromatosis** | Absent | Present |
| **Marfanoid habitus** | Absent | Present |
| **Underlying Mutation** | RET gene | RET gene |

> [!warning] Diagram Alert
> flowchart comparing the phenotypic manifestations and genetic defect of MEN 2A and MEN 2B

> **Mnemonic for MEN 2 Subtypes!**
> *   **MEN 2A = 2 P's and 1 M**: **P**heochromocytoma, **P**arathyroid hyperplasia, **M**edullary thyroid carcinoma.
> *   **MEN 2B = 1 P and 3 M's**: **P**heochromocytoma, **M**edullary thyroid carcinoma, **M**ucosal neuromas, **M**arfanoid habitus.

#### Clinical Management and Screening
Because the medullary carcinoma of thyroid in MEN 2 syndromes is highly aggressive and potentially fatal, early detection is critical. Family members of a diagnosed patient should undergo genetic testing for the RET mutation. If the mutation is detected in a carrier, a prophylactic thyroidectomy is strongly warranted to prevent the development of carcinoma.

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
