---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 460
---

# Large Granular Lymphocytic Leukemia

*Please note: The provided sources only list Large Granular Lymphocytic Leukemia as a T-cell type within Chronic lymphoid leukemias. To fully address your query, the following comprehensive notes include information from outside of the given sources. You may want to independently verify this external information.*

### Large Granular Lymphocytic Leukemia (LGL)

Large Granular Lymphocytic Leukemia is a rare, chronic, and indolent clonal proliferation of cytotoxic T cells or [[natural killer cells]] (NK cells). It is characterized by the accumulation of large lymphocytes containing abundant cytoplasm and prominent azurophilic granules. 

#### Classification
According to the WHO classification, LGL proliferations are broadly divided into two major categories based on the cell of origin:
*   **T-cell Large Granular Lymphocytic Leukemia (T-LGL)**: Represents the majority (85%) of cases. It is an indolent clonal proliferation of mature cytotoxic T cells. 
*   **Chronic Lymphoproliferative Disorder of NK Cells (CLPD-NK)**: A rare, indolent clonal proliferation of natural killer cells.
*   *(Note: Aggressive NK-cell leukemia is a separate, highly aggressive entity often associated with Epstein-Barr Virus).*

#### Pathogenesis and Molecular Genetics
*   **Chronic Antigenic Stimulation**: The initial trigger is often thought to be a chronic viral infection or autoantigen that causes a polyclonal expansion of cytotoxic T cells.
*   **Genetic Mutations**: The acquisition of somatic mutations, most notably the **STAT3 mutation** (found in 30-40% of T-LGL cases), leads to apoptosis resistance.
*   **Apoptosis Evasion**: The neoplastic cells evade normal activation-induced cell death, leading to their gradual accumulation in the bone marrow, [[spleen]], and [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]].

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis of Large Granular Lymphocytic Leukemia from chronic antigenic stimulation to STAT3 mutation, apoptosis evasion, and clonal expansion

#### Clinical Presentation
Patients usually present in late adulthood (median age ~60 years). The clinical course is typically indolent.
*   **Cytopenias**: The hallmark of LGL.
    *   **[[Neutropenia]]**: The most common finding (often severe, <500/μL), predisposing patients to recurrent bacterial infections.
    *   **[[Definition and Classification of Anemia|Anemia]]**: Frequently presents as [[pure red cell aplasia]].
    *   **Thrombocytopenia**: Less common but can occur.
*   **Organomegaly**:
    *   Mild to moderate **splenomegaly** is common.
    *   Hepatomegaly may occur.
    *   **Lymphadenopathy** is notably rare or absent.
*   **Autoimmune Associations**: Strongly associated with autoimmune diseases, most classically **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]**. The triad of Rheumatoid arthritis, neutropenia, and splenomegaly resembles Felty syndrome (LGL is often considered in the differential or spectrum of Felty syndrome).

> **Mnemonic for Clinical Features of T-LGL:** **"FANS"**
> *   **F**elty-like syndrome (Rheumatoid arthritis)
> *   **A**nemia (Pure red cell aplasia)
> *   **N**eutropenia (Recurrent infections)
> *   **S**plenomegaly

#### Laboratory Diagnosis and Morphology
The diagnosis of Large Granular Lymphocytic Leukemia relies on peripheral blood morphology, bone marrow examination, and immunophenotyping.

**1. Peripheral Blood Smear**
*   **Large granular lymphocytes**: Increased numbers of LGLs (usually > 2,000/μL, though lower counts with clonality can be diagnostic).
*   **Cell Morphology**: Cells are large (15-18 μm) with abundant pale blue cytoplasm and coarse azurophilic granules. The nucleus is round to oval with mature, clumped chromatin.

**2. Bone Marrow Biopsy and Aspirate**
*   **Infiltration Pattern**: Typically shows a subtle, interstitial infiltrate of lymphoid cells.
*   **Reticulin stain**: May show mild to moderate [[myelofibrosis]].
*   **Erythroid precursors**: May be severely reduced if pure red cell aplasia is present.

**3. Immunophenotyping (Flow Cytometry)**
Flow cytometry is crucial to differentiate T-LGL from NK-LGL and reactive conditions.

| Feature | T-cell LGL Leukemia | Chronic Lymphoproliferative Disorder of NK Cells |
| :--- | :--- | :--- |
| **Lineage** | T-cell lineage | NK-cell lineage |
| **Surface CD3** | Positive | Negative |
| **CD8** | Positive (usually) | Negative or dimly positive |
| **CD16 / CD56**| CD16+, CD56- | CD16+, CD56+ |
| **CD57** | Positive | Negative or variably positive |
| **T-cell Receptor (TCR)** | Clonal rearrangement (TCR $\alpha\beta$+) | Germline (No rearrangement) |

#### Treatment and Prognosis
*   **Indolent Course**: Treatment is not always immediately required if cytopenias are mild and asymptomatic.
*   **Indications for Treatment**: Severe neutropenia with recurrent infections, symptomatic anemia, or autoimmune complications.
*   **Therapeutic Agents**: Low-dose immunosuppressants (e.g., [[Methotrexate]], [[Cyclophosphamide]], or [[Cyclosporine]]) are the mainstays of treatment to control cytopenias and autoimmune symptoms.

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
