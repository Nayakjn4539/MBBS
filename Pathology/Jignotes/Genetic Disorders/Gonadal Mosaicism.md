---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 128
---

# Gonadal Mosaicism

**Definition and Classification**
*   Gonadal mosaicism is categorized as a genetic disorder that exhibits a non-Mendelian pattern of inheritance.
*   Although it is fundamentally caused by mutations in single genes, its transmission defies classic Mendelian rules. 
*   Clinically, it is often evaluated as a variant type of autosomal dominant inheritance where the trait appears unexpectedly in offspring.

**Pathogenesis and Mechanism**
*   **Mutation Origin**: The condition arises from a post-zygotic mutation that occurs during early embryonic development.
*   **Target Cells**: This specific mutation is localized and restricted to the germ cells (such as the sperm or ova).
*   **Parental Phenotype**: Because the somatic cells of the parent are completely normal and lack the mutation, the affected parent remains phenotypically normal and shows no clinical signs of the disease.
*   **Transmission**: The mutated germ cells can be successfully transmitted during reproduction, resulting in the clinical manifestation of the disease in the progeny. 

**Pedigree and Inheritance Characteristics**
When performing a pedigree analysis to determine the inheritance pattern of a disease, gonadal mosaicism must be actively considered and ruled out alongside other non-classic forms like [[mitochondrial inheritance]] and Y-linked inheritance.

| Feature | Classic Autosomal Dominant Inheritance | Gonadal Mosaicism |
| :--- | :--- | :--- |
| **Affected Parents** | Present (usually at least one parent is affected) | Absent (parents are phenotypically normal) |
| **Skip Generations** | Absent | Present (disease appears to skip a generation) |
| **Mutation Location** | Present in all somatic and germ cells | Post-zygotic mutation restricted only to germ cells |

*Note: Depending on the specific proportion of mutated germ cells, certain siblings may remain completely unaffected.*

> [!warning] Diagram Alert
> Pedigree chart comparing classic autosomal dominant transmission versus gonadal mosaicism, highlighting unaffected parents with affected offspring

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
