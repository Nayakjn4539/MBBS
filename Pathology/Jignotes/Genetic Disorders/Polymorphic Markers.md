---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 133
---

# Polymorphic Markers

### Polymorphic Markers in Genetic Disorders

#### Concept of Polymorphic Markers
Polymorphic markers are naturally occurring, variable DNA sequences distributed throughout the human genome. They are highly variable (polymorphic) among different individuals in a population. Because these markers have multiple alleles, they can be utilized in [[molecular diagnostics]] to track the inheritance of specific chromosomal segments within families. 

Common types of polymorphic markers include:
*   **Microsatellite markers**: Short, tandemly repeated sequences (e.g., CA repeats) that vary in length among individuals. 
*   **Single nucleotide polymorphisms (SNPs)**: Variations at a single base pair level, which can be analyzed using SNP arrays to determine genotypes and detect chromosomal deletions or amplifications.

#### Role in Molecular Diagnosis (Linkage Analysis)
Clinical detection of disease-specific mutations is typically done by direct sequencing, but this is only possible if the precise mutant gene is known and identified. When the exact nature of the genetic aberration is unknown, or if direct testing is technically challenging or unfeasible, diagnostic laboratories take advantage of **genetic linkage**.

**Mechanism of Linkage:**
1.  In humans, two DNA loci located very close to each other (e.g., 100,000 base pairs apart) on the same chromosome are almost certain to cosegregate (be inherited together) during [[meiosis]].
2.  This happens because the probability of a crossover (recombination) event occurring exactly between these two tightly linked loci is extremely low.
3.  Consequently, these closely situated loci travel together through family pedigrees.
4.  If a disease-causing mutation is tightly linked to a specific allele of a nearby polymorphic marker in a family, laboratories can track the inheritance of the marker as a surrogate to infer the inheritance of the mutant gene.

**Classic Example:**
*   **Disease:** [[Autosomal dominant polycystic kidney disease]] (PKD).
*   **Marker:** Variable number of CA repeats located near the PKD gene.
*   **Process:** If a family pedigree shows that affected members constantly inherit "Allele C" (a specific length of the CA repeat) alongside the disease, testing the progeny for Allele C via [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] ([[PCR]]) can predict whether they have inherited the PKD-causing mutation.

> [!warning] Diagram Alert
> pedigree chart and gel electrophoresis showing linkage of a polymorphic marker like CA repeats to a disease gene such as polycystic kidney disease

#### Clinical Applications of Polymorphic Markers
Because microsatellite markers are scattered across the genome and show a high degree of polymorphism, they are ideal for differentiating between individuals and tracking cell origins. 

*   **Paternity testing:** PCR amplification of informative microsatellite markers can easily establish biological relatedness.
*   **Forensic medicine:** PCR-based polymorphic testing can be performed on highly degraded biological samples, making it central to forensic identifications.
*   **Transplantation & Chimerism:** Following an allogeneic hematopoietic stem cell transplant, polymorphic markers are utilized to quantify chimerism (the ratio of donor-specific versus host-specific microsatellite markers in the patient’s blood cells) to evaluate engraftment success.
*   **Cancer genetics:** To differentiate individuals and determine sample identity, or to map loss of heterozygosity via SNP cytogenomic arrays.

#### Direct Mutation Testing vs. Polymorphic Marker Linkage
| Feature | Direct Mutation Testing | Polymorphic Marker Linkage |
| :--- | :--- | :--- |
| **Target of Analysis** | The specific pathogenic mutation itself. | A nearby marker locus (surrogate). |
| **Gene Knowledge Required** | Must know the exact gene and sequence. | Gene identity/exact mutation can be unknown. |
| **Family Testing Requirement** | Often tests the proband alone. | Requires family pedigree testing to establish the linked allele. |

**Mnemonic to remember the uses of Polymorphic Markers:**
**P FACT**
*   **P**aternity testing
*   **F**orensics
*   **A**llogeneic transplant monitoring (Chimerism)
*   **C**ancer genetics
*   **T**racking unknown genetic mutations (Genetic linkage)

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
