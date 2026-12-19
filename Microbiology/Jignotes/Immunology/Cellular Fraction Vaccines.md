---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 411
---

# Cellular Fraction Vaccines

**Definition and Overview**
*   **Cellular fraction vaccines** (also known as **microbial extract vaccines**) are immunobiological preparations that utilize specific, extracted components of a pathogenic microorganism rather than the entire (live or killed) organism.
*   These fractions are typically **antigen molecules** (often located on the surface of the microorganism) that are responsible for the organism's immunogenicity. 
*   By using only the extracted cellular fractions, the vaccine can successfully stimulate the **immune system** to produce a protective **[[Antibody]]** response while minimizing the adverse reactions and reactogenicity often associated with whole-cell vaccines.

**Characteristics and Limitations**
*   **Specificity:** The efficacy of these vaccines depends heavily on the specific antigens included. If the extracted antigen is conserved across all strains of a pathogen, the vaccine provides broad protection against all strains. 
*   **Strain Variation and Multivalency:** For some pathogens, the protective antibody is produced against a highly specific **capsular polysaccharide** (with many distinct types existing in nature). Immunity to one polysaccharide type does not confer cross-immunity to others. Therefore, multivalent vaccines (containing multiple extracted fractions) must be formulated to cover the most common pathogenic strains.

**Examples of Cellular Fraction Vaccines**
Vaccines in this category are most commonly prepared from the **capsular polysaccharide antigens** of specific bacteria:
*   **[[Pneumococcal vaccine]]**: Extracted from the capsule of *Streptococcus pneumoniae*. Because there are more than 80 distinct capsular serotypes, the standard adult polysaccharide vaccine is composed of 23 different polysaccharides representing the most common disease-causing pneumococci.
*   **[[Meningococcal vaccine]]**: Prepared from the capsular polysaccharides of *[[Neisseria meningitidis]]*.
*   **Haemophilus influenzae type b vaccine** (**Hib vaccine**): Extracted from the capsular polysaccharide of *[[Haemophilus influenzae]]* type b.

**Related Vaccine Approaches**
*   **Conjugate vaccines**: Pure polysaccharide cellular fractions often induce a T-cell-independent immune response, which is characterized by low antibody titers and is generally ineffective in children under 2 years of age. To enhance immunogenicity, these extracted polysaccharide fractions are covalently linked (conjugated) to a highly immunogenic carrier protein (e.g., **diphtheria toxoid** or **tetanus toxoid**). This creates a robust, T-cell-dependent immune response even in young infants.
*   **[[Subunit vaccines]]**: Similar in principle to cellular fractions, but often applied to viral pathogens where only a specific subviral component is necessary to initiate immunity. These can be extracted directly or synthetically created using **[[recombinant DNA technology]]**. 
    *   *Example:* **[[Hepatitis B vaccine]]**, which uses the **[[Viral Hepatitis B and C\|Hepatitis B surface antigen]]** (**[[Hepatitis B|HBsAg]]**) whose gene is inserted into baker's yeast for mass production.
*   **Acellular vaccines**: Specific extracted cellular fractions of bacteria used to replace whole-cell vaccine preparations to reduce side effects.
    *   *Example:* **[[Bordetella Pertussis|Acellular pertussis vaccine]]**, which contains extracted components like **filamentous hemagglutinin**, **pertactin**, and **pertussis toxoid** rather than the whole *Bordetella pertussis* organism.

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
