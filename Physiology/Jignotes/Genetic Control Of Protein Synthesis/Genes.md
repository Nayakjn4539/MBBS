---
status: pending
tags: []
subject: Physiology
topic: Genetic Control Of Protein Synthesis
up: 27
---

# Genes

### Overview of Genes and Genetic Control

A [[Gene|gene]] is the fundamental unit of heredity and cellular function, defined as a specific sequence of DNA nucleotides that contains the blueprint for the production of an ordered [[amino acid]] sequence forming a single polypeptide chain. 

The human genome is composed of approximately 3 billion base pairs containing 20,000 to 25,000 protein-coding genes. Because a single gene can undergo alternative processing (such as alternate splicing), these genes can give rise to over 100,000 different functional cellular proteins. 

### Structure and Composition of DNA

The physical foundation of a gene is the [[DNA]] (deoxyribonucleic acid) molecule, which acts as a master template. 

*   **Backbone:** Formed by alternating molecules of phosphoric acid and a pentose sugar called deoxyribose.
*   **Nitrogenous Bases:** These lie between the two backbone strands and connect them via hydrogen bonds, forming the "rungs" of the DNA ladder.
    *   **Purines:** Adenine (A) and Guanine (G)
    *   **Pyrimidines:** Thymine (T) and Cytosine (C)

> **Mnemonic for Nitrogenous Bases:**
> *   **PURe As Gold:** **PUR**ines are **A**denine and **G**uanine.
> *   **CUT the PY:** **C**ytosine, **U**racil (in RNA), and **T**hymine are **PY**rimidines.
> *   **A**pples in the **T**ree, **C**ars in the **G**arage: **A** pairs with **T**, **C** pairs with **G**.

The DNA strands are twisted into a double helix, with approximately 10 pairs of nucleotides present in each full turn of the helix. 

### Anatomy of a Eukaryotic Gene

In eukaryotes, genes are highly structured and strictly regulated. The functional anatomy of a typical eukaryotic gene includes both coding and noncoding regulatory segments.

> [!warning] Diagram Alert
> Structure of a typical eukaryotic gene showing the basal promoter with a TATA box, upstream regulatory elements, alternating exons and introns, and the 3' poly(A) addition site

| Gene Component | Description and Function |
| :--- | :--- |
| **[[Exons]]** | The segments of the gene that are transcribed and translated; they dictate the formation of [[Protein\|proteins]]. |
| **[[Introns]]** | Intervening, non-translated segments of DNA that separate exons. They are spliced out during RNA processing. |
| **Promoter** | A sequence located near the transcription start site. It controls gene expression by acting as the binding site for [[Inhibitors of RNA Synthesis\|RNA polymerase]] and cofactors. |
| **TATA box** | A specific consensus sequence (TATAAA) within the basal promoter ensuring that [[transcription]] starts at the correct point. |
| **Regulatory Elements** | Sequences found in the 5'-flanking region (and sometimes the 3'-flanking region) that include enhancers and silencers. They bind [[Cellular Activation#Transcription Factors\|transcription factors]] to upregulate or downregulate gene expression. |
| **Poly(A) addition site** | Found in the 3'-flanking region; it signals for the addition of a poly-A tail to the transcribed mRNA, protecting it from rapid degradation. |

### DNA Packaging and Chromatin

To fit 2 meters of DNA into a microscopic nucleus, the genetic material is highly condensed into [[chromosomes]].
*   **[[Histones]]:** Core proteins around which DNA is tightly wrapped.
*   **[[Nucleosome]]:** The basic structural unit of packaging, consisting of a segment of DNA wound around a histone core (like "beads on a string").
*   **Chromatin:** The entire complex of DNA and its associated structural proteins. During interphase, it exists as dispersed clumps, but during [[mitosis]], it condenses into identifiable chromosomes.

### Genetic Code and Variation

The [[genetic code]] relies on the sequence of projecting nitrogenous bases on the separated DNA strands. This sequence is read in triplets (codons), where each sequence of three bases stands for a specific amino acid.

*   **Alleles:** Different versions of a specific gene. In a diploid cell, each gene has two alleles occupying the same position on homologous chromosomes.
*   **Single nucleotide polymorphisms (SNPs):** Changes in single nucleotides within or outside coding regions that can alter gene function or disease susceptibility.
*   **[[Mutations]]:** Alterations in the native base sequence. These can manifest as insertions, deletions, duplications, or point mutations (single base substitutions) and can dramatically affect protein structure and function.

### The General Schema of Genetic Control (Gene Expression)

Genes regulate cell function through a stepwise flow of information, heavily regulated at each juncture.

1.  **Transcription:** The genetic code of DNA is transcribed in the nucleus into a single-stranded pre-mRNA (messenger RNA) via the enzyme RNA polymerase II.
2.  **Post-transcriptional Modification:** The pre-mRNA is processed. A 7-methylguanosine cap is added to the 5' end, a poly(A) tail is added to the 3' end, and introns are spliced out to form mature mRNA.
3.  **[[Translation]]:** The mature mRNA travels to the cytoplasm where [[ribosomes]] read the RNA code. Specific transfer RNA ([[tRNA]]) molecules carry activated amino acids to the ribosome, matching their anticodons to the mRNA codons to synthesize the required polypeptide chain.

### Non-coding RNA in Gene Regulation

It is important to note that not all genes code for proteins. A critical class of genes produces MicroRNAs (miRNAs). These are small RNA molecules (21-25 nucleotides in length) that do not translate into proteins. Instead, they negatively regulate gene expression at the post-transcriptional level by binding to complementary mRNA and promoting its degradation or repressing its translation.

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
