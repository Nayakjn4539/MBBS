---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 175
---

# X-Linked SCID

### [[Severe Combined Immunodeficiency]] (SCID): X-Linked Form

**Severe Combined Immunodeficiency (SCID)** represents a constellation of genetically distinct syndromes characterized by profound and life-threatening defects in both [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] and [[humoral immunity]]. The most common variant is the **X-linked recessive** form.

#### Genetics and Etiology
*   **Inheritance Pattern**: X-linked recessive (predominantly affects males).
*   **Genetic Defect**: Caused by a mutation in the gene encoding the **common gamma chain ($\gamma$c)** of [[cytokine receptors]].
*   **Pathophysiologic Impact**: The common gamma chain is essential for the function of several interleukin receptors. A defect in this chain severely impairs cytokine receptor signaling, which is absolutely necessary for the proliferation, maturation, and survival of [[T lymphocytes]] and [[B lymphocytes]].

> [!warning] Diagram Alert
> Flowchart showing the developmental block in lymphocyte maturation at the Pro-T cell and Pro-B cell stages due to defective cytokine receptor signaling in X-Linked SCID

#### Pathogenesis
1.  **Block in Maturation**: The lack of functional cytokine signaling halts lymphocyte development at the Pro-T cell stage.
2.  **T-Cell Depletion**: This leads to a complete absence or marked reduction in mature [[T cells]], destroying cell-mediated immunity.
3.  **B-Cell Impairment**: Although [[B cells]] may be present in normal numbers in some variants, they cannot function properly without T-cell help, leading to secondary impairment of humoral immunity (lack of [[Immunoglobulins|immunoglobulin]] synthesis).

#### Clinical Manifestations
Infants with X-linked SCID appear normal at birth but develop severe, recurrent infections within the first few months of life as maternal IgG antibodies wane.

*   **Classic Presentations**:
    *   Extensive and severe diaper rash.
    *   Prominent [[Candidiasis-Oral|oral candidiasis]] (thrush).
    *   [[Failure to thrive]] and severe weight loss.
*   **Unique Dermatologic Finding**: A morbilliform rash may appear shortly after birth. This occurs because functional maternal T cells cross the placenta during pregnancy and mount an immune attack against the immunodeficient fetus, causing maternal-fetal **[[Hematopoetic Stem cell Transplantation|Graft-versus-host disease]] (GVHD)**.
*   **Opportunistic Infections**: Patients exhibit an extreme vulnerability to a wide range of pathogens:
    *   **Fungal**: *[[Candida albicans]]*, *[[HIV  AIDS|Pneumocystis jirovecii]]*
    *   **Viral**: *[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]* (CMV), *[[Varicella-zoster virus]]*
    *   **Bacterial**: *[[Pseudomonas Aeruginosa|Pseudomonas]]* species and diverse pyogenic bacteria
    *   **Protozoal**: Severe gastrointestinal and systemic infections

#### Diagnosis and Laboratory Findings
*   **Lymphocyte Count**: Profound [[lymphopenia]] (especially lacking T cells).
*   **Immunoglobulins**: Hypogammaglobulinemia (low levels of IgG, IgA, and IgM).
*   **Thymus**: Markedly hypoplastic or absent thymus gland shadow on chest X-ray. 
*   **Lymphoid Tissue**: Poorly developed [[lymph nodes]] and tonsils (lack of germinal centers and T-cell zones).

#### Differential Etiologies of SCID
While X-linked SCID is the most common, it is highly testable to differentiate it from other forms of SCID:

| Feature | X-Linked SCID | ADA Deficiency SCID | MHC Class II Deficiency |
| :--- | :--- | :--- | :--- |
| **Inheritance** | X-linked recessive | [[Autosomal recessive]] | Autosomal recessive |
| **Pathologic Defect** | Mutation in common gamma chain of cytokine receptors | Deficiency of [[Adenosine Deaminase Deficiency\|Adenosine deaminase]] enzyme | Lack of MHC class II expression |
| **Mechanism** | Defective cytokine signaling blocks lymphocyte maturation | Buildup of deoxyadenosine is toxic to lymphocytes | Failure of CD4+ helper T cell activation |

#### Treatment and Prognosis
*   **Sterile isolation**: Patients must be kept in strict germ-free environments (classically known as the "bubble baby" syndrome).
*   **[[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT)**: The definitive and curative treatment. It replaces the defective hematopoietic stem cells with healthy donor cells.
*   **[[Gene therapy and application of genetics in medicine|Gene therapy]]**: Currently being evaluated and utilized in clinical trials for replacing the defective $\gamma$c gene in precursor cells.
*   **Prognosis**: Without successful stem cell transplantation, the disease is uniformly fatal within the first year of life.

***

**Mnemonic to remember SCID clinical features:**
**SCID**
**S** – **S**evere opportunistic infections (*Pneumocystis*, *Cytomegalovirus*)
**C** – **C**andidiasis (Oral thrush / Diaper rash)
**I** – **I**solation required ("bubble boy")
**D** – **D**eath by 1 year if untreated (requires Hematopoietic stem cell transplantation)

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
