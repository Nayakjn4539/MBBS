---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 176
---

# Autosomal Recessive SCID

# Autosomal Recessive Severe Combined Immunodeficiency (SCID)

[[Severe combined immunodeficiency]] (SCID) represents a constellation of genetically distinct syndromes characterized by profound defects in both [[humoral immunity]] and [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]]. The autosomal recessive variant of SCID is most classically caused by a deficiency in the enzyme adenosine deaminase.

### Genetics and Pathogenesis
*   **Genetic Defect:** The most common cause of Autosomal Recessive SCID is an inherited mutation leading to adenosine deaminase (ADA) deficiency.
*   **Enzyme Function:** Normally, the ADA enzyme is required to deaminate [[adenosine]] and deoxyadenosine so they can be excreted as waste products.
*   **Mechanism of Toxicity:**
    *   Absence of this enzyme leads to an intracellular accumulation of adenosine and deoxyadenosine.
    *   These accumulated metabolites are extremely toxic to rapidly dividing [[lymphocytes]].
    *   The toxicity leads to a severe developmental block and a combined failure of [[T lymphocytes]], [[B lymphocytes]], and [[natural killer cells]] (NK cells).

> [!warning] Diagram Alert
> Flowchart demonstrating the metabolic pathway of adenosine deaminase, showing the block in ADA deficiency and the subsequent accumulation of toxic deoxyadenosine leading to lymphocyte apoptosis.

### Clinical Features
Affected infants typically present very early in life with life-threatening complications.
*   **Infections:** Extreme susceptibility to recurrent, severe [[AIDS#Opportunistic Infections|opportunistic infections]] by a wide range of pathogens. Common causative organisms include:
    *   *Fungal:* [[Candida albicans]] (causing severe [[Candidiasis-Oral|oral candidiasis]] or thrush, and extensive diaper rash), [[HIV  AIDS|Pneumocystis jirovecii]].
    *   *Viral:* [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV), [[HSV Infection|varicella]].
    *   *Bacterial:* [[Pseudomonas Aeruginosa|Pseudomonas]] species and other common bacterial pathogens.
*   **Systemic Manifestations:**
    *   [[Failure to thrive]].
    *   Without definitive treatment, death typically occurs within the first year of life.

### Laboratory Findings and Morphology
*   **Peripheral Blood:** Profound [[lymphopenia]] due to the toxic depletion of T, B, and NK cells.
*   **Thymus:** Severe thymic hypoplasia or thymic alymphoplasia due to the lack of lymphoid stem cells. 
*   **Peripheral Lymphoid Tissue:** Lymphoid tissues such as the bone marrow and peripheral nodes demonstrate a marked depletion of functional lymphocytes and [[immunoglobulins]].

### Differential Diagnosis: Types of SCID

| Feature | Autosomal Recessive SCID | X-Linked SCID |
| :--- | :--- | :--- |
| **Inheritance** | Autosomal recessive | X-linked recessive |
| **Primary Gene Defect** | ADA gene (Adenosine deaminase) | Mutation in the common gamma chain of [[cytokine receptors]] |
| **Pathogenesis** | Toxic metabolite accumulation | Defective cytokine signaling necessary for proliferation and maturation |
| **Affected Cell Lines** | T-cell, B-cell, and NK-cell depletion | T-cell and NK-cell defect (B-cells often present but non-functional) |

### Treatment and Management
*   **Curative Therapy:** [[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT) to replace the defective immune system with functional donor stem cells.
*   **Medical Therapy:** Administration of the missing enzyme via [[Lysosomal storage disorders|enzyme replacement therapy]].
*   **Emerging Therapy:** Somatic cell gene therapy involving the introduction of a normal ADA gene into T-cell precursors.

### Mnemonic
To remember the core features of SCID, use **SCID**:
*   **S** - **S**evere infections (bacterial, viral, fungal)
*   **C** - **C**andidiasis (prominent oral thrush and diaper rash)
*   **I** - **I**mmunodeficiency (Defect in both cell-mediated and humoral immunity)
*   **D** - **D**eath within 1st year without transplant / **D**eoxyadenosine toxicity (in AR type)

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
