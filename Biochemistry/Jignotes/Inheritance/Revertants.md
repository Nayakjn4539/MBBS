---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 764
---
# Revertants

### Revertants and Reversion of Mutations

A revertant is an organism, cell, or viral strain that has experienced a secondary genetic mutation which restores the wild-type phenotype that was previously lost due to a primary mutation. The process by which this occurs is known as the reversion of mutations. 

> [!warning] Diagram Alert
> Flowchart illustrating a primary wild-type sequence undergoing a forward mutation to become a mutant, and then undergoing a reverse mutation or suppressor mutation to become a revertant

#### Classification of Reversions
The restoration of the wild-type or near-wild-type state can occur via different molecular mechanisms. Reversions are broadly classified into two main categories: **True Reversions** and **Suppressor Mutations**.

**1. True Reversion (Back Mutation)**
*   **Mechanism:** A secondary mutation occurs at the exact same nucleotide site as the primary mutation.
*   **Result:** The mutated DNA sequence is restored to its original, exact wild-type sequence. 
*   **Example:** A primary point mutation changes an Adenine (A) to a Guanine (G). A true reversion changes that exact Guanine (G) back to an Adenine (A).

**2. Equivalent Reversion**
*   **Mechanism:** A secondary mutation occurs at the same site, but instead of restoring the exact original nucleotide, it changes it to a different nucleotide that specifies the same [[amino acid]] due to the degeneracy of the [[genetic code]].
*   **Result:** The polypeptide chain has the exact original amino acid sequence, even though the DNA sequence differs slightly from the original wild-type.

**3. Suppressor Mutation**
*   **Mechanism:** A secondary mutation occurs at a *different* site from the primary mutation, but it compensates for or suppresses the physiological defect caused by the first mutation.
*   **Intragenic Suppressor Mutation:** 
    *   Occurs within the same [[Gene|gene]] as the primary mutation.
    *   *Example:* If a primary mutation is a single nucleotide deletion causing a frameshift mutation, an intragenic suppressor could be a single nucleotide insertion shortly downstream, restoring the normal reading frame for the rest of the protein.
    *   *Example 2:* A primary missense mutation disrupts [[protein folding]]. A second missense mutation elsewhere in the same protein restores its 3D conformation.
*   **Extragenic (Intergenic) Suppressor Mutation:** 
    *   Occurs in an entirely different gene.
    *   *Example:* A tRNA suppressor mutation (discussed below).

#### Focus on tRNA Suppressor Mutations
A classic example of an extragenic suppressor mutation involves mutant transfer RNA (tRNA) molecules. 
*   **Pathology:** A primary nonsense mutation changes a normal coding codon into a stop codon (e.g., UAG, UAA, or UGA) within a structural gene, leading to premature termination of protein synthesis and a truncated, nonfunctional protein.
*   **Suppression:** A secondary mutation occurs in the anticodon region of a tRNA gene. 
*   **Mechanism:** This altered tRNA (known as a suppressor tRNA) recognizes the premature stop codon on the [[Transcription|messenger RNA]] and inserts an amino acid instead of allowing translation to terminate. 
*   **Result:** The complete polypeptide chain is synthesized, suppressing the effect of the primary nonsense mutation.

#### Diagnostic Application: The Ames Test
The concept of revertants is actively utilized in the clinical laboratory to test for the mutagenic and carcinogenic potential of chemicals.
*   **Test Principle:** The Ames test uses specially engineered, mutant auxotrophic strains of *Salmonella typhimurium*. These bacteria have a pre-existing mutation that makes them unable to synthesize the amino acid [[histidine]] (His-).
*   **Methodology:** The bacteria are exposed to a suspected chemical mutagen and plated on a histidine-free medium. 
*   **Interpretation:** Normally, these bacteria cannot grow without histidine. However, if the chemical is a mutagen, it will induce secondary mutations. Some of these will be **reverse mutations** that restore the bacteria's ability to synthesize histidine.
*   **Result:** The bacteria that regain the wild-type phenotype are called **revertants**. A high number of revertant colonies indicates that the chemical is highly mutagenic (and thus potentially carcinogenic).

| Feature | True Reversion (Back Mutation) | Intragenic Suppressor | Extragenic Suppressor |
| :--- | :--- | :--- | :--- |
| **Site of 2nd Mutation** | Exact same nucleotide as 1st mutation | Different site, same gene | Entirely different gene |
| **DNA Sequence** | Identical to original wild-type | Altered (contains 2 mutations) | Altered (contains 2 mutations) |
| **Protein Sequence** | Identical to original wild-type | May contain 1-2 altered amino acids | Often incorporates a substituted amino acid at the stop codon site |
| **Primary Example** | A $\rightarrow$ G $\rightarrow$ A | Deletion followed by Insertion | tRNA suppressor mutation |

#### Mnemonic for Reversions
**"REST"** â€” Revertants Establish Standard Traits!
*   **R** - **R**eversion (Restoration of wild-type phenotype)
*   **E** - **E**quivalent Reversion (Same amino acid, different codon)
*   **S** - **S**uppressor Mutation (Different site compensates for the defect)
*   **T** - **T**rue Reversion (Exact original DNA sequence restored)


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
