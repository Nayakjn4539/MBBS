---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 36
---

# Cytoplasm

### General Characteristics of the Bacterial Cytoplasm

*   The cytoplasmic matrix of bacteria is primarily composed of water, making up approximately 70% of the total bacterial mass.
*   Unlike eukaryotic cells, the prokaryotic cytoplasm completely lacks membrane-bound organelles such as [[mitochondria]], [[endoplasmic reticulum]], [[Golgi apparatus]], and [[lysosomes]].
*   The [[plasma membrane]] and everything enclosed within it is collectively referred to as the protoplast.
*   While bacteria lack a true [[cytoskeleton]], the cytoplasm does contain a cytoskeleton-like system of proteins that are homologs to the major cytoskeletal proteins found in eukaryotic cells.

> [!warning] Diagram Alert
> schematic representation of bacterial cytoplasm showing the nucleoid, 70S ribosomes, inclusion bodies, plasmids, and mesosomes

### Key Structures within the Bacterial Cytoplasm

#### 1. [[Ribosomes]]
*   Ribosomes are the most numerous intracellular structures in most bacteria and serve as the site for protein synthesis.
*   Bacteria possess **70S** ribosomes, distinguishing them from the larger 80S ribosomes found in the cytoplasm of eukaryotic cells.
*   The 70S ribosome is composed of two distinct subunits:
    *   **50S subunit:** Contains 23S and 5S [[Transcription|ribosomal RNA]] (rRNA).
    *   **30S subunit:** Contains 16S rRNA.

#### 2. [[Mesosomes]]
*   Mesosomes are formed by the invagination of the [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]] into the cytoplasm.
*   They act as the principal site for crucial metabolic processes, functioning as the bacterial structures involved in cellular respiration. 

#### 3. [[Pathogenesis of Viral Infections#Inclusion Bodies|Inclusion Bodies]] (Storage Granules)
*   The cytoplasm is densely packed with storage granules known as inclusion bodies.
*   These structures act as energy and nutrient depots during periods of environmental starvation.
*   Important examples include:
    *   **Metachromatic granules (also called Volutin granules or Babes-Ernst granules):** Composed of polymetaphosphates that represent energy storage depots. They are highly characteristic of *[[Corynebacterium diphtheriae]]* and can be visualized using Albert's stain.
    *   **Poly-beta-hydroxybutyric acid (PHB) granules:** Serve as [[Lipids|lipid]] storage in various bacteria like *Bacillus megaterium*.
    *   **Sulfur granules:** Found as intracellular aggregates in certain specialized bacteria, such as purple sulfur bacteria.

#### 4. Nucleoid (Bacterial Chromosome)
*   Bacteria lack a true [[nucleus]], nuclear membrane, and nucleolus.
*   The genetic material is a single, circular, double-stranded [[DNA]] molecule that must be highly folded (more than 1000-fold) to fit inside the confines of the prokaryotic cell.
*   This compacted chromosomal structure is visibly designated as the nucleoid.
*   Because bacteria only carry a single copy of their chromosome, they are considered haploid organisms.

#### 5. [[Recombinant DNA technology and polymerase chain reaction|Plasmids]]
*   Plasmids are extrachromosomal, small, circular, supercoiled DNA molecules that replicate autonomously within the cytoplasm.
*   Although they typically do not carry genes essential for basic cellular survival, they frequently harbor elements coding for antibiotic resistance (R plasmids) and bacterial toxins.

### Mnemonic for Cytoplasmic Contents
To remember the major components suspended within the bacterial cytoplasm, remember **MR. PIN**:
*   **M** = Mesosomes
*   **R** = Ribosomes (70S)
*   **P** = Plasmids
*   **I** = Inclusion bodies
*   **N** = Nucleoid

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
