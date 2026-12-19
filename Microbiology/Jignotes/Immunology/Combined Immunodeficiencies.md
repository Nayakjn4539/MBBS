---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 396
---
# Combined Immunodeficiencies

Combined immunodeficiencies are severe immunological disorders characterized by simultaneous defects in both [[T-lymphocytes]] (mediating cellular immunity) and [[B-lymphocytes]] (mediating humoral immunity). Because both arms of the adaptive immune system are compromised, affected individuals are highly susceptible to a wide variety of severe and recurrent infections caused by bacteria, viruses, fungi, and parasites.

### Classification of Combined Immunodeficiencies

Based on genetic defects and clinical presentations, combined immunodeficiencies are broadly classified into the following major syndromes:

#### 1. Severe Combined Immunodeficiency (SCID)
[[Severe combined immunodeficiency]] is the most extreme form of [[Acquired Immunodeficiency Syndrome|immunodeficiency]], characterized by a near-complete absence of functional T and B cells. It is a pediatric emergency.

*   **X-linked SCID:** This is the most common form of SCID. It is caused by a mutation in the IL2R gene (interleukin-2 receptor gamma chain). This defect prevents the proper signaling of multiple cytokines required for lymphocyte development.
*   **Autosomal Recessive SCID:** This form is most commonly caused by a mutation in the ADA gene, leading to [[adenosine deaminase deficiency]] (ADA deficiency). The lack of this enzyme causes a buildup of toxic metabolites that destroy developing lymphocytes.
*   **Cytokine Receptor Mutation:** Other specific receptor mutations can also cause SCID variants, stunting cellular communication within the immune system.

> [!warning] Diagram Alert
> flowchart showing the genetic classification and developmental arrest pathways of t and b cells in severe combined immunodeficiency

#### 2. Wiskott-Aldrich Syndrome
*   **Inheritance Pattern:** X-linked disorder.
*   **Genetic Defect:** Caused by a mutation in the WAS gene, which results in an absence of the WASP protein (Wiskott-Aldrich Syndrome Protein).
*   **Pathogenesis:** The lack of WASP protein disrupts actin cytoskeleton reorganization in [[Functions of Blood|white blood cells]] and [[platelets]], leading to impaired immune cell function and combined B and T cell defects.

#### 3. Ataxia Telangiectasia
*   **Inheritance Pattern:** Autosomal recessive disorder.
*   **Genetic Defect:** Caused by a mutation in the ATM gene.
*   **Pathogenesis:** The ATM gene is crucial for detecting and responding to DNA damage. A mutation leads to a profound DNA repair defect. This results in multisystem involvement, including combined immune deficiency, neurological decline (ataxia), and vascular anomalies (telangiectasia).

#### 4. Nezelof Syndrome
*   **Characteristics:** An autosomal recessive condition characterized by profound cellular immunodeficiency combined with variable humoral defects. It is often considered a variant of SCID but typically presents with normal or elevated levels of certain, albeit non-functional, immunoglobulins.

---

### Summary of Combined Immunodeficiency Disorders

| Disease Entity | Inheritance Pattern | Defective Gene / Mechanism |
| :--- | :--- | :--- |
| **Severe combined immunodeficiency (X-linked)** | X-linked | IL2R gene mutation |
| **Severe combined immunodeficiency (Autosomal Recessive)** | Autosomal Recessive | ADA gene mutation leading to adenosine deaminase deficiency |
| **[[Wiskott-Aldrich syndrome]]** | X-linked | WAS gene mutation resulting in absent WASP protein |
| **[[Ataxia telangiectasia]]** | Autosomal Recessive | ATM gene mutation leading to a DNA repair defect |
| **Nezelof syndrome** | Autosomal Recessive | Variable combined T and B cell defect |

---

### Helpful Mnemonics

**Mnemonic to remember the major Combined Immunodeficiencies:**
***"SWAN"***
*   **S** - Severe combined immunodeficiency (SCID)
*   **W** - Wiskott-Aldrich syndrome
*   **A** - Ataxia telangiectasia
*   **N** - Nezelof syndrome

**Mnemonic to remember the features of Wiskott-Aldrich Syndrome:**
***"WATER"***
*   **W** - Wiskott-Aldrich syndrome / WAS gene / WASP protein
*   **A** - Abnormal immune system (Combined immunodeficiency)
*   **T** - Thrombocytopenia (low platelets)
*   **E** - Eczema
*   **R** - Recurrent infections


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
