---
status: pending
tags: []
subject: Physiology
topic: Cell Reproduction
up: 41
---

# Cell life cycle

# [[Cell Cycle]] and Cell Reproduction

The cell life cycle is a highly regulated, continuous sequence of events that begins immediately after [[mitosis]]. It encompasses all the stages a cell passes through as it grows, duplicates its genetic material, and ultimately divides into two identical daughter cells. 

### Phases of the Cell Cycle

The cell cycle is broadly divided into four distinct phases.

*Mnemonic to remember the order of phases:* **G**row, **S**ynthesize, **G**row, **M**itosis (**G1**, **S**, **G2**, **M**)

*   **G1 Phase (Gap 1):** This is the initial period of cell growth that directly follows the end of the previous mitosis. It separates cell division from the replication of genetic material. The cell increases in size and synthesizes necessary cellular proteins and organelles.
*   **S Phase (Synthesis Phase):** During this phase, [[DNA Replication\|DNA synthesis]] occurs. The DNA genes reproduce to create two identical sets of genetic material, ensuring that each future daughter cell will receive a complete genome.
*   **G2 Phase (Gap 2):** Following DNA synthesis, the cell enters a second period of cell growth. The cell prepares the necessary machinery for division. The termination of the G2 phase is marked by chromosome condensation and the onset of [[Cell life cycle\|cell division]].
*   **M Phase (Mitosis):** The complex process where the cell splits. The condensed [[chromosomes]] align and separate, and the cell divides to form two identical daughter cells, each receiving one complete set of [[DNA]].

> [!warning] Diagram Alert
> circular flowchart showing the phases of the cell cycle including g1 phase s phase g2 phase and m phase

### Regulation of the Cell Cycle

Strict genetic and molecular control mechanisms govern the progression of the cell cycle to prevent abnormal cell proliferation and [[Molecualr Basis of Cancer|cancer]]. 

*   **[[Tumor Suppressor Genes]]:** These genes produce proteins that act as molecular "brakes" to regulate growth.
*   **p53 Gene:** Located on human chromosome 17, this is one of the most critical tumor suppressor genes. It produces the [[p53 protein]], which functions as a nuclear transcription factor. 
*   **Mechanism of Action:** If DNA mutations or defects are detected, the p53 protein increases the production of a 21-kDa protein that blocks specific cell cycle enzymes. This slows or halts the cell cycle, permitting time for DNA repair. If repair is impossible, the p53 protein triggers [[apoptosis]] (programmed cell death). Mutations in the p53 gene are found in up to 50% of human cancers, as the loss of this checkpoint allows mutations to persist and cells to divide uncontrollably.

### Tissue-Specific Cell Reproduction Potential

While all nucleated somatic cells contain the full genetic message, the rate and capacity for cell reproduction vary drastically across different tissue types based on their physiological roles and wear-and-tear.

| Reproductive Capacity | Description & Characteristics | Examples of Cell Types |
| :--- | :--- | :--- |
| **Continuously Reproducing Cells** | Cells that grow and divide constantly throughout a person's lifetime to replace lost or damaged tissue. | Blood-forming cells of the bone marrow, germinal layers of the skin, epithelium of the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. |
| **Conditionally Reproducing Cells** | Cells that rarely reproduce under normal conditions but can enter the cell cycle to grow and divide rapidly if there is a severe insufficiency or injury. | Smooth muscle cells, glandular cells, [[Bilirubin Metabolism\|hepatocytes]] (capable of regenerating almost fully even if seven-eighths of the liver mass is removed surgically). |
| **Non-Reproducing Cells** | Highly differentiated cells that lose their ability to divide after fetal life. They do not reproduce during the entire postnatal life of a person. | Neurons, most striated muscle cells. |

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
