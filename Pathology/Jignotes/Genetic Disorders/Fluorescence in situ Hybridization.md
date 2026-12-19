---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 131
---

# Fluorescence in situ Hybridization (FISH)

### Definition and Principle
Fluorescence in situ hybridization (FISH) is a highly sensitive and specific molecular technique that combines cytogenetics and [[Recombinant DNA technology and polymerase chain reaction|molecular biology]] to identify and localize the presence or absence of specific DNA sequences on chromosomes. 

It utilizes short sequences of single-stranded DNA probes that are complementary to the target [[Gene|gene]] of interest. These probes are tagged with a fluorescent dye (fluorochrome). When applied to a sample, the probe hybridizes (binds) to its complementary target sequence in the host genome, which can then be visualized as brightly colored signals under a [[fluorescent microscope]]. 

### Types of FISH
FISH can be performed on two main cellular states:

| Feature | Metaphase FISH | Interphase FISH |
| :--- | :--- | :--- |
| **Cell State** | Cells must be actively dividing and arrested in the metaphase stage. | Cells do not need to be dividing (resting phase/interphase). |
| **Turnaround Time** | Slower (requires cell culture, typically 7-10 days). | Rapid (results available within 1-2 days). |
| **Visualization** | Actual [[chromosomes]] can be visualized, allowing exact anatomical localization of the genetic abnormality. | Intact chromosomes are not seen; only glowing dots (signals) within the [[nucleus]] are visible. |
| **Primary Use** | Mapping structural chromosomal aberrations. | Rapid screening for aneuploidy and specific known translocations or amplifications. |

### Steps in the FISH Procedure
The laboratory procedure consists of four fundamental steps:
1. **Probe Preparation:** Synthesis of short single-stranded DNA sequences (probes) complementary to the target gene, labeled with distinct fluorescent dyes.
2. **Target Preparation:** Target cells (e.g., peripheral blood cells, amniotic fluid cells, touch preparations from biopsies, or formalin-fixed paraffin-embedded tissue) are fixed onto a glass microscope slide. 
3. **Denaturation and Hybridization:** The target chromosomal DNA is treated to "melt" or denature the double strands. The fluorescent probe is applied and incubated, allowing it to hybridize with the complementary host DNA sequence. 
4. **Washing and Detection:** Unbound, non-hybridized probes are washed away. The slide is examined under a fluorescent microscope. The presence of fluorescent signals indicates the presence of the gene, while the absence of signals indicates a deletion or absence of the target sequence.

> [!warning] Diagram Alert
> Flowchart demonstrating the stepwise process of FISH from probe preparation, target DNA denaturation, hybridization, washing, and final visualization under a fluorescent microscope

### Clinical Applications in Diagnostic Pathology
Because of its versatility, FISH is extensively used for prenatal diagnosis, cancer diagnostics, and identifying inherited genetic diseases. It is primarily used to detect four major types of genetic abnormalities:

**1. Numerical Chromosomal Abnormalities (Aneuploidy)**
FISH can rapidly detect the gain or loss of entire chromosomes without needing to culture cells. 
*   *Example:* In [[Chromosomal Abnormalities|Trisomy 21]] ([[Down syndrome]]), FISH using a chromosome 21-specific probe will reveal three distinct red signals in the interphase nucleus instead of the normal two.
*   *Example:* In [[Turner syndrome]] (45, XO), only one X chromosome signal is seen.

**2. Subtle Microdeletions**
Conventional karyotyping often misses extremely small chromosomal deletions (less than 5 megabases). FISH easily detects these.
*   *Example:* [[DiGeorge syndrome]] involves a highly specific microdeletion on chromosome 22 (22q11.2). A probe mapped to this region will fail to fluoresce on the deleted chromosome, confirming the diagnosis.

**3. Complex Translocations and Gene Fusions**
When two genes from different chromosomes break and fuse together, differently colored probes can be used to visualize the fusion.
*   *Example:* [[Chronic myeloid leukemia]] (CML) is characterized by the Philadelphia chromosome [t(9;22)]. By using a red probe for the *ABL* gene (chromosome 9) and a green probe for the *BCR* gene (chromosome 22), the normal state shows separate red and green dots. In CML, the gene fusion creates a combined **yellow signal** (red + green) in the leukemic cells.

**4. Gene Amplification**
FISH is highly effective for quantifying the number of copies of a specific oncogene within tumor cells.
*   *Example:* [[Breast cancer]] evaluation often involves FISH testing for the amplification of the *HER2/neu* gene. Multiple red signals clustered together indicate amplified copies, predicting responsiveness to targeted therapy (e.g., Trastuzumab). 
*   *Example:* [[Neuroblastoma]] prognosis relies on identifying the amplification of the *N-MYC* gene, which presents as homogeneously staining fluorescent regions indicating a highly aggressive tumor.

### Advantages and Limitations
**Advantages:**
*   Rapid turnaround time (does not always require time-consuming cell culture).
*   Can be performed on archived, formalin-fixed paraffin-embedded (FFPE) tissue blocks.
*   Multiple genetic targets can be analyzed simultaneously by assigning a different color to each probe (Multiplex FISH or Spectral Karyotyping).
*   Can detect subtle abnormalities missed by conventional cytogenetics.

**Limitations:**
*   Can only detect known genetic abnormalities (you must know exactly which probe/target to test for).
*   Cannot detect tiny point mutations or frameshifts (requires Polymerase Chain Reaction or DNA sequencing).

---
**ðŸ’¡ Mnemonic for Applications of FISH:**
Think of catching a **MATE** with a FISH!
*   **M** - **M**icrodeletions (e.g., DiGeorge syndrome)
*   **A** - **A**neuploidy (e.g., Down syndrome, Turner syndrome)
*   **T** - **T**ranslocations (e.g., *BCR-ABL* in CML)
*   **E** - **E**xtra copies / Amplification (e.g., *HER2/neu* in Breast Cancer)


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
