---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 767
---
# Cell Cycle 1

### Overview of the Cell Cycle
The [[cell cycle]] refers to the highly regulated, sequential series of biochemical and morphological events occurring between two sequential mitotic divisions. Its primary purpose is to ensure accurate replication of genetic material and proper division into two functional daughter cells. In mammalian cells, the entire cell cycle takes approximately 20 to 24 hours to complete, depending on the specific cell type.

> [!warning] Diagram Alert
> A circular flowchart illustrating the phases of the cell cycle (G1, S, G2, M) and highlighting the transition into the G0 resting phase, along with major G1 and G2 checkpoints.

### Phases of the Cell Cycle
The cell cycle is broadly divided into two main periods: **Interphase** (encompassing G1, S, and G2 phases) and the **M phase** (Mitosis).

#### 1. G0 Phase (Quiescent or Resting Phase)
*   **Characteristics:** Cells in this phase are not actively dividing. A cell in the G0 phase can be in a reversible quiescent state or a permanently arrested senescent state. 
*   **Metabolic Activity:** General metabolic events still occur, but critical proteins required for cell division (like specific cyclins) are absent.
*   **Examples:** Most normal cell populations are in the G0 phase. Adult liver cells divide roughly once a year, while mature adult brain cells and myocytes almost never divide, spending their entire lifespan in this phase.

#### 2. G1 Phase (Gap 1)
*   **Characteristics:** The cell prepares for [[DNA Replication|DNA synthesis]]. Both RNA and protein synthesis increase during this phase.
*   **Duration:** This is typically the longest phase of Interphase, lasting approximately 12 hours in mammalian cells.

#### 3. S Phase (Synthesis)
*   **Characteristics:** DNA replication occurs here. The entire diploid genome is replicated into a tetraploid genome exactly once. 
*   **DNA Content:** The DNA content doubles, and the [[nucleus]] transiently becomes tetraploid (4n).
*   **Duration:** Lasts about 6 to 8 hours.

#### 4. G2 Phase (Gap 2)
*   **Characteristics:** Characterized by cytoplasmic enlargement. It is also a critical period for DNA repair.
*   **Protein Synthesis:** Essential proteins, especially [[histones]], are heavily synthesized to prepare for mitosis.
*   **Duration:** Lasts about 4 to 5 hours.

#### 5. M Phase (Mitotic Phase)
*   **Characteristics:** Actual [[Cell life cycle|cell division]] takes place. It is the shortest, but most complex phase of the cell cycle.
*   **Duration:** Lasts only about 1 to 2 hours.

***Mnemonic to remember the sequence of the cell cycle:***
> **G**o **S**ally **G**o! **M**ake **C**hildren!
> **G** = G1 phase
> **S** = S phase
> **G** = G2 phase
> **M** = M phase (Mitosis)
> **C** = Cytokinesis 

### Detailed Biochemical and Microscopic Steps of the M Phase
The M phase includes both the division of the nucleus (karyokinesis) and the division of the cytoplasm (cytokinesis). The observable steps include:
1.  [[DNA]] condenses into tightly packed [[chromosomes]] (46 chromosomes in normal human cells).
2.  Centrosomes separate, and the mitotic spindle originates from the centrosomes.
3.  The nuclear membrane disintegrates.
4.  Spindle microtubules physically connect to the chromosomes.
5.  Chromosomes align flawlessly along the equator of the cell.
6.  Sister chromatids separate and group around the two centrosomes, creating two equal sets of chromosomes.
7.  The nuclear membrane successfully reforms around each newly separated set of chromosomes.
8.  Chromosomes decondense back into chromatin.
9.  The [[plasma membrane]] pinches the parental cell completely in half (a process termed cytokinesis), producing two identical daughter cells.

### Regulation of the Cell Cycle
To ensure healthy cellular replication, the cell relies on a series of strict biochemical controls and checkpoints.

#### Core Regulatory Molecules
*   **Cyclins & Cyclin-Dependent Kinases (CDKs):** Progression through the stages is controlled by the oscillating levels of cyclins and the activation of CDKs.
*   CDKs require binding to cyclins and specific phosphorylation events to become functionally active. Once active, CDKs phosphorylate critical target proteins required for the next phase of division.

#### Major Cell Cycle Checkpoints
| Checkpoint Protein | Function & Mechanism |
| :--- | :--- |
| **Rb protein** (Retinoblastoma protein) | Controls the G1-to-S transition (G1 checkpoint). Normally, Rb protein sequesters and inhibits the transcription factor **E2F**. When the Cyclin D-CDK complex phosphorylates Rb protein, it releases E2F, which then triggers the synthesis of S phase proteins. |
| **[[p53 protein]]** | Acts as the "guardian of the genome". It halts the cell cycle in the presence of DNA damage by increasing the expression of CDK inhibitors (like p21). This allows time for DNA repair or forces the cell into [[apoptosis]] if the damage is beyond repair. |

### Clinical and Pathological Significance

#### Cancer and Carcinogenesis
*   **Mechanism:** Cancer arises from the unregulated progression of the cell cycle and failure of checkpoint controls.
*   **[[Oncogenes]]:** Mutations in proto-oncogenes (normal genes that promote cell division) can permanently activate them, converting them to oncogenes that drive continuous, unchecked cellular proliferation.
*   **[[Tumor Suppressor Genes]]:** Genes like the ones coding for p53 protein and Rb protein normally inhibit cell division. If both alleles of a tumor suppressor gene are mutated or inactivated, the cell loses its "brakes".
*   **Tumor Antigens:** Certain viral tumor antigens can directly bind and neutralize the Rb protein, causing a total loss of G1 checkpoint inhibition and leading to the uncontrolled cell division characteristic of malignancy.

#### Apoptosis (Programmed Cell Death)
*   **Purpose:** Apoptosis is a natural biochemical process used to remove superfluous, aged, or severely damaged cells, ensuring bodily homeostasis.
*   **Features:** It is characterized by specific morphological changes including nuclear shrinkage, chromatin condensation, membrane blebbing, and a step-ladder pattern of DNA on electrophoresis.
*   **Execution:** The final effector mechanism of apoptosis relies on the activation of a cascade of proteolytic enzymes known as **caspases**. 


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
