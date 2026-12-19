---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 136
---

# Next-Generation Sequencing

### Next-Generation Sequencing (NGS) in Genetic Disorders

Next-generation sequencing (NGS), also referred to as massively parallel sequencing, encompasses high-throughput DNA sequencing technologies that have revolutionized the field of molecular genetic diagnostics. Evolving rapidly since the late 1990s, NGS has largely supplanted older, labor-intensive, single-gene tests (such as traditional Sanger sequencing) due to its ability to sequence an entire human genome in a few days for less than $1000. 

#### Principle and Workflow of NGS
The core methodology of NGS relies on sequencing millions of short DNA fragments simultaneously. The general workflow involves several highly automated steps:

1. **Library Preparation:** Genomic DNA is fragmented into short segments (typically 100 to 500 base pairs in length). 
2. **Adaptor Ligation:** Adaptors are added to the ends of the template fragments, allowing them to bind to universal capture primers.
3. **Solid-Phase Immobilization:** The short fragments are immobilized on a solid-phase platform, such as a glass slide.
4. **Massively Parallel Sequencing:** Fluorescently labeled complementary nucleotides are added (one per template DNA per cycle). 
5. **Imaging and Cleavage:** A four-color imaging camera captures the fluorescence emanating from each template location (identifying the specific incorporated nucleotide), after which the fluorescent dye is cleaved and washed away, and the cycle repeats.
6. **Bioinformatics Mapping:** Powerful computational programs decipher the images to generate sequences and map them back to the reference genomic sequence to identify alterations.

> [!warning] Diagram Alert
> Flowchart illustrating the principle of next-generation sequencing, showing genomic DNA fragmentation, solid-phase immobilization, cyclic addition of fluorescent nucleotides, and computational mapping to a reference genome.

#### Major Clinical Approaches

| Sequencing Approach | Description | Clinical Utility |
| :--- | :--- | :--- |
| **Targeted sequencing** | Focuses on a carefully selected panel of genes. Sample preparation uses hybrid capture via custom complementary probes or multiplex [[Recombinant DNA technology and polymerase chain reaction\|polymerase chain reaction]]. | Maximizes sequencing depth while minimizing costs and turnaround time. Used routinely for evaluating constitutional genetic diseases and performing detailed tumor profiling. |
| **Whole-exome sequencing (WES)** | An expansive targeted sequencing method utilizing hundreds of thousands of custom probes to enrich for the ~1.5% of the genome that consists of protein-encoding exons. | Evaluates suspected germline disorders and complex genetic diseases where single-gene panels are insufficient. |

#### Applications in Diagnostic Pathology

**1. Inherited (Constitutional) Genetic Diseases**
*   NGS has replaced costly multiple PCR product sequencing for disorders with numerous potential mutations (e.g., comprehensive *CFTR gene* sequencing for [[cystic fibrosis]]).
*   Targeted gene panels are standard for evaluating conditions like cardiomyopathy and congenital deafness.

**2. Cancer Diagnostics (Oncology)**
*   **Targeted Tumor Profiling:** NGS detects "actionable" genetic lesions (driver mutations) to guide personalized targeted therapy. It reliably detects mutations present in as few as 5% of tumor cells.
*   **Drug Resistance:** Repeat testing at the time of disease recurrence helps identify mechanisms of drug resistance and guides second-line therapies.
*   **Mutational Signatures:** Evaluates patterns of passenger and driver mutations. For example, detecting microsatellite instability (MSI) linked to mismatch repair defects, which identifies tumors highly responsive to immune checkpoint inhibitors. 
*   **Prognostication:** Detects specific variants (e.g., *[[TP53 gene]]* mutations) that portend a poor prognosis in conditions like acute leukemias.

#### Bioinformatics in NGS
A single high-throughput instrument can generate staggering amounts of sequence data (over 400 billion base pairs per day). Making clinical sense of this data requires specialized computational pipelines:
*   **Variant Annotation and Interpretation:** The identified genetic variants are annotated with gene names, predicted protein effects, and cross-referenced with databases of benign and pathogenic variants. 
*   **Clinical Reporting:** Pathologists provide a summarized description of the biological and clinical significance of the pathogenic variants to guide primary care clinicians and oncologists.

> **Mnemonic for NGS Workflow:**
> **FICS**
> **F**ragmentation (DNA chopped into 100-500 bp pieces)
> **I**mmobilization (attached to solid-phase platform)
> **C**ycle sequencing (fluorescent nucleotides added and imaged)
> **S**equence mapping (bioinformatics aligning to reference)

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
