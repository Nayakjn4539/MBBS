---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 726
---

# Meselson-Stahl Experiment

The Meselson-Stahl experiment (1958) is a landmark study in molecular biology that proved that [[DNA replication]] occurs via a semiconservative mechanism in vivo.

#### Theoretical Models of DNA Replication
Prior to this experiment, three theoretical models for DNA replication were heavily debated:
*   **Conservative model**: The entire parental DNA double helix remains completely intact, and a completely new double helix is synthesized from scratch.
*   **Semiconservative model**: Each parental DNA strand acts as a direct template, producing daughter molecules with one old (parental) strand and one newly synthesized strand.
*   **Dispersive model**: Parental and newly synthesized DNA segments are randomly cleaved, copied, and interspersed throughout both strands of the resulting daughter duplexes.

#### Experimental Procedure
1.  [[Escherichia coli]] ([[E. coli]]) bacteria were initially grown in a medium containing a heavy nitrogen isotope (15N isotope supplied as 15NH4Cl) for many generations. This extended growth phase ensured that all cellular DNA was completely labeled with heavy nitrogen.
2.  These heavily labeled cells were subsequently transferred to a medium containing normal, light nitrogen (14N isotope supplied as 14NH4Cl) and allowed to undergo routine cellular division.
3.  DNA samples were carefully extracted at specific time intervals, corresponding exactly to successive generational divisions.
4.  The extracted DNA was analyzed to determine the molar ratio of heavy, light, and hybrid DNA strands using density-gradient techniques.

> [!warning] Diagram Alert
> Flowchart of the Meselson-Stahl experiment showing bacterial growth in 15N and 14N mediums, followed by density gradient centrifugation banding patterns across generations

#### Results and Interpretation
The observation of heavy, hybrid, and light DNA molecules across sequential generations allowed the researchers to confirm the exact mechanism by eliminating incorrect models one by one.

| Generation | DNA Composition | Banding Pattern | Interpretation |
| :--- | :--- | :--- | :--- |
| **Generation 0** | 100% Heavy (15N-15N) | Single heavy band | Baseline before transfer to the 14N medium. |
| **Generation 1** | 100% Hybrid (15N-14N) | Single intermediate (hybrid) band | All DNA molecules were half-labeled, effectively ruling out the conservative model (which would have yielded two separate bands: one totally heavy and one totally light). |
| **Generation 2** | 50% Hybrid (15N-14N), 50% Light (14N-14N) | Two equal bands: one intermediate, one light | Half-labeled and completely unlabeled molecules were present in equal numbers, definitively ruling out the dispersive model (which would yield a single, progressively lighter band over time). |
| **Generation 3** | 25% Hybrid, 75% Light | Two bands: one intermediate, one thick light band | Further corroborates the steady accumulation of light DNA while continuously conserving the original hybrid templates. |

#### Conclusion
*   The continuous presence of half-labeled DNA molecules alongside newly synthesized unlabeled DNA molecules confirmed that exactly half of the parent strand is conserved in the daughter strand.
*   This data successfully and universally established that DNA replication in E. coli is strictly **semiconservative**.

#### Mnemonic
To easily remember the three proposed models for replication and the correct one:
**"C-S-D: Cells Synthesize DNA Semiconservatively!"**
*   **C**onservative
*   **S**emiconservative *(The correct, proven model!)*
*   **D**ispersive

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
