---
status: pending
tags: []
subject: Physiology
topic: Genetic Control Of Protein Synthesis
up: 31
---

# Types of RNA

### Genetic Control of Protein Synthesis: Types of RNA

The process of gene expression involves the transfer of information from [[DNA]] to RNA via [[transcription]], and subsequently from RNA to proteins via [[translation]]. While DNA stores the blueprint for all cellular functions, various forms of [[ribonucleic acid]] (RNA) are the actual executors of protein synthesis. 

RNA differs from DNA because it is single-stranded, utilizes uracil instead of thymine, and contains the sugar ribose rather than deoxyribose. The major types of RNA involved in protein synthesis and gene regulation are detailed below.

#### 1. [[Types of RNA|Messenger RNA]] (mRNA)
mRNA is a long, single-stranded molecule suspended in the [[cytoplasm]] that carries the [[genetic code]] from the [[nucleus]] to the [[ribosomes]]. 
*   **Synthesis and Processing:** It is initially transcribed as precursor messenger RNA (pre-mRNA), a large, immature strand containing both coding segments ([[exons]]) and non-coding segments ([[introns]]). Post-transcriptional modification involves capping, addition of a poly(A) tail, and splicing out of introns to form mature mRNA.
*   **Structure:** It consists of hundreds to thousands of RNA nucleotides.
*   **Function:** It acts as a template directing the specific assembly of [[amino acids]] into polypeptide chains. 
*   **Codons:** The genetic message within mRNA is organized into triplets of nitrogenous bases called codons (e.g., CCG, UCU, GAA). Each codon specifies a single [[amino acid]] or signals the start (e.g., AUG) or stop (e.g., UGA, UAA, UAG) of protein synthesis.

#### 2. Transfer RNA ([[tRNA]])
tRNA is essential for transporting activated amino acids to the ribosomes to be assembled into a protein molecule.
*   **Structure:** It is a relatively small molecule containing only about 80 nucleotides, folded into a characteristic cloverleaf configuration. 
*   **Binding Sites:** One end of the tRNA molecule contains an adenylic acid residue where a specific amino acid attaches. The opposite end (the bottom of the cloverleaf) contains an anticodon.
*   **Mechanism of Action:** The anticodon is a highly specific triplet of nucleotide bases that loosely binds by hydrogen bonding to a complementary codon on the mRNA. This ensures that amino acids are aligned in the exact sequence dictated by the genetic code.

> [!warning] Diagram Alert
> illustration of a cloverleaf transfer rna molecule showing the amino acid attachment site at one end and the anticodon loop at the other

#### 3. Ribosomal RNA (rRNA)
rRNA is the structural and enzymatic core of the ribosome, the physical manufacturing plant for [[Protein|proteins]].
*   **Synthesis:** rRNA is synthesized within the nucleolus of the cell.
*   **Composition:** rRNA constitutes approximately 60% of the ribosome, with the remaining 40% comprised of about 75 different structural proteins and [[Enzyme|enzymes]].
*   **Function:** Along with these proteins, rRNA forms the large (60S) and small (40S) ribosomal subunits in eukaryotes. It provides the physical framework where mRNA and tRNA interact during translation and catalyzes the formation of peptide bonds between amino acids.

#### 4. Additional Regulatory and Processing RNAs
Beyond the three primary RNAs directly involved in translation, the cell utilizes other RNAs for processing and [[genetic regulation]]:
*   **Small nuclear RNA (snRNA):** This RNA is responsible for directing the splicing of pre-mRNA to form the mature mRNA. It acts as a major component of spliceosomes.
*   **MicroRNAs (miRNA):** These are single-stranded RNA molecules measuring 21 to 23 nucleotides in length. They negatively regulate gene expression by binding to complementary regions of mRNA, promoting its degradation or repressing its translation prior to processing by the ribosome.
*   **Small interfering RNA ([[siRNA]]):** Also known as silencing RNA, these are short, double-stranded RNA molecules (20 to 25 nucleotides). Once in the cytoplasm, they activate the RNA-induced silencing complex (RISC silencing complex) to block the translation of specific mRNAs.

> [!warning] Diagram Alert
> flowchart showing the overall process of transcription in the nucleus to translation in the cytoplasm highlighting the roles of mrna trna and rrna

### Summary of Major RNA Types

| Type of RNA | Primary Site of Synthesis | Core Function in Gene Expression |
| :--- | :--- | :--- |
| **mRNA** | Nucleus | Carries the genetic code (as codons) from DNA to the ribosome to dictate the amino acid sequence. |
| **tRNA** | Nucleus | Transports specific amino acids to the ribosome and matches them to mRNA using its anticodon. |
| **rRNA** | Nucleolus | Forms the structural framework and catalytic center of the ribosome for assembling polypeptide chains. |
| **snRNA** | Nucleus | Directs the splicing of introns out of pre-mRNA to create mature mRNA. |
| **miRNA / siRNA** | Nucleus | Modulates post-transcriptional modification by silencing or degrading targeted mRNA. |

> **Mnemonic for the 3 main types of RNA:**
> Think of a delivery system:
> **m**RNA is the **M**essage (The instructions for the order).
> **t**RNA is the **T**axi (Transports the goods/amino acids).
> **r**RNA is the **R**oom (The ribosome where the package is built).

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
