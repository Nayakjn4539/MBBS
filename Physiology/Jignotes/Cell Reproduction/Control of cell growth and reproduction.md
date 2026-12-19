---
status: pending
tags: []
subject: Physiology
topic: Cell Reproduction
up: 46
---

# Control of cell growth and reproduction

### Variation in Cellular Reproductive Rates
Certain cells undergo constant division to replace short-lived cells, such as the blood-forming cells of the bone marrow, the germinal layers of the skin, and the intestinal epithelium. Some cells, like smooth muscle cells, may not reproduce for many years but retain the capacity to do so if needed. Highly differentiated cells, such as neurons and most striated muscle cells (e.g., [[cardiac muscle]]), do not reproduce during the entire life of a person after the fetal period.

*Mnemonic to remember non-reproducing cells:*
**N**ever **S**plit **M**uscles! 
(**N**eurons and **S**triated **M**uscles do not divide in adults).

### Compensatory Growth and Regeneration
Tissues exhibit highly regulated feedback mechanisms where an insufficiency of certain cell types triggers rapid growth and reproduction until appropriate numbers are restored. 
*   **Hepatic Regeneration:** If up to seven-eighths of the liver is surgically removed, the remaining cells grow and divide robustly until the liver mass returns to almost normal.
*   Similar regenerative responses occur in glandular cells, the bone marrow, and subcutaneous tissue.

### The Cell Cycle
The physiological life cycle of a dividing cell is highly regulated and segmented into distinct phases.
> [!warning] Diagram Alert
> Flowchart illustrating the mammalian cell cycle including G1, S, G2, and M phases, highlighting key progression checkpoints
*   **G1 phase (Gap 1):** A period of active cell growth and protein synthesis separating the end of [[mitosis]] from [[DNA Replication|DNA synthesis]].
*   **[[Cell Cycle|S phase]] (Synthesis):** The period during which the cell replicates its entire genome by synthesizing new [[DNA]].
*   **G2 phase (Gap 2):** A secondary growth period where the cell prepares for division, ending with chromosome condensation and the onset of mitosis.
*   **M phase (Mitosis):** The period of actual cell division where the two DNA chains separate to form two identical daughter cells.

*Mnemonic for Cell Cycle Phases:*
**G**o **S**teadily, **G**o **M**ultiply!
**G**1 $\rightarrow$ **S** $\rightarrow$ **G**2 $\rightarrow$ **M**

### Genetic and Molecular Regulation
[[Gene|Genes]] provide the ultimate control over cell growth and cell reproduction.
*   **Proto-oncogenes & [[Oncogenes]]:** Proto-oncogenes are normal cellular genes that control healthy growth, whereas mutations transform them into oncogenes that drive uncontrolled malignant properties.
*   **[[Tumor suppressor genes]]:** These genes produce proteins that halt the cell cycle to prevent abnormal growth. 
*   **The p53 gene:** Located on human chromosome 17, the p53 gene acts as a critical nuclear transcription factor. It increases the production of a 21-kDa protein that blocks cell cycle enzymes, pausing the cycle to permit repair of DNA mutations. If the damage cannot be repaired, p53 triggers [[apoptosis]]. 

### Apoptosis vs. Necrosis in Growth Control
The balance of tissue mass depends on both cell reproduction and controlled [[cell death]].
*   **Apoptosis (Programmed Cell Death):** A genetically controlled, active process of cell elimination, often called "cell suicide". 
    *   It is crucial for normal development, such as removing the webs between fetal fingers, the regression of duct systems, and the elimination of inappropriate immunocytes.
    *   Abnormalities in apoptosis contribute to [[Molecualr Basis of Cancer|cancer]], [[autoimmune diseases]], and neurodegenerative diseases.
*   **[[Cell Death#Necrosis|Necrosis]]:** Termed "cell murder," this is an uncontrolled cell death resulting from external injury or severe inflammation.

### Dysregulation: Cancer
Failure of growth control mechanisms, often due to mutated oncogenes or defective tumor suppressor genes (like p53, which is mutated in up to 50% of human cancers), results in cancer. Unregulated proliferation can lead to massive tissue replacement, compromising the ability of vital organs to function and sustain life.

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
