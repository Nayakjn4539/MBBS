---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 728
Date: 2026-11-14
Time: 22:57
video link:
---
### The Cell Cycle

The cell cycle represents the highly coordinated and regulated series of events that occur between two consecutive mitotic divisions. It ensures that a cell properly replicates its genetic material and divides into two genetically identical daughter cells. In mammalian cells, the total duration of the cycle is approximately 20 to 24 hours.

> [!warning] Diagram Alert
> A circular flowchart showing the continuous sequence of the cell cycle phases including G1, S, G2, M and G0 phases along with the major cell cycle checkpoints

#### Phases of the Cell Cycle
The cell cycle is broadly divided into two major periods: Interphase (the preparation phase) and [[Cell Cycle|M phase]] (the division phase).

**1. G0 Phase (Resting or Quiescent Phase)**
*   Cells that are not actively dividing reside in this dormant phase.
*   Most cells in a normal adult population exist in the G0 phase, performing general metabolic functions. 
*   Depending on external stimuli (like growth factors), cells can either remain terminally differentiated (e.g., neurons, [[Bilirubin Metabolism|hepatocytes]]) or re-enter the active cell cycle for growth and repair.

**2. Interphase**
This is the period between the end of one [[mitosis]] and the beginning of the next. It is subdivided into three distinct stages:

*   **G1 Phase (Gap 1):**
    *   **Duration:** About 12 hours.
    *   **Key Events:** The cell prepares for [[DNA Replication|DNA synthesis]]. There is a significant increase in cellular protein and RNA.
*   **S Phase (Synthesis Phase):**
    *   **Duration:** About 6 to 8 hours.
    *   **Key Events:** DNA replication occurs entirely in this phase, but only once. The DNA content exactly doubles, converting the diploid genome (2n) into a tetraploid genome (4n). 
*   **G2 Phase (Gap 2):**
    *   **Duration:** About 4 to 5 hours.
    *   **Key Events:** The cell prepares for mitosis. It features cytoplasmic enlargement, active DNA repair, and the production of necessary proteins, especially histone proteins.

**3. M Phase (Mitosis Phase)**
*   **Duration:** 1 to 2 hours (the shortest phase of the cycle).
*   **Key Events:** Cell division occurs. This phase is characterized by the condensation of chromatin into visible [[chromosomes]], breakdown of the nuclear envelope, separation of sister chromatids, and finally, the pinching of the cell into two via cytokinesis.

| Phase | Main Cellular Activity | Relative Duration in Mammals |
| :--- | :--- | :--- |
| **G0 Phase** | Cellular arrest, differentiation, general metabolism | Variable (hours to a lifetime) |
| **G1 Phase** | Preparation for replication, RNA and protein synthesis | ~12 hours |
| **S Phase** | DNA replication, genome becomes tetraploid | 6 - 8 hours |
| **G2 Phase** | Cytoplasmic growth, DNA repair, histone synthesis | 4 - 5 hours |
| **M Phase** | Nuclear and cytoplasmic division (Mitosis) | 1 - 2 hours |

---

### Cell Cycle Regulation and Checkpoints

The progression of the cell cycle is heavily regulated by biochemical checkpoints. These are "stop or go" directives that ensure a cell does not progress to the next phase if the previous phase is incomplete or if there is DNA damage.

#### Key Regulatory Molecules
The primary engines driving the cell cycle are a family of proteins called cyclins and their catalytic partners, the cyclin-dependent kinases (CDKs). 

*   **Cyclins:** Regulatory proteins (Cyclins A, B, D, and E) that are synthesized continuously and abruptly destroyed at specific points in the cycle.
*   **CDKs:** Protein kinases (CDK 1, 2, 4, 5, 6) that remain inactive until bound to their specific cyclin partner. Once activated, they phosphorylate specific target proteins to push the cell cycle forward.

> **Mnemonic to remember the order of Cyclins in the Cell Cycle:** 
> **D**ogs **E**at **A**ll **B**ones 
> *   **D** = Cyclin D (G1 phase)
> *   **E** = Cyclin E (G1 to S transition)
> *   **A** = Cyclin A (S phase to G2)
> *   **B** = Cyclin B (G2 to M phase)

#### Major Checkpoints and Their Mechanisms
**1. The G1-S Transition Checkpoint (Restriction Point)**
*   This is the most complex and strictly controlled checkpoint.
*   **Mechanism:** The [[retinoblastoma protein]] (Rb protein) acts as a master brake by sequestering the E2F transcription factor. 
*   When stimulated by growth factors, the cell produces Cyclin D, which binds to CDKs. The Cyclin D-CDK complex phosphorylates the Rb protein.
*   Phosphorylated Rb protein releases E2F transcription factor, which then enters the nucleus to trigger the transcription of proteins necessary for the S phase.
**2. Intrinsic and DNA Damage Checkpoints**
*   **[[p53 protein]]:** Known as the "guardian of the genome". If DNA damage is detected (e.g., by [[Radiation Carcinogenesis|ultraviolet light]]), p53 halts the cell cycle by inducing the expression of CDK inhibitors (such as p21 protein). This allows time for DNA repair. If damage is irreparable, p53 triggers [[apoptosis]] (programmed cell death).
*   **ATM protein kinase:** Senses double-stranded DNA breaks. Upon activation, it initiates a cascade of reactions that activate p53 and arrest the cycle.

| Cyclin-CDK Complex | Target Phase / Function |
| :--- | :--- |
| **Cyclin D - CDK4/6** | Progression through G1 phase; phosphorylates Rb protein |
| **Cyclin E - CDK2** | Directs the cell from G1 phase to enter S phase |
| **Cyclin A - CDK2** | Pushes the cell forward to complete the S phase |
| **Cyclin B/A - CDK1** | Promotes completion of G2 phase and entry into M phase |

#### M-Phase Promoting Factor (MPF)
The transition into mitosis is driven by the M phase promoting factor (MPF), an active complex of Cyclin B and CDK1 (historically noted as p34 and p45 subunits).
*   **Activation:** Occurs at the end of the G2 phase via critical dephosphorylation.
*   **Action:** MPF phosphorylates [[histones]] (leading to chromosome condensation) and nuclear lamins (causing breakdown of the nuclear envelope). 
*   **Deactivation:** MPF is rapidly inactivated at the end of mitosis by the degradation of its cyclin subunit, allowing the cell to exit mitosis.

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
