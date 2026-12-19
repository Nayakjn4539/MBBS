---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 757
---

# Autosomal Dominant

### Basic Principles of Autosomal Dominant Inheritance

Autosomal dominant inheritance is a pattern of genetic transmission characterized by the phenotypic expression of a disease or trait even if only one allele at a specific genetic locus is abnormal. The disease manifests in the heterozygous state. 

> [!warning] Diagram Alert
> A pedigree chart demonstrating vertical transmission typical of an autosomal dominant trait, showing affected individuals in every generation, with an affected parent transmitting the trait to approximately 50% of their male and female offspring

*   **Gender Distribution:** Both males and females are affected in equal proportion and are equally likely to transmit the mutant gene to their offspring.
*   **Transmission Pattern:** The trait can usually be traced through many generations in a family tree, a phenomenon classically referred to as vertical transmission.
*   **Parental Involvement:** Usually, at least one of the parents of an affected individual is also affected. An exception to this rule is the occurrence of a new mutation (de novo mutation).
*   **Genetic Risk:** If an affected heterozygous parent (Dd) mates with a normal spouse (dd), there is a **50% chance** (1 in 2 probability) that each child will inherit the mutant allele and express the disease.

### Key Genetic Concepts Modifying Autosomal Dominant Traits

Several genetic phenomena can alter the classical presentation or expected pedigree of an autosomal dominant disorder:

1.  **Incomplete Penetrance:** 
    *   Some individuals may inherit the mutant gene but remain phenotypically normal. This can cause the disease to appear to "skip a generation".
2.  **Age-Related Penetrance:** 
    *   The phenotypic expression of the mutant trait may only occur in adult life, rather than being congenital. A classic example is [[Huntington's disease]] or other triplet expansion defects.
3.  **Variable Expressivity:** 
    *   The severity and specific clinical features of the disease can vary significantly among different affected family members carrying the same mutant allele.
4.  **Dominant Negative Effect:** 
    *   In some disorders, the mutation produces an abnormal protein that is non-functional but physically interferes with the function of the normal protein produced by the normal allele. For example, in Osteogenesis imperfecta type I, the abnormal protein interferes with the normal triple helix formation of [[Alveolar-Capillary Membrane|collagen]].
5.  **New Mutation and [[Gonadal Mosaicism]] (Germ Line Mosaicism):** 
    *   Sometimes, phenotypically normal parents have more than one affected child. This sudden occurrence is due to a post-zygotic mutation during early embryonic development. 
    *   If the mutation affects only the cells destined to form the gonads, the somatic cells of the parent are completely normal, but their gametes carry the mutation. This allows a normal parent to transmit an autosomal dominant disease.

### Common Autosomal Dominant Disorders

The following table summarizes significant autosomal dominant diseases, their specific biochemical or genetic defects, and primary clinical features.

| Disease/Disorder | Defective Protein / Gene | Key Clinical Features |
| :--- | :--- | :--- |
| **[[Familial hypercholesterolemia]]** | [[High Density Lipoprotein\|LDL receptor]] | High risk for premature coronary heart disease, tendon xanthomas |
| **Huntington's disease** | Huntingtin (Trinucleotide CAG repeat expansion) | Dementia, chorea, nervous disorders expressing in adulthood |
| **[[Marfan syndrome]]** | Fibrillin-1 | [[Ectopia lentis]], aortic aneurysms, arachnodactyly |
| **[[Achondroplasia]]** | Fibroblast growth factor receptor 3 (FGFR-3) | Short limb dwarfism |
| **[[Osteogenesis imperfecta]]** | Type I collagen (α1 or α2 chains) | Brittle bones, multiple fractures, blue sclerae |
| **[[Neurofibromatosis type 1]]** | Neurofibromin | Associated with [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]], neurofibromas |
| **[[Acute intermittent porphyria]]** | Porphobilinogen deaminase (Uroporphyrinogen I synthase) | Acute abdominal pain, neuropsychiatric symptoms, no photosensitivity |
| **[[Porphyria cutanea tarda]]** | Uroporphyrinogen decarboxylase | Cutaneous photosensitivity, blistering skin lesions |
| **Familial retinoblastoma** | Rb tumor suppressor gene | Tumors of the [[retina]] |
| **[[Breast cancer]] (Genetic)** | BRCA1 and BRCA2 genes | High risk for breast and ovarian cancers |

### Easy to Remember Mnemonic

To remember the most heavily tested [[Autosomal Dominant Disorders]], use the mnemonic **"MAN HOFA"**:

*   **M** - Marfan syndrome
*   **A** - Achondroplasia
*   **N** - [[Neurofibromatosis]]
*   **H** - Huntington's disease
*   **O** - Osteogenesis imperfecta
*   **F** - Familial hypercholesterolemia
*   **A** - Acute intermittent porphyria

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
