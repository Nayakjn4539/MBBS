---
status: pending
tags: []
subject: Physiology
topic: Cell Reproduction
up: 43
---

# Chromosomes and their replication

### Overview of Chromosomes

[[Chromosomes]] are highly organized, densely staining structures found within the nucleus that contain the genetic blueprint (DNA) of the cell. 

*   **Normal Count:** In humans, all dividing somatic cells contain **46 chromosomes** arranged in **23 pairs**. 
*   **Composition of Pairs:** These include 22 pairs of autosomes and 1 pair of sex chromosomes. 
*   **Gametes:** The reproductive cells or gametes (sperm and ovum) contain only **23 chromosomes** (haploid number). 
*   **Genetic Homology:** Most of the genes in the two chromosomes of each homologous pair are identical or nearly identical to each other.

### Structure and Composition

The structural integrity and packaging of chromosomes rely on the complex interaction between deoxyribonucleic acid (DNA) and specific structural proteins. 

*   **Chromatin:** In the resting nucleus, the network of DNA and associated proteins is referred to as chromatin.
*   **Histone Proteins:** A large amount of protein within the chromosome consists of electropositively charged [[histones]]. 
*   **Nucleosomes:** The histones are organized into vast numbers of small, bobbin-like cores. Small segments of the DNA double helix tightly coil sequentially around one core after another, efficiently packaging the massive DNA molecules into the compact nuclear space. 
*   **Chromatids and Centromeres:** A replicated chromosome consists of two identical chromatids connected at a central constricted region called the centromere (or kinetochore). 
*   **Visibility:** Chromosomes are only distinctly visible as individual, condensed structures during [[mitosis]]. During interphase (between successive mitotic divisions), they elongate and assume the form of long threads known as chromonemata. 

> [!warning] Diagram Alert
> diagram showing the hierarchy of dna packaging from double helix to nucleosomes around histones and finally into a condensed chromosome structure

### Morphological Classification of Chromosomes

Chromosomes are classified into four distinct types based on the anatomical position of the centromere and the relative lengths of their arms.

| Chromosome Type | Position of Centromere | Description of Arms |
| :--- | :--- | :--- |
| **Metacentric** | Midway / Central | The two arms of the chromatid are of equal length. |
| **Submetacentric** | Off-center | The chromatid possesses one distinctly short arm and one long arm. |
| **Acrocentric** | Near the end | One arm is excessively short compared to the other. |
| **Telocentric** | At the extreme end | The centromere lies at one tip; each chromatid effectively has only one arm. |

*Mnemonic to remember chromosome morphological types based on centromere position:*
**"Mighty Students Always Triumph"**
**M**etacentric, **S**ubmetacentric, **A**crocentric, **T**elocentric

### Key Facts Regarding DNA Content

*   **Total Content:** The total DNA content of a cell (across all chromosomes combined) amounts to approximately **$6 \times 10^9$ nucleotide pairs**.
*   **Largest Chromosome:** Chromosome 1 is the largest and contains about $2.5 \times 10^8$ nucleotide pairs.
*   **Smallest Chromosome:** The Y chromosome is the smallest, carrying roughly $5 \times 10^7$ nucleotide pairs.

### Mechanism of Chromosomal Replication

Before a cell undergoes division (mitosis), the entire genetic sequence must be faithfully duplicated so that each daughter cell receives the exact same amount of DNA as the parent cell. 

*   **Complete Strand Replication:** Unlike RNA transcription which only copies small segments of DNA, chromosomal replication involves duplicating both entire strands of the DNA helix from end to end.
*   **Role of DNA Polymerase:** Multiple enzymes known collectively as [[DNA polymerase]] are essential for this replication. The enzyme attaches to and moves continuously along the DNA template strand, strictly adding complementary nucleotides in the **5' to 3' direction**. 
*   **Role of DNA Ligase:** Because replication occurs in segments (especially on the lagging strand), another vital enzyme, DNA ligase, is responsible for bonding the successive DNA nucleotides to one another. This sealing process is energized by the consumption of high-energy phosphate bonds. 

> [!warning] Diagram Alert
> flowchart illustrating the steps of dna replication including the separation of strands and the distinct roles of dna polymerase and dna ligase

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
