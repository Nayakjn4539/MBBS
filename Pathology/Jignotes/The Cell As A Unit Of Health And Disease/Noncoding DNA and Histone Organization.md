---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 2
---

# Noncoding DNA and Histone Organization


While the sequencing of the human genome revealed massive complexity, only about 1.5% of the genome actually consists of protein-coding exons. The vast majority of the genetic material is composed of Noncoding DNA, which plays essential structural and regulatory roles in cellular function. 

### Key Elements of Noncoding DNA

*   **[[Genetic regulation#Promoters|Promoters]]:** Noncoding regions of DNA that initiate gene transcription. They are strictly located on the same strand and immediately upstream of their associated gene.
*   **Enhancers:** Regulatory sequences that can modulate gene expression over massive distances (100 kb or more). They function by looping back onto promoters and recruiting additional factors that drive the expression of pre-mRNA.
*   **Noncoding regulatory RNAs:** Transcribed RNA molecules that never translate into proteins but instead regulate gene expression. Major types include micro-RNAs (miRNAs) and long noncoding RNAs (lncRNAs).
*   **Transposons and Short Repeats:** Mobile genetic elements and repetitive sequences distributed widely throughout the genome.
*   **[[Telomere|Telomeres]]:** Repetitive nucleotide sequences that cap the termini of chromatids. They permit repeated chromosomal replication without the deterioration of genes located near the ends of the chromosome.
*   **Centromeres:** The central loci acting as the connection point for paired chromatids. They serve as the site for the formation of the kinetochore protein complex that regulates chromosome segregation during [[mitosis]].

> **Mnemonic for Noncoding DNA functions:** **PENT**
> **P**romoters
> **E**nhancers
> **N**oncoding RNAs
> **T**elomeres/Transposons

> [!warning] Diagram Alert
> Organization of nuclear DNA detailing promoters, enhancers looping back, introns, and exons

# Histone Organization and Epigenetics

Virtually all cells in the human body share the exact same genetic composition. The distinct structures and functions of differentiated cells arise from lineage-specific gene expression programs. These cell-type-specific differences in transcription and translation are driven by Epigenetic factors—literally meaning factors "above genetics". 

### Structure of the Nucleosome
The naked [[DNA]] of a single human cell is incredibly long—about 1.8 meters. To fit inside the nucleus, it must be highly compacted. 

*   **[[Nucleosome]]:** The fundamental unit of chromatin packaging. It consists of a 147-base pair segment of DNA wrapped around a central core of proteins.
*   **Histone octamer:** The central protein core of the nucleosome is composed of eight histone proteins (two each of the subunits Histone H2A, Histone H2B, Histone H3, and Histone H4). The DNA wraps around this core approximately 1.8 turns.
*   **Linker DNA:** Short stretches of DNA (20 to 80 nucleotides long) that connect adjacent nucleosomes, resembling "beads on a string". Linker histone H1 sits on these segments.

**Biochemical Principle of Compaction:** [[Histones]] are highly conserved, low-molecular-weight proteins that carry a strong positive charge. This positive charge allows them to tightly bind and compact the negatively charged DNA strands.

> [!warning] Diagram Alert
> Structure of a nucleosome showing the histone octamer, 147 bp wrapped DNA, linker DNA, and H1 histone

### Histone Modifications
The relative state of DNA unwinding—which dictates whether [[Cellular Activation#Transcription Factors|transcription factors]] can access the genes—is dynamically regulated by chemical modifications to the histones. These "marks" are constantly being written and erased.

*   **Histone Acetylation:** The addition of acetyl groups to histone tails. This modification neutralizes the positive charge of the histones, decreasing their affinity for DNA. This "opens up" the chromatin structure, allowing active transcription.
*   **Histone Methylation:** The addition of methyl groups to particular histone residues. This modification typically condenses the DNA, leading to the silencing of genes.
*   **DNA Methylation:** Independent of histones, the DNA sequence itself can be directly methylated (typically at cytosine residues), which strongly correlates with transcriptional inactivation.

> **Mnemonic for Chromatin States:** 
> **A**cetylation = **A**ctive (Euchromatin)
> **M**ethylation = **M**ute (Heterochromatin)

### Chromatin States: Euchromatin vs. Heterochromatin

| Feature | Euchromatin | Heterochromatin |
| :--- | :--- | :--- |
| **Microscopic Appearance** | Dispersed and light | Densely packed and dark |
| **Transcriptional Activity** | Transcriptionally active | Transcriptionally inactive (silenced) |
| **Dominant Modification** | High Histone Acetylation | High Histone Methylation & DNA Methylation |
| **DNA Accessibility** | High (DNA is "opened up") | Low (DNA is highly condensed) |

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
