---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 129
---


# Polymerase Chain Reaction (PCR) 

### Definition and Principle
[[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is a revolutionary *in vitro* molecular technique used for nucleic acid synthesis. It allows for the rapid, sensitive, and highly specific replication and isolation of a targeted DNA sequence. 
The core principle involves the **exponential amplification** of a specific DNA fragment (usually <1000 base pairs). This process utilizes a heat-stable [[DNA polymerase]] enzyme to synthesize a new complementary DNA strand from a DNA template, guided by specific oligonucleotide primers. Even a single copy of original DNA can generate millions of copies, greatly simplifying secondary sequence analysis.

> [!warning] Diagram Alert
> flowchart showing the three stages of a PCR cycle: heat denaturation, primer annealing, and extension by DNA polymerase

### Steps of the PCR Cycle
A standard PCR cycle is repeated 30 to 40 times to achieve exponential amplification. Each cycle consists of three strictly temperature-regulated steps:

**Mnemonic to remember the steps:** **D**ogs **A**re **E**xcellent (**D**enaturation, **A**nnealing, **E**xtension)

| Step | Temperature | Duration | Action |
| :--- | :--- | :--- | :--- |
| **Denaturation** | 94°C | 60–90 seconds | Heat melts the double-stranded DNA into single-stranded DNA. |
| **Annealing** | 55°C | 30–120 seconds | Short oligonucleotide primers bind (anneal) to their highly specific complementary sequences on the target DNA. |
| **Extension** | 72°C | 60–180 seconds | DNA polymerase synthesizes the new DNA strand by adding complementary nucleotides to the primers. |

### Specialized PCR Techniques

*   **Multiplex PCR**: A technique where multiple different primers are added to the same reaction mixture. This allows simultaneous screening for multiple genetic abnormalities in a single test, saving time and avoiding unnecessary duplicate testing.
*   **Real-time PCR (Quantitative PCR)**: Often performed on complementary DNA (cDNA) generated from RNA via [[reverse transcriptase]] (RT-PCR). It is highly effective for quantifying viral loads or monitoring minimal residual disease in hematologic malignancies.
*   **Amplicon length analysis**: Used to detect mutations that affect the length of DNA, such as deletions or trinucleotide repeat expansions. 

### Clinical Applications in Pathology and Genetics

**1. Diagnosis of Genetic Disorders**
*   **Trinucleotide-repeat mutations**: PCR is heavily utilized to diagnose diseases like [[Genetic Disorders|Fragile X syndrome]]. By using primers that flank the CGG repeat region of the FMR1 gene, PCR products of varying sizes are generated. Gel electrophoresis can then easily distinguish between normal alleles, premutations, and full mutations based on the amplicon length.
*   **[[Cystic fibrosis]]**: Targeted PCR sequencing or multiplex PCR is routinely used to detect pathogenic mutations in the CFTR gene.

**2. Oncology and Neoplasia**
*   **Detection of Monoclonality**: Distinguishing between monoclonal (neoplastic) and polyclonal (reactive) proliferations by amplifying rearranged T-cell receptor genes or immunoglobulin genes in [[Lymphoma|lymphomas]] and [[Leukemia|leukemias]].
*   **Detection of Chromosomal Translocations**: Identifying specific translocations that activate oncogenes, such as the `t(11;22)` translocation in [[Ewing sarcoma]] or the `t(15;17)` translocation in acute promyelocytic leukemia.
*   **Minimal Residual Disease (MRD) Monitoring**: After treatment for leukemia, the onset of relapse can be tracked by amplifying nucleic acid sequences unique to the malignant clone (e.g., detecting the BCR-ABL fusion transcript in [[chronic myeloid leukemia]]).
*   **Hereditary Cancer Predisposition**: Screening family members for germline mutations in [[tumor suppressor genes]] like BRCA1, BRCA2, or the RET proto-oncogene.

**3. Infectious Diseases**
*   **Pathogen Identification**: Rapid detection of microorganism-specific genetic material, which is particularly useful for difficult-to-culture organisms (e.g., [[Mycobacterium tuberculosis]], [[Human Papilloma Virus|Human papillomavirus]], and herpesvirus in the [[central nervous system]]).
*   **Viral Load Quantification**: Determining treatment efficacy by assessing viral loads in [[HIV  AIDS|HIV]], [[Epstein-Barr virus]], and [[Hepatitis C|Hepatitis C virus]] infections.
*   **Drug Resistance**: Identifying genetic alterations in microbial genomes that confer resistance to antimicrobial therapy (e.g., detecting rifampin resistance in [[tuberculosis]]).

**4. Identity Determination**
*   **Microsatellite markers**: Amplification of highly polymorphic short tandem repeats is routinely used for paternity testing, forensic medicine, and assessing chimerism (ratio of donor-to-host cells) following allogeneic hematopoietic stem cell transplant.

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
