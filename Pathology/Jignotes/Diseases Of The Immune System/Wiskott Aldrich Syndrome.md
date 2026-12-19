---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 183
---

# Wiskott Aldrich Syndrome

### Wiskott-Aldrich Syndrome

Wiskott-Aldrich Syndrome (WAS) is a rare, complex primary immunodeficiency disorder characterized by a classic clinical triad of [[Drug Induced Thrombocytopenia|thrombocytopenia]], [[Acute Eczematous Dermatitis|eczema]] (atopic dermatitis), and a marked susceptibility to recurrent infections. It primarily involves combined defects in both [[cellular immunity]] and [[humoral immunity]].

#### Genetics and Etiology
*   **Inheritance Pattern:** It is an **X-linked recessive disorder**, predominantly affecting males.
*   **Genetic Defect:** It is caused by mutations in the WASP gene (Wiskott-Aldrich Syndrome Protein) located on the short arm of the X chromosome at Xp11.23. 
*   **Protein Function:** The WASP belongs to a family of proteins that link membrane receptors (such as antigen receptors) to cytoskeletal elements. This cytoskeletal linkage is crucial for cell migration, signal transduction, and normal functioning of [[lymphocytes]] and [[platelets]].

#### Pathogenesis
> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Wiskott-Aldrich Syndrome from WASP gene mutation to cytoskeletal defects and subsequent combined immunodeficiency

*   **Defective Cytoskeleton:** The mutated WASP gene leads to reduced or absent levels of functional WASP, disrupting actin cytoskeleton-dependent responses in [[Functions of Blood|leukocytes]] and megakaryocytes.
*   **Progressive Immune Depletion:** While the [[thymus]] is morphologically normal early in the disease, there is a progressive, age-related depletion of [[T lymphocytes]] in the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]] and the paracortical areas (T-cell zones) of the [[lymph nodes]].
*   **Humoral Defect:** Patients exhibit an inability to synthesize [[antibodies]] against polysaccharide antigens and mount a poor immune response to protein antigens, increasing their susceptibility to encapsulated pyogenic organisms.

#### Clinical Features
The clinical presentation usually begins in infancy and includes:
*   **Bleeding Diathesis:** Due to severe thrombocytopenia, patients present with petechiae, [[Hemorrhagic Disorders|purpura]], and easy bleeding.
*   **Skin Manifestations:** Severe, treatment-resistant eczema (atopic dermatitis).
*   **Recurrent Infections:** Increased vulnerability to pyogenic infections and [[AIDS#Opportunistic Infections|opportunistic infections]] due to the combined immunodeficiency.
*   **Increased Malignancy Risk:** Patients are highly prone to developing [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]].

> **Mnemonic for Wiskott-Aldrich Syndrome**
> Remember the word **WAITER** to recall the key features of the disease:
> *   **W** – Wiskott-Aldrich Syndrome / WASP gene defect
> *   **A** – Aldrich
> *   **I** – [[Acquired Immunodeficiency Syndrome|Immunodeficiency]]
> *   **T** – Thrombocytopenia / T cell deficiency
> *   **E** – Eczema
> *   **R** – Recurrent infections

#### Laboratory Findings
The diagnosis of Wiskott-Aldrich Syndrome relies on distinct hematological and immunological profiles:

| Test Parameter | Typical Finding in WAS |
| :--- | :--- |
| **Platelet Count** | Decreased (thrombocytopenia) |
| **Platelet Morphology** | Abnormally small platelets |
| **[[IgM]] Levels** | Low |
| **[[IgG]] Levels** | Usually normal |
| **[[IgA]] and [[IgE]] Levels** | Often elevated |
| **Antibody Response** | Poor to polysaccharide antigens and protein antigens |
| **T lymphocytes** | Progressive reduction in number (depletion in blood and lymph nodes) |
| **Genetic Testing** | Mutations detected in the WASP gene at Xp11.23 |

#### Treatment
*   **Curative Therapy:** The only definitive treatment and potential cure for Wiskott-Aldrich Syndrome is hematopoietic stem cell transplantation (HSC transplantation).
*   **Supportive Care:** Management of eczema, prompt treatment of infections with antibiotics, and transfusions for severe bleeding episodes.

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
