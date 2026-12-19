---
status: pending
tags: []
subject: Physiology
topic: Genetic Control Of Protein Synthesis
up: 33
---

# Synthesis of other substances in the cell

### Synthesis of Non-Protein Substances in the Cell

While [[Gene|genes]] and [[DNA]] directly encode the information required for protein synthesis, the cell also requires a vast array of non-protein substances to survive and function. These include [[lipids]], [[carbohydrates]] (like [[glycogen]]), and energetic molecules (like [[adenosine triphosphate]] or ATP). 

The genetic control over the synthesis of these "other substances" is **indirect but absolute**. It is achieved through the production of highly specific [[Enzyme|enzymes]] and structural proteins.

#### Mechanism of Indirect Genetic Control

1. **Transcription and Translation:** The genes dictate the formation of specific [[Transcription\|messenger RNA]] (mRNA), which is then translated at the [[ribosomes]] to form [[Protein|proteins]].
2. **Enzyme Formation:** The vast majority of these synthesized proteins function as enzymes. 
3. **Catalysis of Biochemical Pathways:** These enzymes act as biological catalysts. They strictly govern and promote all the chemical and oxidative reactions within the cell.
4. **Synthesis of Non-Proteins:** By controlling which enzymes are present and active, the genes strictly dictate which non-protein chemical substances are synthesized, degraded, or modified.

> [!warning] Diagram Alert
> Flowchart illustrating Indirect Genetic Control: DNA -> mRNA -> Enzymes -> Catalysis of cellular substrates -> Synthesis of lipids, glycogen, and ATP

#### Key Substances Synthesized via Enzymatic Control

*   **Lipids:** Enzymes synthesized in the cell regulate the formation of [[phospholipids]] and [[cholesterol]], which are essential for maintaining the [[cell membrane]] and membranes of [[Organization of the cell#Intracellular Organelles|intracellular organelles]].
*   **Carbohydrates:** The synthesis of glycogen (for energy storage) from glucose monomers is entirely dependent on the presence of the enzyme [[glycogen synthase]], whose production is genetically controlled.
*   **Adenosine Triphosphate (ATP):** The oxidative reactions that extract energy from nutrients to form ATP are catalyzed by genetically encoded oxidative enzymes located within the [[mitochondria]].
*   **[[Nucleic Acids]]:** The synthesis of purines and pyrimidines (the building blocks for new DNA and RNA) relies on specific cellular enzymes.

#### Role of Structural Proteins

In addition to enzymes, genes code for structural proteins. While they do not act as catalysts, they are equally vital for the synthesis of other substances:
*   They associate with various lipids and carbohydrates to form the physical architecture of intracellular organelles (e.g., the [[endoplasmic reticulum]] and [[Golgi apparatus]]).
*   By forming these compartments, structural proteins create the necessary localized environments where specific enzymes can efficiently carry out the synthesis of other cellular chemicals.

#### Summary Table: Genetic Control of Cellular Substances

| Primary Genetic Product | Cellular Role | Downstream Synthesized Substances |
| :--- | :--- | :--- |
| **Enzymes** | Catalyze oxidative and synthetic chemical reactions | Lipids, Glycogen, ATP, Neurotransmitters, Hormones |
| **Structural proteins** | Form physical frameworks and organelles | Organelle matrices, [[Cytoskeleton]], Cell membrane |

**Mnemonic to Remember Indirect Synthesis:**
**GEAR** 
*   **G**enes code for...
*   **E**nzymes, which...
*   **A**ssemble...
*   **R**esources (like lipids, glycogen, and ATP).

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
