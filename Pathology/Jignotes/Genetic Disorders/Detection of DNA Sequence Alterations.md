---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 130
---

# Detection of DNA Sequence Alterations

The molecular genetic diagnosis of `genetic disorders` utilizes a variety of nucleic acid-based testing platforms to interrogate the human genome. The choice of diagnostic technique depends on the specific spectrum of genetic anomalies responsible for the disease, which can range from single base substitutions to the gain or loss of entire chromosomes.

#### Polymerase Chain Reaction (PCR) Based Methods

[[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is a foundational tool for the targeted amplification and detection of specific DNA sequences. Following amplification, several methods can be utilized to detect alterations:

- **Single-base extension**: This highly sensitive technique interrogates a single nucleotide position. A specific primer hybridizes exactly one base upstream of the target. Differently colored fluorescent terminator nucleotides (corresponding to the normal and variant bases) are added, and a single base polymerase extension occurs. The relative intensities of the emitted fluorescence dictate the ratio of mutant to wild-type DNA.
- **Restriction fragment length analysis**: This simple approach relies on the digestion of amplified DNA by endonucleases (restriction enzymes) that cleave DNA at highly specific recognition sequences. If a point mutation creates or destroys a restriction site, the resulting fragments will be of different sizes compared to wild-type DNA, which can be easily visualized via `gel electrophoresis.
- **Amplicon length analysis**: Used primarily to detect structural length variations, such as deletions, insertions, or expansions. Primers are designed to flank the region of interest. This is the method of choice for identifying trinucleotide repeat expansions, such as the CGG repeat amplification seen in [[Genetic Disorders|Fragile X syndrome]].

#### High-Throughput DNA Sequencing

The advent of novel DNA sequencing technologies has revolutionized the detection of complex genetic alterations.

- **Sanger sequencing**: A classical methodology where a single PCR product is mixed with [[DNA polymerase]], specific primers, nucleotides, and four differently colored fluorescent di-deoxy terminator nucleotides. The reaction produces a size-separated ladder of DNA fragments, allowing the direct reading of the sequence. While highly accurate, its low-throughput nature is being supplanted by newer technologies.
  - _Targeted sequencing:_ Focuses on a selected panel of genes, offering deep sequence coverage to reliably detect mutations (even those present in low allele fractions) while minimizing costs. It is heavily utilized for evaluating inherited disorders and tumor profiling.
  - _Whole-exome sequencing (WES):_ Utilizes custom probes to selectively enrich and sequence the 1.5% of the genome containing protein-encoding exons.

> [!warning] Diagram Alert
> Next-Generation Sequencing methodology illustrating the massively parallel sequencing of fragmented genomic DNA immobilized on a solid-phase platform

#### Cytogenomic Arrays and In Situ Hybridization

For structural anomalies that escape standard sequencing, cytogenomic techniques are required.

- **[[Fluorescence in situ hybridization]]** (FISH): Utilizes fluorescently labeled probes that hybridize to specific homologous genomic sequences on metaphase chromosomes or interphase nuclei.
  - _Mnemonic to remember FISH indications:_ **MATA**
    - **M**icrodeletions
    - **A**neuploidy
    - **T**ranslocations (complex chromosomal rearrangements)
    - **A**mplifications of specific genes.
- **Array-based comparative genomic hybridization** (aCGH) and **Single nucleotide polymorphism arrays** (SNP arrays): These microarray technologies provide high-resolution mapping of `copy number variations across the entire genome. In SNP arrays, copy number is identified by the overall fluorescence intensity, while the specific genotype is established via the allelic ratio.

> [!warning] Diagram Alert
> FISH analysis of an interphase nucleus showing discrete colored fluorescent signals indicating normal and aberrant chromosomal counts

#### Indirect DNA Analysis

**[[Linkage analysis]]**: When the exact pathogenic genetic aberration is unknown, or if direct testing is technically unfeasible, diagnostic laboratories rely on the phenomenon of genetic linkage. Because DNA loci situated close together on the same chromosome rarely undergo crossover during meiosis, they tend to cosegregate. Clinicians evaluate nearby [[polymorphic markers]] to track the inheritance of a defective allele across a family pedigree.

| Diagnostic Technique                      | Target Alteration                                    | Clinical Example                                            |
| :---------------------------------------- | :--------------------------------------------------- | :---------------------------------------------------------- |
| **Amplicon length analysis**              | Trinucleotide repeat expansions                      | `Fragile X syndrome`                                        |
| **Restriction fragment length analysis**  | Invariant point mutations altering restriction sites | [[Hemoglobinopathies]]                                      |
| **Targeted sequencing**                   | Exon mutations within specific genes                 | `Cardiomyopathy panels                                      |
| **Fluorescence in situ hybridization**    | Microdeletions, aneuploidy                           | [[DiGeorge syndrome]] (22q11.2 deletion)                    |
| **Single nucleotide polymorphism arrays** | Genome-wide copy number variations                   | Detection of `heterozygous deletions in pediatric leukemias |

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
