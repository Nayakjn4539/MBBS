---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 38
---

# Nucleus

### Bacterial Nucleus (Nucleoid)

Bacteria are prokaryotes, which means they possess a primitive nucleus instead of a true, membrane-bound nucleus. The nuclear region in a bacterial cell is officially termed the **nucleoid**. 

#### General Characteristics
* **Absence of Membranes**: The bacterial nucleoid lacks a true **nuclear membrane** and a **nucleolus**.
* **Chromosome Structure**: It generally consists of a single **haploid chromosome**. 
* **[[DNA]] Architecture**: The genetic material is composed of a continuous, super-coiled, circular, double-stranded **DNA** molecule.
* **Size and Packaging**: When extended linearly, the bacterial DNA measures approximately 1 mm (1000 µm) in length. To fit within the microscopic confines of a prokaryotic cell, the chromosomal DNA must be systematically folded more than 1000-fold.
* **Protein Composition**: Unlike eukaryotic DNA, the genomic DNA of bacteria lacks **basic proteins** (such as [[histones]]).

> [!warning] Diagram Alert
> Schematic diagram of a bacterial cell highlighting the highly folded central nucleoid region and scattered circular plasmids in the cytoplasm

#### Exceptions to the Standard Structure
While the "single, circular chromosome" rule applies to most bacteria, there are notable exceptions:
* **Linear Chromosomes**: Some bacteria possess a linear chromosome instead of a circular one. 
  * *Examples*: *[[Borrelia burgdorferi]]* and *Streptomyces coelicolor*.
* **Multiple Chromosomes**: Some bacteria possess two or more dissimilar chromosomes.
  * *Examples*: *[[Vibrio cholerae]]* (two chromosomes) and *Brucella melitensis*.

#### Replication
* The bacterial DNA acts as the control center that maintains the bacterial genetic characteristics.
* It divides by a process of simple **binary fission**. 

#### Visualization
* **Light Microscopy**: The nucleoid cannot be demonstrated under an ordinary light microscope without special treatment. However, it can be visualized using specific staining techniques, such as the **Feulgen stain**.
* **Electron Microscopy**: The nuclear DNA fibrils and the ultrastructure of the nucleoid are best visualized using an **[[electron microscope]]**.

#### Extrachromosomal Genetic Material
Besides the primary chromosome in the nucleoid, bacteria frequently contain extra-nuclear genetic elements located in the cytoplasm.
* **[[Recombinant DNA technology and polymerase chain reaction|Plasmids]]** (or **episomes**): These are small, circular, double-stranded DNA molecules that exist independently of the main chromosome.
* **Function**: They replicate autonomously and can confer specialized survival advantages to the bacteria, such as **[[drug resistance]]** and **toxigenicity**.

---

### Key Comparisons

| Feature | Bacterial Nucleus (**Nucleoid**) | True Nucleus (**Eukaryotic Cell**) |
| :--- | :--- | :--- |
| **Nuclear membrane** | Absent | Present |
| **Nucleolus** | Absent | Present |
| **Chromosome Count** | Usually single (haploid chromosome) | Multiple (Diploid or Polyploid) |
| **DNA Shape** | Usually circular | Linear |
| **Basic Proteins (Histones)**| Absent | Present |
| **Division Method** | Binary fission | Mitosis / Meiosis |

---

### Memory Aid / Mnemonic

To remember the key characteristics of the bacterial nucleoid, use the mnemonic **CASH**:
* **C** - **C**ircular DNA (mostly)
* **A** - **A**bsent nuclear membrane and nucleolus
* **S** - **S**ingle haploid chromosome
* **H** - **H**istones (basic proteins) are absent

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
