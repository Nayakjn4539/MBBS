---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 451
---

# Burkitt Lymphoma

### Definition and Overview
Burkitt lymphoma is a highly aggressive B-cell neoplasm (a type of [[non-Hodgkin lymphoma]]) composed of intermediate-sized, monomorphic [[B lymphocytes]]. It is characterized by an extremely high proliferation rate, making it one of the fastest-growing human tumors. In the peripheral blood or bone marrow, its leukemic phase corresponds to the L3 morphology in the FAB classification of [[acute lymphoblastic leukemia]] (ALL).

### Etiology and Molecular Pathogenesis
The hallmark of Burkitt lymphoma is the dysregulation of the c-MYC gene (a proto-oncogene) which drives rapid cellular division and the [[Warburg effect]] (aerobic glycolysis).
*   **Chromosomal Translocations**: 
    *   **t(8;14)** (Most Common): Translocation of the c-MYC gene on chromosome 8 to the Ig heavy chain locus on chromosome 14.
    *   **Variant Translocations**: t(2;8) involving the Ig kappa light chain locus and t(8;22) involving the Ig lambda light chain locus.
*   **Role of Epstein-Barr Virus (EBV)**: [[Epstein-Barr virus]] acts as a significant co-factor in lymphomagenesis. The virus binds to the CD21 receptor on [[B cells]], establishing a latent infection that immortalizes the cells and promotes polyclonal proliferation, increasing the chance of acquiring the MYC translocation.

### Clinical Variants
Burkitt lymphoma manifests in three distinct clinical and epidemiological forms:

| Feature | Endemic (African) Variant | Sporadic (Non-endemic) Variant | Immunodeficiency-associated Variant |
| :--- | :--- | :--- | :--- |
| **Target Population** | Children and adolescents in endemic regions (Africa) | Children and young adults globally (e.g., North America) | Patients with [[HIV  AIDS\|HIV infection]] or immunosuppression |
| **EBV Association** | Almost 100% of cases | ~15% to 20% of cases | ~25% of cases |
| **Common Sites of Involvement** | Facial bones ([[mandible]], [[maxilla]]), presenting as a jaw mass | Abdominal organs (ileocecum, peritoneum, [[ovaries]]), retroperitoneum | [[Lymph nodes]], bone marrow |
| **Other Associations** | Highly associated with concurrent Plasmodium falciparum malaria | - | Severe depletion of CD4+ T cells |

### Morphological Features
**Gross Appearance**
*   Presents as rapidly enlarging, fleshy extranodal masses or nodal masses that diffusely efface the normal tissue architecture.

**Microscopic Appearance**
*   **Cellular Infiltrate**: Diffuse infiltration of monotonous, intermediate-sized [[lymphoid cells]]. 
*   **Cytological Details**: The cells possess round or oval nuclei, coarsely clumped chromatin, and multiple distinct nucleoli (usually 2 to 5).
*   **Cytoplasm**: Moderate amount of deeply basophilic cytoplasm containing multiple clear, lipid-filled vacuoles (which stain positive with Oil red O).
*   **Starry Sky Pattern**: The tumor exhibits a very high mitotic index and marked [[apoptosis]]. The abundant apoptotic cellular debris is phagocytosed by scattered, pale, benign tingible body macrophages. These clear macrophages (the "stars") stand out against the dark background of the densely packed basophilic tumor cells (the "sky").

> [!warning] Diagram Alert
> Microscopic view illustrating the classic "starry sky" appearance with pale tingible body macrophages interspersed within a dense, monotonous background of dark neoplastic B cells

### Immunophenotype and Tumor Markers
Flow cytometry and [[immunohistochemistry]] are essential for differentiating Burkitt lymphoma from other lymphomas.
*   **Positive Markers (+)**: 
    *   Pan B-cell markers: CD19, CD20, CD22
    *   Germinal center markers: CD10, BCL6
    *   Surface IgM with light chain restriction (kappa or lambda)
    *   Ki-67 proliferation index: Approaching 100% (reflecting extreme proliferative activity).
*   **Negative Markers (-)**: 
    *   BCL2 (This anti-apoptotic protein is almost always negative, which helps differentiate it from [[follicular lymphoma]]).
    *   Terminal deoxynucleotidyl transferase (TdT) is negative (differentiates from precursor lymphoblasts).

### Prognosis and Clinical Course
*   **Aggressiveness**: Without treatment, it is rapidly fatal.
*   **Treatment Response**: The high proliferative rate makes it highly susceptible to cell-cycle-dependent drugs. It is exceptionally chemosensitive and responds well to short-term, intensive [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].
*   **Complications**: Due to the rapid destruction of massive numbers of tumor cells during initial chemotherapy, patients are at very high risk for tumor lysis syndrome (characterized by [[Gout and Hyperuricemia|hyperuricemia]], [[hyperkalemia]], and [[hypocalcemia]], leading to [[acute renal failure]] and [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]]).

---
**Mnemonics to Remember Burkitt Lymphoma:**

*To remember the translocations and classic features, think of the "**8:14 B**urkitt **B**ite under the **S**tarry **S**ky":*
*   **8:14**: Classic translocation t(8;14)
*   **B**: **B**-cell neoplasm, **B**CL6 positive, **B**CL2 negative, e**B**v associated
*   **Bite**: Endemic variant commonly "bites" the jaw/mandible
*   **Starry Sky**: Classic histological appearance with tingible body macrophages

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
