---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 135
---

# RNA analysis

### Principles of RNA Analysis

Because genomic DNA exerts its biological effects through RNA expression, the resulting mature [[Transcription|messenger RNA]] (mRNA) contains the continuous coding sequences of all expressed genes. While [[DNA]] can provide the blueprint of genetic mutations, RNA reflects the actual functional status and expression levels of genes within a cell. 

Although RNA can substitute for DNA in a wide range of diagnostic applications, DNA-based diagnosis is generally preferred in routine practice because DNA is structurally much more stable and less prone to degradation than RNA. Nonetheless, RNA analysis remains a critical component of modern [[molecular diagnostics]].

### Major Clinical Applications

**1. Detection and Quantification of Infectious Agents**
*   **Viral Load Monitoring:** RNA analysis is essential for the detection and quantification of RNA viruses, most notably the [[Human immunodeficiency virus]] ([[HIV  AIDS\|HIV]]) and [[Hepatitis C|Hepatitis C virus]] (HCV). 
*   **Therapeutic Guidance:** Quantifying viral RNA levels serves as an important guide to the management of antiretroviral therapy (Antiretroviral Drugs).

**2. Cancer Evaluation and Molecular Stratification**
*   **Expression Profiling:** mRNA expression profiling has become a vital tool for the molecular stratification of certain tumors. A classic example is the routine profiling of [[breast cancer]] to determine whether a patient is likely to benefit from specific chemotherapy regimens.
*   **Microarray Analysis:** High-resolution DNA microarray techniques reveal RNA expression from tens of thousands of genes simultaneously to obtain a molecular profile or "gene signature" of the cancer cells.

**3. Detection of Chromosomal Translocations**
*   In specific malignancies, tumor cells bearing particular chromosomal translocations are detected with much greater sensitivity by analyzing mRNA rather than DNA.
*   **Mechanism:** Translocations frequently occur in scattered, unpredictable locations within very large [[introns]]. Amplifying these massive regions via DNA PCR is technically challenging. 
*   **The RNA Advantage:** Because introns are naturally removed by splicing during the formation of mature mRNA, the translocated sequences are brought together into a smaller, continuous transcript (e.g., the BCR-ABL fusion transcript seen in [[Chronic myeloid leukemia]] or CML).
*   The targeted mRNA is extracted and converted into complementary DNA (cDNA) utilizing the enzyme [[reverse transcriptase]], enabling highly sensitive PCR amplification.

> [!warning] Diagram Alert
> Flowchart illustrating the transcription of a translocated gene, removal of massive introns via RNA splicing, conversion of the mature fusion mRNA into cDNA by reverse transcriptase, and final amplification via PCR

**4. Monitoring Minimal Residual Disease (MRD)**
*   Detecting a minute, submicroscopic population of residual leukemic cells when the peripheral blood and bone marrow appear normal is critical for patient management.
*   Real-time PCR performed on cDNA (derived from patient RNA) is the gold-standard method of choice for monitoring minimal residual disease in patients with CML and certain other hematologic malignancies.

### Comparison: DNA vs. RNA in Diagnostics

| Feature | DNA Analysis | RNA Analysis |
| :--- | :--- | :--- |
| **Analyte Stability** | Highly stable; easy to extract from routine clinical samples (e.g., formalin-fixed tissues) | Prone to degradation; requires careful handling |
| **Diagnostic Target** | Inherited mutations, gene amplifications, deletions, viral integration | Gene expression levels, fusion transcripts, RNA viral load |
| **Intron Interference** | Introns are present; massive intronic breakpoints make certain translocations difficult to amplify | Introns are spliced out; brings separated exons together for easy amplification |
| **Primary Methodologies** | [[PCR]], [[Next-generation sequencing]], Southern blot | [[Dengue\|RT-PCR]], Northern blot, mRNA expression profiling |

### Key Techniques in RNA Analysis

*   **Reverse transcription-polymerase chain reaction (RT-PCR):** Involves the initial conversion of RNA to cDNA followed by standard PCR amplification. Highly utilized for detecting fusion transcripts like PML-RARÎ± in acute promyelocytic leukemia or BCR-ABL in B-ALL and CML.
*   **Northern Blot:** A classic molecular biology technique similar to the Southern blot, but it involves the size fractionation of RNA via gel electrophoresis, followed by hybridization with a labeled probe.
*   **In situ hybridization (ISH):** A technique where specifically labeled nucleic acid probes localize target cellular RNA or viral RNA directly within intact cells or tissue sections (e.g., detecting [[Epstein-Barr Virus|EBV]] or [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]).

> **Mnemonic for the Clinical Uses of RNA Analysis:**
> Remember the acronym **R-N-A**:
> *   **R**esidual disease monitoring (via Real-time PCR on cDNA for hematologic malignancies)
> *   **N**eoplasms & Translocations (identifying fusion transcripts by bypassing large introns)
> *   **A**gents of Infection (quantifying viral loads for RNA viruses like HIV and HCV)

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
