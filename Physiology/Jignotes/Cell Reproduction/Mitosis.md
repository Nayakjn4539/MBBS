---
status: pending
tags: []
subject: Physiology
topic: Cell Reproduction
up: 44
---

# Mitosis

### Mitosis & Cell Reproduction

**Definition and Core Principles**
Mitosis (or somatic cell division) is the highly regulated process by which a cell splits to form two identical daughter cells. 
*   Prior to this division, the cell's genes reproduce to create two identical sets of genes. 
*   The two DNA chains separate, with each chain serving as a template for the synthesis of a new, complementary chain. 
*   This critical replication reaction is catalyzed by the enzyme [[DNA polymerase]]. 
*   Because one of the resulting double helices goes to each daughter cell, the total amount of [[DNA]] in each new cell is identical to that of the parent cell.

**The Cell Cycle**
The life cycle of a cell begins after mitosis and proceeds through highly regulated stages collectively termed the [[cell cycle]]:
*   **G1 phase (Gap 1):** The initial period of cell growth that separates the end of the previous mitosis from the onset of new DNA synthesis.
*   **[[Cell Cycle\|S phase]] (Synthesis):** The period during which [[DNA Replication|DNA synthesis]] and replication occur.
*   **G2 phase (Gap 2):** A secondary period of cell growth following DNA synthesis.
*   **M stage (Mitosis):** The final stage. The transition from G2 to the M stage is visually marked by profound chromosome condensation as the cell prepares to divide.

*Mnemonic to remember the order of the cell cycle:* **G**o **S**tudy **G**enetics **M**adly (**G**1, **S**, **G**2, **M**).

> [!warning] Diagram Alert
> flowchart illustrating the cell cycle phases showing progression from G1 to S to G2 to M phase

**Structural Changes During Mitosis**
*   **Interphase:** During the period between mitotic divisions, the nuclear material exists as darkly staining, dispersed chromatin material.
*   **Mitosis:** The dispersed chromatin organizes, coils, and condenses into highly structured, visible [[chromosomes]]. 

*(Note: Information regarding the specific sub-phases of mitosisâ€”Prophase, Metaphase, Anaphase, and Telophaseâ€”is not present in the provided sources and you may want to independently verify that information if it is required for your coursework).*

**Physiological Application: [[Spermatogenesis]]**
In human physiology, mitosis is essential for continuous cell renewal and reproduction. A prime example is the mitotic division of germ cells in the testis:
*   Spermatogonia mitotically divide into Spermatogonia A (diploid, 2n) and Spermatogonia B (diploid, 2n).
*   **Spermatogonia A:** Undergo multiple mitotic divisions to form a reserve pool of cells in the testis.
*   **Spermatogonia B:** Undergo further mitotic divisions to mature into primary spermatocytes, which subsequently enter meiosis.

**Summary Table: The Cell Cycle Stages**

| Phase | Name | Key Event |
| :--- | :--- | :--- |
| **G1** | Gap 1 | Primary cell growth; bridges the end of mitosis and the start of DNA synthesis. |
| **S** | Synthesis | DNA replication via DNA polymerase. |
| **G2** | Gap 2 | Secondary cell growth. |
| **M** | Mitosis | Chromosome condensation and actual cell division. |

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
