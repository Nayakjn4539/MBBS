---
status: pending
tags: []
subject: Pediatrics
topic: Genetic Disorders
up: 453
---

# Testing for chromosomal Disorders

### Indications for Chromosomal Analysis
Testing for [[chromosomal disorders]] is a critical component of medical genetics. A clinician should strongly consider cytogenetic evaluation in the presence of specific clinical scenarios. 

*Mnemonic to remember indications:* **FARM ID**
*   **F**amily history of a balanced chromosomal rearrangement.
*   **A**menorrhea (primary) or Disorders of sexual differentiation / infertility.
*   **R**ecurrent pregnancy losses (RPL).
*   **M**ultiple malformation syndrome (*Note: Chromosomal microarray is the preferred first-line test*).
*   **I**ntellectual disability and [[autism spectrum disorders]] (with or without dysmorphism).
*   **D**iagnosis of suspected chromosomal disorders (e.g., [[Down syndrome]], [[Turner syndrome]]).

### Samples Used for Testing
[[Chromosomes]] are always prepared from dividing cells. Karyotyping and other molecular tests can be performed on various tissues depending on the clinical requirement:
*   Peripheral blood lymphocytes (most common for postnatal evaluation)
*   Skin biopsies (useful for detecting [[mosaicism]])
*   Testicular biopsies
*   Bone marrow aspirate (often used in hematological malignancies)
*   Tumor biopsy
*   Chorionic villi and [[amniotic fluid]] (utilized for [[Anencephaly#Prenatal Diagnosis|prenatal diagnosis]])

### Modalities of Chromosomal Testing

#### 1. Conventional Karyotyping
This is the traditional method used to visualize the entire genome to detect large numerical and structural abnormalities.
*   **Process:** The test requires viable, dividing cells. Cells are cultured and arrested in [[mitosis]] by adding colcemid. 
*   **Staining:** After preparation, slides undergo staining (usually Giemsa stain) to produce a unique banding pattern for each chromosome.
*   **Analysis:** The chromosomes from one metaphase figure are classified according to their length (chromosome 1 is the longest) and banding pattern into a digital image known as a karyogram.
*   **Resolution:** It has a limited resolution of approximately 5 Mb.
*   **Utility:** It remains an essential investigation for identifying recognizable aneuploidies (e.g., trisomy 21) and understanding the mechanism of structural chromosomal rearrangements like a translocation or inversion.

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of conventional karyotyping from cell culture, addition of colcemid, Giemsa staining, to the final microscopic karyogram generation.

#### 2. Molecular Cytogenetic Techniques
These techniques detect [[chromosomal abnormalities]] in a highly targeted manner. They do not require the entire genome to be visualized. 
*   **Features:** They provide rapid results (usually within 1-2 days) but will only detect abnormalities in the specific chromosome or region being targeted.
*   **Fluorescent in situ hybridization (FISH):** Utilizes fluorescent probes that bind to complementary target sequences. It is highly effective for rapid aneuploidy detection in prenatal diagnosis and diagnosing microdeletion syndromes (e.g., [[DiGeorge syndrome]], Williams syndrome).
*   **Quantitative polymerase chain reaction (qPCR) and Multiplex ligation-dependent probe amplification (MLPA):** PCR-based rapid techniques used to detect targeted copy number changes or specific microdeletions/duplications.

#### 3. Chromosomal Microarray (CMA)
CMA is a high-resolution, genome-wide screening tool based on the principle of complementary DNA hybridization.
*   **Mechanism:** The patient's genomic [[DNA]] is labeled and hybridized onto an array alongside control DNA. The test evaluates the relative fluorescence emitted at each target site to detect copy number variations (CNVs), which include losses (deletions) and gains (duplications).
*   **Advantages:**
    *   Does *not* require dividing cells (can use DNA extracted from blood or saliva).
    *   Resolution is almost 50-fold higher than a conventional karyotype.
    *   Provides a vastly superior diagnostic yield for submicroscopic abnormalities.
*   **Primary Indications:** It is currently recommended as the first-tier clinical diagnostic test for patients presenting with unexplained [[Somatotropes|intellectual disability]], multiple congenital anomalies, and autistic spectrum disorders.

#### 4. Next Generation Sequencing (NGS)
While primarily used for [[single gene disorders]], NGS technologies are increasingly overlapping with cytogenetics by detecting smaller structural variants and sequence-level mutations simultaneously.
*   **Whole Exome Sequencing (WES):** Sequences only the protein-coding regions (exomes) of the genome.
*   **Whole Genome Sequencing (WGS):** Sequences both coding and noncoding regions (exons and introns).
*   **Targeted gene panel testing:** Analyzes a specific subset of genes associated with a defined clinical phenotype.

### Comparison of Key Chromosomal Tests

| Feature | Conventional Karyotyping | FISH (Fluorescent in situ hybridization) | Chromosomal Microarray (CMA) |
| :--- | :--- | :--- | :--- |
| **Resolution** | Low (~5 Mb) | High (Probe specific, ~100 kb) | Very High (Submicroscopic, <100 kb) |
| **Scope** | Global (Entire genome) | Targeted (Specific regions only) | Global (Entire genome) |
| **Requires Dividing Cells** | Yes | No (Can be done on interphase cells) | No |
| **Best Used For** | Large aneuploidies, balanced translocations | Rapid aneuploidy screening, specific microdeletion syndromes | Unexplained intellectual disability, multiple congenital anomalies |
| **Limitations** | Cannot detect microdeletions | Only tests what you specifically ask/probe for | Cannot detect balanced rearrangements (e.g., balanced translocations) |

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
