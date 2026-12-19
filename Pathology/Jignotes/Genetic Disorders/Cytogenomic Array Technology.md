---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 132
---

# Cytogenomic Array Technology

Cytogenomic array technology encompasses advanced molecular diagnostic platforms used to perform high-resolution mapping of copy number changes across the human genome. These tools have largely replaced traditional, low-resolution cytogenetic methods for detecting submicroscopic genetic imbalances.

#### Types of Cytogenomic Arrays

**1. Array-based Comparative Genomic Hybridization (aCGH)**
*   **Principle:** Evaluates differences in DNA copy number between a patient and a control. 
*   **Mechanism:** The test DNA and a reference DNA (normal) are isolated and labeled with two different fluorescent dyes. These are co-hybridized to a DNA microarray. 
*   **Interpretation:** The ratio of the two fluorescent signals at specific probe locations detects relative copy number gains or copy number losses.

**2. Single Nucleotide Polymorphism (SNP) Arrays**
*   **Principle:** Identifies both copy number variants (CNVs) and loss of heterozygosity (LOH) or allelic imbalance.
*   **Mechanism:** Patient genomic DNA is labeled and hybridized to an array containing potentially millions of probe spots (often called SNP chips). 
*   **Interpretation:** 
    *   **Copy number** is determined by the overall fluorescent intensity.
    *   **Genotype/Zygosity** is determined by the allelic ratio (the relative presence of AA, AB, and BB SNP genotypes).

**3. Tiling Arrays**
*   High-density microarrays that contain overlapping probes designed to cover the entire human genome at very high resolution, allowing comprehensive evaluation of structural variations.

#### Interpretation of SNP Array Results

Understanding how to read an SNP array is critical for identifying specific genetic defects. 

*   **Normal (Neutral) DNA Content:** 
    *   Shows a normal diploid copy number intensity.
    *   Zygosity plot demonstrates the expected ratio of AA, AB, and BB genotypes.
*   **Heterozygous Deletion:**
    *   Shows decreased overall fluorescent intensity in the anomalous area.
    *   Zygosity plot displays an absence of the mixed AB genotype (indicating that one allele is completely missing).

> [!warning] Diagram Alert
> A dual-graph plot showing SNP array hybridization. The top graph shows copy number intensity with a normal diploid baseline and a distinct drop (red anomalous area) indicating a deletion. The bottom graph shows zygosity with distinct AA, AB, and BB bands in normal regions, but missing the middle AB band in the deleted region

#### Clinical Applications in Diagnostic Pathology

Cytogenomic arrays are instrumental in modern [[molecular diagnostics]] and cytogenetics. 

*   **Detection of Malignant Neoplasms:** Highly effective for mapping genetic alterations in [[Leukemia|leukemias]] (e.g., pediatric acute lymphoblastic leukemia) and solid tumors.
*   **High-Resolution Mapping:** Can detect microdeletions and amplifications that are far too small to be seen on a conventional karyotype.
*   **Tumor Profiling:** Identifies genetic lesions that dictate prognosis or reveal targetable mutations for targeted therapies.

| Feature | Array CGH (aCGH) | SNP Array |
| :--- | :--- | :--- |
| **Analyte Required** | Test DNA + Reference DNA | Genomic DNA (Test only) |
| **Primary Function** | Detects copy number variation | Detects CNVs + zygosity |
| **Identifies Loss of Heterozygosity (LOH)?** | No | Yes |
| **Resolution** | High | Very High (millions of probes) |

#### Mnemonic to Remember Array Indications

Use the mnemonic **CARD** to remember the primary uses of Cytogenomic arrays:
*   **C** - **C**opy number variations (detecting genome-wide gains/losses)
*   **A** - **A**llelic imbalances (identifying loss of heterozygosity via SNP arrays)
*   **R** - **R**esolution mapping (mapping breakpoints in complex translocations/deletions)
*   **D** - **D**iagnosis of neoplasms (e.g., pediatric leukemia, sarcomas)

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
