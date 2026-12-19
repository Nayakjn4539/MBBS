---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 746
---

# tRNA

### Transfer RNA (tRNA)

## General Characteristics
*   **Alternative Names:** Also known as soluble RNA (sRNA) due to its highly soluble nature in the [[cytoplasm]].
*   **Proportion:** Constitutes approximately 15% of the total cellular RNA. 
*   **Size:** Relatively small, consisting of 73 to 95 nucleotides with a molecular weight ranging from 22,000 to 37,000 Daltons.
*   **Species Diversity:** The human cytoplasmic [[translation]] system possesses 31 distinct tRNA species, whereas the mitochondrial system has 22 tRNA species. 
*   **Transcription:** Synthesized in the [[nucleus]] by RNA Polymerase III.

## Synthesis and Post-Transcriptional Processing
Newly transcribed primary tRNA precursors undergo extensive post-transcriptional modifications to become mature, functional molecules:
1.  **Cleavage:** Removal of the 5' leader sequence.
2.  **Splicing:** Removal of [[introns]].
3.  **CCA Addition:** Replacement of the 3' terminal UU sequence with a specific CCA nucleotide sequence.
4.  **Base Modification:** Heavy modification of standard bases into unusual bases (e.g., pseudouridine, dihydrouracil, hypoxanthine, and highly methylated bases).

## Structural Organization of tRNA

> [!warning] Diagram Alert
> Cloverleaf secondary structure of tRNA detailing the 3' CCA Acceptor stem, DHU loop, Anticodon loop, Variable extra arm, and TÏˆC loop.

### Secondary Structure (The Cloverleaf Model)
The secondary structure of tRNA resembles a cloverleaf, characterized by extensive internal Watson-Crick base pairing that forms distinct stems and non-base-paired loops. 

| Structural Arm | Key Characteristics & Composition | Primary Function |
| :--- | :--- | :--- |
| **Acceptor Arm** | Located at the 3' end, featuring a 7-base pair stem and an unpaired 3'-CCA terminal sequence. | The 3'-OH group forms an ester bond with the carboxyl group of a specific [[amino acid]], carrying it to the ribosome. |
| **Anticodon Arm** | Situated opposite the acceptor arm; contains a 7-nucleotide loop with a specific 3-nucleotide anticodon. | Base-pairs with the complementary mRNA codon in an antiparallel orientation to ensure accurate translation. |
| **DHU Arm** | Contains the unusual modified base dihydrouracil (DHU). | Acts as the specific recognition and binding site for the aminoacyl-tRNA synthetase enzyme. |
| **TÏˆC Arm (Pseudouridine Arm)** | Contains the sequence ribothymidine (T), pseudouridine (Ïˆ), and cytidine (C). | Facilitates the binding of the aminoacyl-tRNA complex to the ribosome surface to form the initiation complex. |
| **Variable Arm (Extra Arm)** | Located between the TÏˆC arm and the anticodon arm; highly variable in length. | Determines the classification of tRNA (Class I has 3-5 base pairs; Class II has 13-21 base pairs). |

### Tertiary Structure (The L-Shape)
While the secondary structure resembles a flat cloverleaf, additional non-Watson-Crick hydrogen bonds cause the molecule to fold into a compact, three-dimensional **L-shaped tertiary structure**. The anticodon and the amino acid-acceptor sites are positioned at opposite, extreme ends of this L-shaped molecule.

## Functional Role in Translation (The Adapter Molecule)

The tRNA bridges the physical and conceptual gap between the nucleotide language of mRNA and the amino acid sequence of [[Protein|proteins]], functioning as an essential adapter molecule.

### 1. Amino Acid Activation (Charging of tRNA)
*   The activation of [[amino acids]] requires their specific enzymatic attachment to tRNA, creating an aminoacyl-tRNA.
*   This is catalyzed by aminoacyl-tRNA synthetase, utilizing [[Adenosine Triphosphate|ATP]] for energy.
*   The amino acid attaches precisely to the 3'-CCA end of the acceptor arm.

### 2. Codon-Anticodon Interaction
*   The anticodon triplet sequence recognizes and binds to a specific three-nucleotide mRNA codon.
*   This binding is strictly **antiparallel** and complementary (e.g., if the mRNA codon is UUU, the tRNA anticodon is AAA, delivering the amino acid [[phenylalanine]]).
*   **Wobble Hypothesis:** The base pairing at the 3rd nucleotide position of the mRNA codon and the 1st position of the anticodon is less strictly regulated (wobbling), explaining how a minimum of 32 tRNA species can effectively translate all 61 amino-acid-coding codons.

> **Mnemonic for tRNA Arms & Functions:**
> *   **A**cceptor arm = **A**ccepts the **A**mino Acid
> *   **D**HU arm = **D**etects the enzyme (aminoacyl-tRNA synthetase)
> *   **A**nticodon arm = **A**ligns with mRNA
> *   **T**ÏˆC arm = **T**ethers to the ribosome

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
