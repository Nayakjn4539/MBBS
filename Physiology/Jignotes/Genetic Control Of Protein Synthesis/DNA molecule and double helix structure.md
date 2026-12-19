---
status: pending
tags: []
subject: Physiology
topic: Genetic Control Of Protein Synthesis
up: 28
---

# DNA molecule and double helix structure

### Genetic Control of Protein Synthesis: DNA Molecule and Double Helix Structure

The genetic control of cellular function and protein synthesis begins in the [[nucleus]], where the blueprint for all inherited traits is stored within the [[DNA]] (deoxyribonucleic acid). The sequence of components in the DNA molecule dictates the formation of RNA via [[transcription]], which then directs the synthesis of specific proteins via [[translation]]â€”a complete process known as gene expression.

#### 1. Basic Building Blocks of the DNA Molecule
The fundamental chemical unit of DNA is the [[nucleotide]]. Millions of nucleotides polymerize to form the long chains of the chromosome. Every DNA nucleotide consists of three specific chemical components:
1. **Phosphoric acid** (phosphate group)
2. **Deoxyribose** (a five-carbon sugar)
3. **Nitrogenous base** 

> [!warning] Diagram Alert
> composition of a single DNA nucleotide with phosphate, deoxyribose sugar, and nitrogenous base

#### 2. Classification of [[Nucleotide#Nitrogenous Bases|Nitrogenous Bases]]
The genetic message is entirely encoded by the sequence of the bases attached to the sugar-phosphate backbone. There are four principal nitrogenous bases in DNA, divided into two chemical classes:

| Class | Base Name | Abbreviation | Characteristics |
| :--- | :--- | :--- | :--- |
| **[[Purine\|Purines]]** | Adenine | A | Double-ring structure |
| | Guanine | G | Double-ring structure |
| **Pyrimidines**| Cytosine | C | Single-ring structure |
| | Thymine | T | Single-ring structure |

*Mnemonic for Purines:* **Pure As Gold** = **Pur**ines are **A**denine and **G**uanine.
*Mnemonic for Pyrimidines:* **Cut The Pie** = **C**ytosine and **T**hymine are **Py**rimidines.

#### 3. The Double Helix Structure
The DNA molecule is formed by two long polynucleotide strands that wrap around each other, creating the famous double helix. 

* **The Backbone:** The outer framework of each strand is composed of alternating phosphoric acid and deoxyribose molecules bound together by strong covalent bonds. 
* **The Rungs (Internal Connections):** The nitrogenous bases project inward from the sugar-phosphate backbone. The bases from one strand connect to the bases of the opposite strand, forming the "rungs" of the ladder. 
* **Complementary Base Pairing:** The two strands are held together by weak hydrogen bonds between the opposing bases. Due to their chemical structures, base pairing is highly specific:
  * **Adenine** *always* binds to **Thymine** (A-T) with two hydrogen bonds.
  * **Guanine** *always* binds to **Cytosine** (G-C) with three hydrogen bonds.
  * *Mnemonic for Base Pairing:* **A**pples in the **T**ree, **C**ars in the **G**arage.
* **Physical Dimensions:** The compact double helix structure is approximately **2.0 nm in thickness**. A full turn of the helix occurs every **3.4 nm**. Each full turn contains exactly **10 pairs of nucleotides**.
* **Grooves:** The twisting of the strands creates unequal spacing between the backbone spirals, forming a major groove and a minor groove, which act as vital binding sites for regulatory proteins and [[Cellular Activation#Transcription Factors|transcription factors]].

> [!warning] Diagram Alert
> double helix structure of DNA showing the sugar-phosphate backbone and complementary base pairing with major and minor grooves

#### 4. The [[Genetic Code]]
The ultimate function of the DNA molecule lies in its ability to store and pass on information. This is achieved through the genetic code.
* When the two strands of the double helix are separated (during [[Nucleus#Replication|replication]] or transcription), the sequence of the projecting purine and pyrimidine bases is exposed.
* **Codon (Triplet Code):** The genetic code is read in successive blocks of three bases, called a triplet or codon.
* Each codon directly specifies a single [[amino acid]] to be added to a growing polypeptide chain during protein synthesis.
* The sequence of multiple codons forms a [[Gene|gene]], which contains the exact amount of information necessary to specify a single complete protein molecule.

#### 5. Physiological Functions of DNA
* **Heredity:** As the primary component of the chromosome, it transmits genetic characteristics from parents to offspring.
* **Protein Synthesis Blueprint:** It possesses the precise information required for the synthesis of messenger RNA (mRNA) and all cellular proteins, including structural proteins and metabolic enzymes.
* **Cell Division:** It tightly controls cellular replication via [[mitosis]], ensuring that the exact copies of the genome are passed to newly formed daughter cells.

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
