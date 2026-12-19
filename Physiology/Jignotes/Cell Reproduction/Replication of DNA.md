---
status: pending
tags: []
subject: Physiology
topic: Cell Reproduction
up: 42
---

# Replication of DNA

### Overview of [[DNA Replication]]

During somatic cell division ([[mitosis]]), the two chains of the DNA double helix must separate, with each original strand serving as a template for synthesizing a new, complementary chain. This critical process guarantees that each daughter cell receives the exact same amount of [[DNA]] as the parent cell.

*   **Timing:** DNA replication occurs exclusively during the [[Cell Cycle|S phase]] (synthesis phase) of the cell cycle, sandwiched between the G1 and G2 growth phases.
*   **Completeness:** Unlike RNA transcription, which only copies small segments of DNA, DNA replication copies both entire strands of the DNA helix from end to end.

### Key Enzymes in DNA Replication

The replication machinery requires multiple highly specialized enzymes to open the helix, synthesize new strands, and seal the gaps.

| Enzyme | Primary Function |
| :--- | :--- |
| **DNA helicase** | "Unzips" the double-stranded [[DNA Replication\|DNA molecule]] by breaking the hydrogen bonds between base pairs, allowing the strands to separate. |
| **DNA primase** | Generates a short RNA primer that binds to the template strand, providing a starting point for replication. |
| **[[DNA polymerase]]** | Attaches to the template and adds new DNA nucleotides in the 5â€² to 3â€² direction; also handles proofreading. |
| **DNA ligase** | Uses high-energy phosphate bonds to join disconnected DNA segments together into a single, continuous strand. |

> **Mnemonic:** To remember the sequence of the major replication enzymes, think **H**appy **P**enguins **P**lay **L**oudly (**H**elicase, **P**rimase, **P**olymerase, **L**igase).

### Steps of DNA Replication

> [!warning] Diagram Alert
> y shaped replication fork showing leading and lagging strands with okazaki fragments

#### 1. Replication Fork Formation
Before replication can begin, the tightly coiled DNA double helix must be unzipped. 
*   DNA helicase breaks the hydrogen bonds holding the base pairs together.
*   This separation creates a Y-shaped active area known as the replication fork, which serves as the template for the process.

#### 2. Primer Binding
Because DNA polymerase cannot initiate synthesis on its own, an RNA primer must be laid down first.
*   DNA primase synthesizes this short RNA primer, which binds to the 3â€² end of the template strand.
*   The primer always serves as the mandatory starting point for replication.

#### 3. Elongation
DNA is highly directional, possessing a 5â€² end and a 3â€² end. New synthesis by DNA polymerase can *only* progress in the 5â€² to 3â€² direction. Because the two unwound template strands are antiparallel, they must be replicated differently:

*   **Leading strand:** Oriented in the 3â€² to 5â€² direction (pointing *toward* the replication fork). DNA polymerase continuously adds nucleotides in the 5â€² to 3â€² direction without interruption.
*   **Lagging strand:** Oriented in the 5â€² to 3â€² direction (pointing *away from* the replication fork). Because DNA polymerase can only work in the 5' to 3' direction, replication here is discontinuous. It requires multiple primers placed at intervals, and the new DNA is synthesized in short segments called Okazaki fragments.

#### 4. Ligation
Once the Okazaki fragments are formed on the lagging strand, the breaks between them must be sealed.
*   The enzyme DNA ligase chemically joins the Okazaki fragments together, resulting in a single unified strand.

### Proofreading and [[Mutations]]

*   The replication machinery includes rigorous repair and proofreading processes, making errors extremely rare.
*   When an uncorrected mistake does occur in the base sequence, it is termed a mutation. 
*   A mutation can prompt the cell to synthesize abnormal proteins, potentially causing abnormal cellular function or cell death.
*   To protect against the detrimental effects of mutations, the human genome utilizes two separate sets of [[chromosomes]] (one derived from each parent); thus, one functional gene is almost always available even if its counterpart undergoes a mutation.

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
