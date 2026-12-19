---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 178
---

# Di-George Syndrome

### Aetiopathogenesis and Genetics
Di-George syndrome, also frequently referred to as velocardiofacial syndrome, is a primary immunodeficiency disorder caused by a localized genetic defect.
*   **Genetic Locus:** The condition is characterized by a microdeletion of chromosome 22q11.2. This large deleted region encompasses approximately 1.5 Megabases (Mb) and involves 30 to 40 genes. 
*   **Mutated Gene:** The most critical gene implicated in the phenotypic features is the **TBX1 gene**, which encodes a T-box transcription factor.
*   **Molecular Targets:** The TBX1 gene regulates targets such as PAX9, which controls the developmental organogenesis of the palate, [[parathyroid glands]], and [[thymus]].
*   **Embryological Defect:** The primary developmental failure lies in the defective embryologic development of the **third pharyngeal pouch** and **fourth pharyngeal pouch**. 

> [!warning] Diagram Alert
> A flowchart illustrating the embryological derivatives of the 3rd and 4th pharyngeal pouches and their subsequent failure leading to thymic and parathyroid hypoplasia in Di-George syndrome

### Clinical Features and Mnemonic
The clinical presentation is highly heterogeneous, presenting with varying degrees of [[Acquired Immunodeficiency Syndrome|immunodeficiency]] and structural dysmorphology. 

To easily remember the classic triad and associated symptoms, utilize the widely accepted **CATCH 22** mnemonic:

| Mnemonic Letter | Clinical Manifestation | Pathological Basis |
| :--- | :--- | :--- |
| **C** | **Cleft palate** / **Cleft lip** | Defective development of pharyngeal mesenchyme. |
| **A** | **Abnormal facies** | Micrognathia, low-set ears, short philtrum, and prominent nose. |
| **T** | **Thymic hypoplasia** | Defective 3rd and 4th pharyngeal pouches result in the absence or underdevelopment of the thymus, leading to a profound **T cell defect** and recurrent infections. |
| **C** | **Cardiac defects** | Conotruncal cardiac defects, most classically presenting as **[[Pathology/Jignotes/Heart/Tetralogy of Fallot\|Tetralogy of Fallot]]**. |
| **H** | **[[Hypocalcemia]]** | Agenesis or hypoplasia of the **parathyroid glands** results in deficient [[parathyroid hormone]], causing symptomatic hypocalcemia (e.g., tetany or [[seizures]]). |
| **22** | **Chromosome 22q11.2** | The specific genetic locus of the microdeletion. |

### Immunological Profile
Because of the underlying thymic hypoplasia or aplasia, the patient suffers from impaired cell-mediated immunity.
*   **[[T lymphocytes]]**: Markedly reduced in number and function, leading to a high susceptibility to viral, fungal, and intracellular bacterial infections.
*   **[[B lymphocytes]]**: Usually normal in number, but humoral immunity may be secondarily impaired due to the lack of helper T-cell signals required for B-cell activation and class switching.

### Laboratory Diagnosis
*   **Genetic Testing:** The diagnostic gold standard is **[[Fluorescence in situ hybridization]]** (**FISH**) targeted at the chromosome 22q11.2 region to detect the microdeletion. 
*   **Immunological Evaluation:** Flow cytometry reveals a severe reduction in circulating CD3+ T cells, CD4+ T cells, and CD8+ T cells.
*   **Biochemical Evaluation:** Serum levels will demonstrate marked **hypocalcemia** secondary to low or absent levels of parathyroid hormone.
*   **Radiological Findings:** A chest X-ray typically reveals an **absent thymic shadow** in the superior mediastinum.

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
