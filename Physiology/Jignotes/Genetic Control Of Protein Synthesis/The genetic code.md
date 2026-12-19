---
status: pending
tags: []
subject: Physiology
topic: Genetic Control Of Protein Synthesis
up: 29
---

# The genetic code

### Overview of the Genetic Code
The [[genetic code]] is the set of rules utilized by living cells to translate information encoded within genetic material ([[DNA]] or RNA sequences) into [[Protein|proteins]]. The genetic message is encoded by the sequence of purines and pyrimidines located within the nucleotide chains of the DNA. Through the processes of [[transcription]] and [[translation]], this code ultimately dictates the exact sequence of [[amino acids]] required to synthesize a specific polypeptide chain.

> [!warning] Diagram Alert
> Flowchart showing DNA transcription to mRNA and translation to a polypeptide chain, highlighting codons and anticodons

### Structure of the Genetic Code
The foundational unit of the genetic code is the **codon**. 
*   The code is structured in successive "triplets" of bases. 
*   Each sequence of three consecutive nucleotide bases on a messenger RNA (mRNA) strand forms one codon.
*   Each codon specifically corresponds to a single, specific [[amino acid]] to be added to a growing protein molecule.
*   *Example:* The codon **CCG** translates to the amino acid proline, **UCU** translates to serine, and **GAA** translates to glutamic acid.

### Start and Stop Signals
Certain codons do not simply code for structural amino acids but instead serve as essential punctuation marks for protein synthesis.

*   **Start Codon:** The initiation of translation on the ribosome almost universally begins with the codon **AUG**. This triplet codes for the amino acid methionine, setting the reading frame for the entire sequence.
*   **Stop Codons:** There are three specific triplets that do not code for any amino acids. Instead, they act as termination signals (also called **nonsense codons**) that instruct the ribosome to release the newly formed polypeptide chain. These are **UAA**, **UAG**, and **UGA**.

> **Mnemonic for Stop Codons:**
> *   **UAA** = **U** **A**re **A**way
> *   **UAG** = **U** **A**re **G**one
> *   **UGA** = **U** **G**o **A**way

### Key Properties of the Genetic Code
The genetic code exhibits several highly conserved physiological and biochemical characteristics:

| Feature | Description |
| :--- | :--- |
| **Triplet Nature** | Three consecutive nucleotide bases form one codon that specifies one amino acid. |
| **Degeneracy (Redundancy)** | Most of the 20 common amino acids are represented by more than one codon. Because there are 64 possible triplet combinations and only 20 amino acids, multiple codons can translate into the same amino acid. |
| **Unambiguous (Specific)** | A specific codon will always code for the *same* amino acid, ensuring precision in protein synthesis. |
| **Non-overlapping** | The code is read sequentially in successive triplets without any overlapping of bases between adjacent codons. |
| **Commaless** | There are no gaps, spaces, or "commas" between codons; the mRNA sequence is read continuously from the start codon to the stop codon. |
| **Universality** | The code is essentially identical across all living organisms, from bacteria to humans, with very few minor exceptions (e.g., in [[mitochondrial DNA]]). |

### Decoding the Message: The Role of tRNA
The translation of the genetic code requires an adapter molecule to match the mRNA sequence to the correct amino acids. This is achieved by **transfer RNA ([[tRNA]])**. 

*   **The Anticodon:** Each tRNA molecule contains a highly specific triplet of nucleotide bases known as an anticodon.
*   **Mechanism of Pairing:** The anticodon is exactly complementary to a specific codon located on the mRNA strand. 
*   During translation, the anticodon bases of the tRNA pair loosely via hydrogen bonding with the codon bases of the mRNA inside the ribosome. This precise matching ensures that the respective amino acids are lined up in the exact sequential order dictated by the original DNA blueprint.

> [!warning] Diagram Alert
> Illustration of a tRNA molecule showing its cloverleaf structure, the amino acid attachment site, and the anticodon loop pairing with an mRNA codon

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
