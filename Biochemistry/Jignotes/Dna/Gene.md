---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 723
---
# Gene

### Definition and Overview of a Gene
A [[Gene|gene]] is a distinct segment of chromosomal DNA that contains the necessary genetic instructions required for the synthesis of a functional biological product, which can be either a polypeptide chain (protein) or a functional RNA molecule (such as rRNA, [[tRNA]], or miRNA). It stands as the fundamental unit of genetic information and heredity in all living organisms. 

The specific sequence of bases within a gene encodes this biological information; if this base sequence is altered via a [[Mutations|mutation]], the corresponding genetic information and the resulting protein structure are directly altered.

### Historical Milestones in Gene Discovery
The conceptual and structural understanding of the gene evolved through several landmark discoveries in [[Recombinant DNA technology and polymerase chain reaction|molecular biology]] and [[Investigations to diagnose Ectopic Pregnancy#Genetics|genetics]]:
*   **Thomas Morgan:** The founder of modern genetics who demonstrated that [[chromosomes]] contain genes arranged in a sequential, linear manner.
*   **George Beadle:** Formulated the classic *"one enzyme, one gene" hypothesis*, which was later refined as the *one cistron-one subunit concept*.
*   **Oswald Avery:** Demonstrated that DNA is the actual genetic material carrying these genes.
*   **Barbara McClintock:** Discovered mobile genes (transposons) and demonstrated the rearrangement of genes within chromosomes.

### Structure of a Gene
A gene does not function autonomously; its replication and expression are controlled by multiple regulatory sequences and gene products. A complete transcription unit encompasses the entire region of DNA required for mRNA synthesis.

#### Key Components of a Eukaryotic Gene
1.  **Promoter Region:** The regulatory sequence located upstream of the transcription start site where [[Inhibitors of RNA Synthesis|RNA polymerase]] and [[Cellular Activation#Transcription Factors|transcription factors]] bind to initiate transcription.
2.  **[[Exons]]:** The coding sequences of the gene that are eventually expressed and retained in the mature [[Transcription|messenger RNA]] (mRNA) to form the polypeptide.
3.  **[[Introns]]:** The long, non-coding intervening sequences that separate the exons. They are transcribed into the primary transcript but are spliced out during RNA processing. 
4.  **Terminator Region:** The sequence downstream of the coding region that signals the end of transcription.

> [!warning] Diagram Alert
> Structure of a typical eukaryotic gene showing the upstream promoter, alternating exons and introns, and the downstream terminator region

**Mnemonic to remember Eukaryotic Gene Structure:**
**P**lease **E**xpress **I**t **T**oday!
*   **P**romoter
*   **E**xons
*   **I**ntrons
*   **T**erminator

#### Prokaryotic vs. Eukaryotic Genes
| Feature | Prokaryotic Genes | Eukaryotic Genes |
| :--- | :--- | :--- |
| **Continuity** | Linear correspondence between the gene and the mRNA; generally continuous without interruptions. | Split into exons (coding) and introns (non-coding). |
| **Operons** | Often clustered together into an [[operon]] (a unit of gene expression sharing a single promoter). | Usually transcribed individually; operons are rare. |

### Genomic Context and Terminology
The total genetic information contained within a cell is referred to as the genome. 
*   **Gene Capacity:** The bacterium Escherichia coli contains roughly 4,400 genes on a single chromosome. In contrast, the human genome is highly complex, harboring an estimated 20,000 to 40,000 protein-coding genes spread across 23 pairs of chromosomes.
*   **Genetic Locus:** The specific physical location or address of a particular gene on a chromosome.
*   **Alleles:** Variant forms of a specific gene.
*   **[[Cistron]]:** Functionally defined as the smallest unit of gene expression.

### Gene Expression and Regulation
At any given time, only a fraction of the genome is actively expressed. The process by which the instruction in a gene is converted into a functional product follows the Central Dogma of molecular biology:
1.  **Transcription:** The segment of DNA defining the gene is copied into a complementary RNA transcript.
2.  **RNA Splicing (Eukaryotes only):** Introns are removed, and exons are ligated together to form mature mRNA.
3.  **[[Translation]]:** The mature mRNA sequence dictates the linear assembly of [[amino acids]] to synthesize a polypeptide chain at the [[ribosomes]].

#### Types of Genes Based on Expression
*   **Constitutive Genes (Housekeeping Genes):** Genes that are expressed at a constant rate in almost all cells because they maintain basal cellular functions (e.g., enzymes for [[glycolysis]]).
*   **Inducible Genes:** Genes expressed only under special circumstances, triggered by an inducer or activator, and shut down by a repressor.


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
