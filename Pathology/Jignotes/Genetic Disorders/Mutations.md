---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 96
---


# Mutations in Genetic Disorders

A [[Mutations|mutation]] is defined as a permanent change in the genetic material ([[DNA]]) that alters normal cellular function and results in a genetic disease. The term was first coined by MÃ¼ller in 1927. Depending on their size and location, mutations can affect a single [[nucleotide]] or large segments of a chromosome.

> [!warning] Diagram Alert
> flowchart showing DNA point mutations leading to missense (Sickle cell anemia) and nonsense (Beta-thalassemia) outcomes

### Classification of Mutations

Mutations in protein-coding genes are broadly classified based on the nature of the sequence alteration. 

#### 1. Point Mutations
A point mutation involves the replacement of a single nucleotide base with a different nucleotide base within a specific [[Gene\|gene]]. These are also known as single nucleotide defects. Depending on how they alter the resulting [[Protein|protein]], they are further divided into:

*   **Missense mutation**: This occurs when the point mutation changes the [[genetic code]] so that it codes for a completely different [[amino acid]].
    *   *Conservative missense mutation*: The substituted amino acid is biochemically similar to the original, leading to little or no change in protein function.
    *   *Nonconservative missense mutation*: The normal amino acid is replaced with a biochemically different one, drastically altering the protein.
    *   *Classic Example*: **[[Sickle cell anemia]]**. A point mutation in the beta-globin chain of [[hemoglobin]] replaces the nucleotide triplet CTC with CAC (GAG to GUG in mRNA). This causes the hydrophilic [[glutamic acid]] to be replaced by hydrophobic [[valine]], altering the physicochemical properties of hemoglobin.
*   **Nonsense mutation**: This occurs when the point mutation changes a normal amino acid codon into a chain terminator or stop codon. 
    *   *Result*: This stops protein synthesis prematurely, resulting in a short peptide that is rapidly degraded by the cell.
    *   *Classic Example*: **[[Thalassemia#Beta-Thalassemia|Beta-thalassemia]]** ($\beta^0$-thalassemia). A point mutation changes the codon for [[glutamine]] (CAG) into a stop codon (UAG), causing a severe deficiency of beta-globin chains.

#### 2. Frameshift Mutations
A frameshift mutation occurs when there is an insertion or deletion of one or two base pairs within the DNA sequence. 
*   *Result*: Because the genetic code is read in triplets, adding or removing nucleotides (not in multiples of three) shifts the entire reading frame of the DNA strand. This completely alters all subsequent codons and the resulting amino acid sequence.
*   *Classic Examples*: **Beta-thalassemia** and **[[Cystic fibrosis]]** can both be caused by frameshift mutations.

> [!warning] Diagram Alert
> visual representation of a frameshift mutation showing the reading frame shift after a base pair insertion/deletion

#### 3. Trinucleotide Repeat Mutations
A trinucleotide-repeat mutation is a specialized category of genetic anomaly characterized by the amplification of a sequence of three nucleotides.
*   *Composition*: Almost all affected sequences share the nucleotides guanine (G) and cytosine (C).
*   *Dynamic Nature*: These mutations are dynamic, meaning the degree of amplification (number of repeats) tends to increase during gametogenesis. This dynamic expansion provides the molecular explanation for [[Single gene disorders#Anticipation|anticipation]] (worsening of disease severity in successive generations).
*   *Classic Example*: **[[Genetic Disorders|Fragile X syndrome]]** (FXS). This condition involves 250 to 4000 tandem repeats of the "CGG" sequence within the regulatory region of the FMR1 gene (normal populations average about 29 repeats). The massive expansion prevents normal expression of the FMR1 gene, leading to severe [[Somatotropes\|intellectual disability]].

### Summary of Mutation Types

| Mutation Type | Mechanism | Resulting Defect | Classic Example |
| :--- | :--- | :--- | :--- |
| **Missense mutation** | Single base substitution | Different amino acid is produced | Sickle cell anemia |
| **Nonsense mutation** | Single base substitution | Premature stop codon halts protein synthesis | Beta-thalassemia ($\beta^0$) |
| **Frameshift mutation** | Insertion or deletion of 1-2 bases | Shift in the reading frame of DNA | Cystic fibrosis, Beta-thalassemia |
| **Trinucleotide repeat mutation** | Amplification of a 3-nucleotide sequence | Loss or gain of function, expanding in generations | Fragile X syndrome, [[Huntington's Disease\|Huntington disease]] |

> **Mnemonic for Point Mutations:**
> *   **Miss**ense makes a **Mistake** (puts the wrong amino acid in place).
> *   **Nonsense** makes **No sense** (tells the protein to STOP prematurely).

### Related Genetic Terminology 
To fully understand the clinical impact of mutations, key genetic terms must be noted:
*   **Genotype**: The exact genetic constitution of an individual at the DNA level.
*   **Phenotype**: The observable clinical expression of the genetic trait (e.g., physical appearance or disease manifestation).
*   **Penetrance**: Describes how often a genetic defect manifests clinically.
    *   *Complete penetrance*: The genetic defect always manifests clinically.
    *   *Incomplete penetrance*: The genetic defect does not always manifest clinically, often due to heterozygous states.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
