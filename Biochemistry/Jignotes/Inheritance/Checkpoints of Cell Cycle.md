---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 768
---

# Checkpoints of Cell Cycle

### Overview of the Cell Cycle

The [[cell cycle]] is a highly regulated, sequence-driven process occurring between two mitotic divisions. It ensures the accurate replication of the genome and the precise division of cellular components into daughter cells. The cycle is broadly divided into the interphase (G1, S, and G2 phases) and the M phase (mitosis).

*   **G1 Phase (Gap 1):** The cell prepares for [[DNA Replication|DNA synthesis]] by increasing protein and RNA content. It lasts approximately 12 hours.
*   **S Phase (Synthesis):** The entire diploid genome is replicated exactly once, turning the nucleus tetraploid (4n). It lasts 6–8 hours.
*   **G2 Phase (Gap 2):** Cytoplasmic enlargement and DNA repair occur. Proteins, especially [[histones]], are produced. It lasts 4–5 hours.
*   **M Phase (Mitosis):** Actual [[Cell life cycle|cell division]] takes place. It is the shortest phase, lasting about 1–2 hours.
*   **G0 Phase (Resting Phase):** Non-dividing, dormant state where general metabolic events take place. Cells can re-enter G1 phase when stimulated by growth factors.

### The Core Regulators: Cyclins and CDKs

The progression through the cell cycle is governed by specific stop/go directives called checkpoints. The master controllers of these checkpoints are two groups of proteins:
1.  **Cyclins:** Regulatory proteins that are synthesized and abruptly degraded during specific phases of the cell cycle.
2.  **Cyclin-dependent kinases (CDKs):** Catalytic enzymes that phosphorylate specific regulatory proteins on serine and threonine side chains. They are active only when complexed with their specific cyclin partner.

| Cell Cycle Phase | Major Cyclin | Major CDK | Primary Function |
| :--- | :--- | :--- | :--- |
| **G1 Phase** | Cyclin D | CDK 4, CDK 6 | Progression through the G1 checkpoint |
| **G1-S Transition** | Cyclin E | CDK 2 | Directs cells to enter the S phase |
| **S Phase** | Cyclin A | CDK 2 | Pushes the cell to complete DNA synthesis |
| **G2-M Transition** | Cyclin A, Cyclin B | CDK 1, CDK 2 | Completes G2 phase and enters mitosis |

*Mnemonic:* To remember the order of cyclins as the cell progresses through the cycle, remember: "**D**o **E**xpect **A**wesome **B**iology" (**D** $\rightarrow$ **E** $\rightarrow$ **A** $\rightarrow$ **B**).

### Major Cell Cycle Checkpoints

Checkpoints act as quality control monitors. If DNA damage is detected, progression is halted until repaired. If damage is irrepairable, the cell undergoes [[apoptosis]] (programmed cell death). If checkpoints fail, uncorrected mutations pass to daughter cells, leading to [[Molecualr Basis of Cancer|cancer]].

#### 1. The G1-S Checkpoint (Restriction Point)
This is the most critical and complex checkpoint, determining whether the cell commits to division.
*   **The Brake:** The [[Retinoblastoma protein]] (Rb) is the primary inhibitor at this checkpoint. In its unphosphorylated (active) state, Rb protein binds to and halts the E2F transcription factor.
*   **The Accelerator:** When stimulated by mitogens, Cyclin D-CDK4/6 and Cyclin E-CDK2 complexes phosphorylate the Rb protein. 
*   **The Release:** Phosphorylated Rb releases E2F, allowing E2F to enter the nucleus and increase the expression of genes required for the S phase. 
*   **DNA Damage Response:** If UV light or other agents cause a break in DNA, the ATM protein kinase dissociates and activates a cascade. p53, often called the "guardian of the genome," halts the cell cycle by inducing the expression of Cdk inhibitors (such as p21) to prevent progression until the DNA is repaired.

> [!warning] Diagram Alert
> flowchart showing the g1 to s phase transition involving retinoblastoma protein and e2f transcription factor

#### 2. The S Phase Checkpoint
Ensures that DNA replication occurs smoothly and exactly once.
*   **Maintenance:** The Cyclin A-CDK2 complex drives the completion of the S phase.
*   **Vulnerability:** If a G1 cell with single-stranded DNA breaks manages to bypass the G1 checkpoint, progressing through the S phase will convert these into catastrophic double-stranded breaks. 

#### 3. The G2-M Checkpoint
This checkpoint assesses whether DNA replication is complete and checks for any newly incurred DNA damage before cell division begins.
*   **The M Phase Promoting Factor (MPF):** This factor consists of p34 and p45 subunits and is essentially a complex of Cyclin B and CDK1.
*   **Activation:** At the end of G2, the p34 subunit of MPF is activated via dephosphorylation.
*   **Execution:** Active MPF pushes the cell into [[mitosis]] by phosphorylating multiple substrates. This includes phosphorylating histones (which leads to chromosome condensation) and lamins (which causes the breakdown of the nuclear envelope).
*   **Termination:** By the end of the M phase, MPF is deactivated through the rapid degradation of its cyclin component via ubiquitin ligase pathways.

### Pathology and Clinical Significance

*   **Cancer:** The failure of cell cycle checkpoints due to genetic mutation is a fundamental mechanism of carcinogenesis. When cells proceed with unrepaired DNA, secondary lesions and chromosomal instability occur.
*   **[[Retinoblastoma]]:** The normal Rb protein serves as a tumor suppressor. Tumor antigens can attach to the Rb protein, bypassing the G1 checkpoint and leading to uncontrolled cell division.
*   **[[Ataxia Telangiectasia]]:** Caused by a mutated ATM gene. Patients are highly sensitive to UV light and show impaired DNA damage checkpoint responses, leading to cerebellar ataxia and lymphoreticular neoplasms.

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
