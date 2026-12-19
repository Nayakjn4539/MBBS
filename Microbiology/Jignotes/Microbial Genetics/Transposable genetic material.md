---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 75
---

# Transposable genetic material

### Definition and General Characteristics

Transposons (also known as Jumping genes or Mobile genetic elements) are specialized sequences of [[DNA]] that have the ability to change their position within a genome. 

*   **Mobility:** They are capable of intracellular transfer from Chromosome to Chromosome, Plasmid to Plasmid, or between a Chromosome and a Plasmid.
*   **Genetic Variability:** They are responsible for a significant amount of genetic variability in natural Bacterial populations and are primary mediators for the horizontal spread of Antibiotic resistance.
*   **Mutagenic Potential:** They act as internal mutagenic agents. If a Transposon inserts itself into a functional [[Gene]], it disrupts the nucleotide sequence, causing a Mutation that typically destroys the function of that Gene (insertional inactivation).

---

### Structure of a Transposon

A typical Transposon possesses specific structural features that enable its mobility:

1.  **Central Core Region:** Contains one or more genes. This usually includes the Transposase gene (essential for movement) and may carry "passenger" genes, such as an Antibiotic resistance gene or a Toxin gene.
2.  **Inverted Repeat Sequences (IR):** The central core is flanked on both ends by short, inverted repeat sequences of nucleotides (e.g., approximately 50 base pairs long). 
    *   These sequences are complementary to each other but in reverse order.
    *   They are recognized by the Transposase enzyme to initiate movement.
    *   Because of this complementarity, a single strand of the Transposon can fold back on itself to form a **hairpin loop** (single-stranded loop carrying the central genes) supported by a double-stranded stem formed by hydrogen bonding between the Inverted repeat sequences.

> [!warning] Diagram Alert
> Schematic diagram showing the linear structure of a transposon with a central gene region flanked by left and right inverted repeats, followed by a second drawing showing the folded hairpin loop structure with a double-stranded stem.

---

### Classification of Transposons

Based on their size and gene content, Transposons are primarily classified into two categories:

| Type of Element | Structural Features | Clinical / Biological Significance |
| :--- | :--- | :--- |
| **Insertion Sequence (IS element)** | The simplest and smallest type of Transposon. Contains *only* the Transposase gene flanked by Inverted repeat sequences. | Lacks passenger genes. Acts solely to facilitate its own transposition and can cause Gene inactivation upon insertion. |
| **Composite Transposon** | Larger structures. Consists of a central region carrying "passenger" genes flanked on both ends by Insertion sequences. | Commonly carries Antibiotic resistance genes or genes coding for Bacterial toxins. Plays a major role in Bacterial pathogenesis. |

---

### Mechanisms of Transposition

The process by which Transposons move from one genomic site to another is broadly categorized into two mechanisms:

#### 1. Non-Replicative Transposition ("Cut-and-Paste")
*   The Transposon is physically excised from its original location and integrated into a new target site.
*   It **does not** leave a copy of itself at the original location.
*   The total number of Transposon copies in the cell remains the same.

#### 2. Replicative Transposition ("Copy-and-Paste")
*   The Transposon replicates itself during the movement process.
*   One copy remains at the original (donor) site, while the newly synthesized copy inserts into the new (target) site.
*   This process requires two enzymes: Transposase (for integration) and Resolvase (to separate the duplicated DNA molecules).
*   The transposition process doubles the number of copies of the Transposon in the bacterial cell.

---

### Clinical and Epidemiological Significance

*   **Multiple Drug Resistance:** Transposons frequently carry Resistance genes and can readily jump into R plasmids (Resistance plasmids), which are then transferred to other bacteria via Bacterial conjugation.
*   **Pathogenicity Islands:** Transposons can transfer genes that code for Virulence factors such as Enterotoxins, Siderophores, and Adhesins, converting non-pathogenic strains into virulent pathogens.
*   **Phase Variation & Antigenic Variation:** Movement of transposons can turn genes on and off by altering promoter regions, helping bacteria evade the Host immune system.

> **Mnemonic: JUMP** 
> To remember the key features of Transposons:
> **J** - **J**umping genes (mobile genetic elements)
> **U** - **U**npredictable mutations (causes insertional inactivation)
> **M** - **M**ultiple drug resistance (rapidly spreads resistance genes)
> **P** - **P**lasmid and chromosome transfer (moves freely between both)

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
