---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 719
---
# Chromosomes

### Genomic Organization and DNA Packaging

The human diploid genome contains approximately 6 billion base pairs of DNA distributed uniquely among 46 chromosomes. These 46 chromosomes exist as 23 pairs: 22 pairs of autosomes and one pair of sex chromosomes (XX in females, XY in males). Because the total length of a human cell's DNA extends to about 2 meters, it must be highly compressed (8,000 to 10,000-fold) to fit into the microscopic cell nucleus. 

This extreme condensation is achieved through a hierarchical packaging system involving basic proteins called [[histones]].

#### Hierarchical Levels of DNA Packaging
1. **DNA Double Helix**: The naked, uncoiled double-stranded DNA (2 nm thickness).
2. **[[Nucleosome]] (10-nm fiber)**: The fundamental organizational unit of chromatin. The DNA double helix is wrapped approximately 1.75 times (146 base pairs) around an octamer core of histone proteins (two each of H2A, H2B, H3, and H4). Individual nucleosomes are connected by linker DNA, giving a "beads-on-a-string" appearance.
3. **30-nm Chromatin Fibril (Solenoid)**: The 10-nm nucleosome chain is further coiled into a 30-nm thick fiber, stabilized by the binding of the linker histone H1.
4. **Looped Domains**: The 30-nm fibers fold into loops containing 30,000 to 100,000 base pairs, which are anchored to a supporting nuclear matrix or scaffold.
5. **Metaphase Chromosome**: During the M phase of the [[cell cycle]], the loops supercoil and condense further to form the highly compact structure visible under a microscope.

> [!warning] Diagram Alert
> A hierarchical flowchart showing DNA compaction from the 2-nm double helix to the nucleosome, the 30-nm solenoid fiber, looped domains, and finally the fully condensed metaphase chromosome

---

### Chromatin Structure

In higher organisms, the DNA-protein complex is collectively called chromatin. Depending on the transcriptional activity, chromatin exists in two states:

| Feature | Euchromatin | Heterochromatin |
| :--- | :--- | :--- |
| **Condensation** | Less densely packed (uncondensed) | Highly condensed and tightly packed |
| **Transcriptional Activity** | Transcriptionally active | Transcriptionally inactive |
| **Staining** | Stains lightly | Stains densely (dark) |

**Types of Heterochromatin:**
*   **Constitutive Heterochromatin**: Always condensed and essentially inactive in all cells. It is typically found at the centromere and the chromosomal ends ([[Telomere|telomeres]]).
*   **Facultative Heterochromatin**: Can switch between condensed and uncondensed states. A classic example is the random inactivation of one X chromosome in mammalian females, forming a dense [[Chromosomal Sex|Barr body]].

---

### Structural Components of a Chromosome

Each duplicated chromosome consists of identical sister chromatids connected at a central constriction. 

#### 1. The Arms
A chromosome is divided by its centromere into two arms:
*   **p arm**: The short arm (p stands for *petite*).
*   **q arm**: The long arm (q follows p in the alphabet, or stands for *grande*).

#### 2. The Centromere
*   An AT-rich region containing repeated DNA sequences.
*   Provides the structural anchor for a protein complex known as the kinetochore.
*   The kinetochore attaches to the mitotic spindle [[microtubules]] to ensure proper segregation of chromosomes during [[Cell life cycle|cell division]].

#### 3. The Telomere
*   The physical ends of linear chromosomes.
*   Composed of thousands of tandem repeats of the hexanucleotide sequence **TTAGGG**.
*   **Function**: Protects the chromosomal ends from degradation and prevents them from fusing with other chromosomes.
*   **The Telomere Clock**: [[DNA polymerase]] cannot fully replicate the extreme 3' end of the lagging strand, causing the telomere to shorten with each cell division. This progressive shortening eventually leads to cellular senescence (aging) and apoptosis.
*   **[[Telomerase]]**: An enzyme containing an intrinsic RNA primer and [[reverse transcriptase]] activity that replenishes telomeric repeats. It is highly active in germ cells, [[Haematopoetic Stem cell transplantation\|stem cells]], and most [[Molecualr Basis of Cancer|cancer cells]] (conferring immortality), but is virtually absent in normal somatic cells.

---

### Classification of Chromosomes 

Based on the position of the centromere relative to the ends, human chromosomes are classified into different groups.

| Chromosome Type | Centromere Position | Example Chromosomes |
| :--- | :--- | :--- |
| **Metacentric** | Central (arms are roughly equal in length) | 1, 3, 16, 19, 20 |
| **Submetacentric** | Slightly off-center (creating distinct p and q arms) | 2, 4, 5, 6-12, X |
| **Acrocentric** | Near one end (often bears a satellite structure) | 13, 14, 15, 21, 22, Y |
| **Telocentric** | At the extreme terminal end | *Humans lack telocentric chromosomes* |

*Mnemonic for Acrocentric Chromosomes:* **"13, 14, 15, 21, 22 and Y are Acrocentric guys!"**

---

### Cytogenetic Techniques and Banding

To detect structural abnormalities and visualize chromosomes under a light microscope, specific techniques are employed.

*   **Karyotyping**: The standardized arrangement of stained metaphase chromosomes ordered by decreasing length and centromere position.
*   **G Banding (Giemsa)**: The most commonly used method. Chromosomes are treated with [[trypsin]] and stained with Giemsa dye, producing characteristic light and dark bands. 
*   **R Banding (Reverse)**: Yields a banding pattern exactly opposite to G banding. Useful for detecting rearrangements at the chromosome terminals.
*   **C Banding (Centromeric)**: Preferentially stains the constitutive heterochromatin located at the centromere.
*   **Q Banding (Quinacrine)**: Stains chromosomes with a fluorescent dye (Quinacrine) requiring a UV fluorescence microscope for observation.
*   **[[Fluorescence In Situ Hybridization]] (FISH)**: Uses fluorescently labeled DNA probes to localize specific genes. Used to rapidly detect microdeletions, translocations, and aneuploidy in both metaphase and interphase cells.

---

### Clinical Significance of Chromosomes

*   **Aneuploidy**: A condition where the cell contains an abnormal number of chromosomes (not a multiple of the haploid number). The most common example is [[Chromosomal Abnormalities|Trisomy 21]], which causes [[Down syndrome]]. Another example is Trisomy 18, which causes Edwards syndrome.
*   **Sex Chromosome Aneuploidies**: An extra X chromosome in a male (47, XXY) results in [[Klinefelter syndrome]], while an individual with XXX is phenotypically female (Trisomy X).
*   **Chromosomal Instability Syndromes**: Genetic defects in DNA repair mechanisms or helicases lead to chromosomal breakages, making individuals highly susceptible to malignancies. Examples include Bloom syndrome and [[Ataxia telangiectasia]].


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
