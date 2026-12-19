---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 117
---

### Chromosome 22q11.2 Deletion Syndrome

#### Overview and Nomenclature
Chromosome 22q11.2 deletion syndrome is a clinically heterogeneous genetic disorder caused by a small deletion on the long arm (q) of chromosome 22. Historically, varying clinical presentations of this deletion were recognized as separate conditions, most notably:
*   **[[DiGeorge syndrome]]**: Characterized predominantly by [[Acquired Immunodeficiency Syndrome|immunodeficiency]] and [[hypocalcemia]].
*   **Velocardiofacial syndrome**: Characterized predominantly by facial dysmorphology, cleft palate, and cardiac malformations.
It was only after cytogenetic advancements that these apparently unrelated syndromes were found to share the exact same chromosomal abnormality. 

#### Pathogenesis and Molecular Biology
The underlying defect is a microdeletion of the **22q11.2** chromosomal region. 
*   **Size of Deletion**: The deleted segment is relatively large (approximately 1.5 Mb) and includes 30 to 40 genes.
*   **Key Candidate Gene**: The **TBX1 gene** (a T-box transcription factor) is the most closely associated gene responsible for the phenotypic features of this syndrome. 
*   **Embryological Impact**: TBX1 is expressed in the pharyngeal mesenchyme and endodermal pouch. A mutation or deletion leads to the defective formation of the 3rd and 4th [[pharyngeal pouches]] and the 4th bronchial arch.
*   **Target Genes**: The targets of TBX1 include the **PAX9 gene**, which controls the embryological development of the palate, [[parathyroid glands]], and the [[thymus]]. 
*   **Variable Expressivity**: The clinical heterogeneity likely reflects the variable position and exact size of the deleted segment among different patients. 

#### Clinical Features
The clinical presentation is highly variable, ranging from severe congenital anomalies to milder, sometimes unrecognized, phenotypes.

| Organ System | Pathological Manifestations |
| :--- | :--- |
| **Immune System** | Thymic hypoplasia or aplasia leading to a profound T-cell abnormality and immunodeficiency. |
| **Endocrine System** | Parathyroid hypoplasia resulting in severe hypocalcemia (which can present as neonatal tetany or seizures). |
| **Cardiovascular System** | Congenital cardiac malformations, particularly conotruncal defects (e.g., [[Pathology/Jignotes/Heart/Tetralogy of Fallot\|Tetralogy of Fallot]], truncus arteriosus). *Note: Up to 30% of individuals presenting with isolated conotruncal cardiac defects possess a 22q11.2 deletion.* |
| **Craniofacial** | Cleft palate, cleft lip, [[micrognathia]] (small jaw), low-set ears, and an overall flat facial profile. |
| **Neuropsychiatric** | High risk for behavioral disorders, intellectual disability, and late-onset psychotic disorders (e.g., [[schizophrenia]]). |

#### Mnemonic
A highly effective way to remember the classic features of this syndrome is the mnemonic **CATCH 22**:
*   **C** – **Cleft lip** and/or **Cleft palate**
*   **A** – **Abnormal facies**
*   **T** – **Thymic hypoplasia** (leading to T-cell deficiency)
*   **C** – **Cardiac abnormalities** (especially conotruncal defects)
*   **H** – **Hypocalcemia** (secondary to parathyroid hypoplasia)
*   **22** – Microdeletion on **Chromosome 22q11.2**

#### Laboratory Diagnosis
While the diagnosis is highly suspected on clinical grounds based on the constellation of structural malformations, it requires specific genetic testing for confirmation:
*   **[[Fluorescence in situ hybridization]] (FISH)**: The definitive test to establish the diagnosis. It utilizes a highly specific fluorescent probe targeting the 22q11.2 region. The test will show a missing fluorescent signal on one of the chromosome 22 pairs, confirming the deletion. Approximately 90% of patients with classic DiGeorge syndrome and 80% with velocardiofacial syndrome test positive via FISH.

> [!warning] Diagram Alert
> Illustration of a metaphase and interphase FISH test result showing two normal control probes (green) on both copies of chromosome 22, but only one test probe (red) indicating the 22q11.2 deletion on the affected chromosome.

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
