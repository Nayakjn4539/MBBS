---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 718
---
# Nucleosome

### Definition
A **nucleosome** is the fundamental structural and functional unit of chromatin in eukaryotic cells. It consists of a segment of DNA wrapped around a core of basic histone proteins, serving as the primary level of DNA packaging to fit the vast eukaryotic genome within the microscopic [[nucleus]]. 

---

### Structure of a Nucleosome
The nucleosome is a highly organized nucleoprotein complex that resembles "beads on a string" when viewed under an electron microscope. 

#### 1. The Histone Octamer (Core)
*   The core of the nucleosome is formed by an octamer of **histone proteins**.
*   It contains two copies each of four core histones: **Histone H2A**, **Histone H2B**, **Histone H3**, and **Histone H4**.
*   **Properties of Histones**: Histones are unusually rich in the basic amino acids **[[Arginine]]** and **[[Lysine]]**. This gives them a strong positive charge at physiological pH, allowing them to bind tightly to the negatively charged phosphate backbone of DNA.

#### 2. DNA Wrapping
*   A segment of double-stranded DNA (approximately **146 to 150 base pairs** long) is tightly wrapped around the histone octamer.
*   The DNA wraps around the core exactly **1.75 times** in a **left-handed superhelical turn**.

#### 3. Linker DNA and Linker Histone
*   Adjacent nucleosomes are connected by a short segment of DNA known as **linker DNA** (or spacer DNA), which is about **30 to 50 base pairs** in length.
*   **Histone H1** (the linker histone) is loosely attached to the linker DNA and the outside of the nucleosome core. It acts like a "clip," sealing the DNA to the core and facilitating further compaction of the chromatin.

> [!warning] Diagram Alert
> Structure of a nucleosome showing the central histone octamer, DNA wrapping 1.75 turns around it, and the linker histone H1 binding to the linker DNA

---

### Key Characteristics of the Nucleosome

| Feature | Description |
| :--- | :--- |
| **Core Protein Composition** | Octamer (2 molecules each of H2A, H2B, H3, and H4) |
| **DNA wrapped around core** | ~146-150 base pairs |
| **Number of DNA turns** | 1.75 superhelical turns |
| **Direction of supercoil** | Left-handed |
| **Linker DNA length** | ~30 base pairs |
| **Linker Histone** | H1 |
| **Nucleosome Diameter** | 10 nm |

> **Mnemonic for Core Histones:** 
> **"To Be A 3-4"** 
> Represents the core histones inside the octamer: **H2B**, **H2A**, **H3**, and **H4** (while H1 stays *outside* the core).

---

### Higher-Order Chromatin Organization
The formation of nucleosomes is just the first step in DNA compaction. The DNA is progressively compressed into thicker structures:
1.  **10 nm Fiber**: The continuous string of nucleosomes connected by linker DNA forms the 10 nm fiber, famously described as the **"beads-on-a-string"** appearance.
2.  **30 nm Fiber (Solenoid Structure)**: The 10 nm fiber is further supercoiled into a 30 nm thick fiber. This takes the shape of a solenoid, containing exactly **six nucleosomes per turn**. Histone H1 is essential for stabilizing this solenoid structure.
3.  **Higher levels**: The 30 nm fiber loops and condenses further to form the highly compacted **[[chromosomes]]** seen during cell division (mitosis/meiosis).

---

### Functional Significance
#### 1. Extreme DNA Compaction
A human diploid cell contains about 2 meters of DNA. The nucleosome structure reduces the length of the DNA considerably, allowing it to be safely and efficiently packed into a nucleus that is only about 10 micrometers in diameter.

#### 2. Epigenetic Regulation of Gene Expression
The interaction between DNA and nucleosomes is dynamic and serves as a major control mechanism for gene expression.
*   **Chromatin Remodeling**: For transcription to occur, the DNA must be accessible to [[Inhibitors of RNA Synthesis|RNA polymerase]] and [[Cellular Activation#Transcription Factors|transcription factors]]. Nucleosomes can be temporarily displaced or restructured by chromatin remodeling complexes to allow transcription.
*   **Histone Modifications**: The N-terminal tails of core histones undergo covalent modifications (e.g., acetylation, [[Post Transcriptional Processing|methylation]], phosphorylation).
    *   **Acetylation**: Adding acetyl groups to lysine residues reduces the positive charge on histones, weakening their interaction with DNA. This leads to an "open" chromatin state (**euchromatin**) that is transcriptionally active.
    *   **Deacetylation / Methylation**: Often leads to chromatin condensation (**heterochromatin**) and gene silencing.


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
