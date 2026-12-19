---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 394
---


# Humoral Immunodeficiency (B-Cell Defects)

Humoral immunodeficiencies are conditions characterized by impaired antibody production due to qualitative or quantitative defects in [[B lymphocytes]] (or [[B cells]]). These disorders can be primary (congenital) or secondary (acquired) and lead to an increased vulnerability to specific types of infections.

## General Characteristics

*   **Immune Defect:** Impairment of antibody-mediated immunity (AMI) due to failure in B cell development, maturation, or function.
*   **Clinical Presentation:** Patients typically present with recurrent sinopulmonary infections (e.g., sinusitis, pneumonia).
*   **Pathogen Susceptibility:**
    *   **Bacteria:** High susceptibility to extracellular and encapsulated pyogenic bacteria, such as *Streptococcus* species, *Staphylococcus* species, and *[[Haemophilus influenzae]]*.
    *   **Viruses:** Susceptibility to chronic intestinal and respiratory viral infections, notably causing **Enterovirus encephalitis**.
    *   **Parasites:** Increased risk of severe giardiasis (*[[Giardia lamblia]]*).

## Primary Humoral Immunodeficiencies

Primary immunodeficiencies result from intrinsic genetic abnormalities in the development of the immune system. The major types of B cell defects include:

### 1. Bruton's Disease (X-linked Agammaglobulinemia)
*   **Genetics:** It is an X-linked recessive disorder caused by a mutation in the **BTK gene**.
*   **Pathogenesis:** The mutation leads to **Bruton's tyrosine kinase deficiency**. This enzyme is crucial for B cell development. Its absence arrests the maturation of pre-B cells into mature B cells in the bone marrow.
*   **Result:** Mature B cells are completely absent, leading to a profound lack of all classes of [[immunoglobulins]] (agammaglobulinemia) in the serum.

### 2. Common Variable Immunodeficiency (CVID)
*   A heterogeneous group of disorders characterized by profound hypogammaglobulinemia, defective specific antibody responses to pathogens, and an increased susceptibility to recurrent infections.

### 3. Selective Immunoglobulin Deficiencies
*   Characterized by a significant deficiency of one or more specific immunoglobulin classes, while other isotypes remain at normal levels.
*   **[[Isolated IgA deficiency]]** is the classic and most common example of this group, leading to weakened mucosal immunity.

### 4. Hyper-IgM Syndrome
*   Characterized by normal or elevated levels of **[[IgM]]** but significantly deficient levels of **[[IgG]]**, **[[IgA]]**, and **[[IgE]]**. 
*   **Mechanism:** It results from a defect in the class-switching recombination process of B cells, preventing them from switching the production of IgM to other antibody classes.

### 5. Transient Hypogammaglobulinemia of Infancy
*   An exaggerated, temporary delay in the infant's ability to produce their own immunoglobulins (particularly IgG). It occurs after the natural physiological decline of maternally transferred antibodies around 3-6 months of age.

### 6. Transcobalamin II Deficiency
*   A rare autosomal recessive metabolic disorder that impairs the cellular transport of vitamin B12. Alongside severe megaloblastic anemia and neurological manifestations, it can present with profound hypogammaglobulinemia and impaired B cell function.

### Summary Table of Primary Humoral Immunodeficiencies

| Disorder | Defect / Distinctive Feature |
| :--- | :--- |
| **Bruton's disease** | Mutation in BTK gene leading to absence of B cells and pan-hypogammaglobulinemia. |
| **[[Common variable immunodeficiency]]** | Defective antibody response and hypogammaglobulinemia later in life. |
| **Isolated IgA deficiency** | Lack of IgA with normal levels of other immunoglobulins. |
| **[[Hyper-IgM syndrome]]** | Defective isotype switching; high IgM, low IgG/IgA/IgE. |
| **[[Transient hypogamma-globulinemia of Infancy#Transient Hypogammaglobulinemia of Infancy\|Transient hypogammaglobulinemia of infancy]]** | Prolonged physiological nadir of IgG in young infants. |

## Secondary Humoral Immunodeficiencies

Secondary (acquired) immunodeficiencies are much more common than primary ones. They arise as a consequence of other underlying processes that affect the normal functioning of the mature immune system, resulting in the **depression of humoral immune responses**. 

Causes include:
*   Consequences of other diseases (e.g., malignancies like multiple myeloma or chronic lymphocytic leukemia).
*   Protein-calorie malnutrition.
*   Immunosuppressive drugs and irradiation.
*   Protein loss (e.g., nephrotic syndrome leading to loss of immunoglobulins in urine).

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
