---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 64
---

# Primary structure of proteins and amino acid sequence analysis

### Primary Structure of Proteins

The primary structure of a protein refers to the linear sequence of [[amino acids]] linked together by covalent peptide bonds. It is the most basic level of protein organization but holds the fundamental blueprint for the entire molecule.

*   **Directionality:** The sequence is always written and read from the free N-terminal (amino-terminal) end on the left to the free C-terminal (carboxy-terminal) end on the right. 
*   **Genetic Determination:** The unique sequence of amino acids is dictated by the specific sequence of codons in the corresponding [[Gene|gene]] (DNA).
*   **Significance:** The primary structure dictates all higher levels of organization (secondary structure, tertiary structure, and quaternary structure) and inherently determines the protein's biological function.
*   **Clinical Relevance:** Any alteration or mutation in the primary structure can lead to a loss of functional capacity or disease. A classic example is [[Sickle cell anemia]], where a single glutamate residue is replaced by a [[valine]] residue in the beta chain of [[hemoglobin]] (HbS).

> [!warning] Diagram Alert
> linear sequence of amino acids connected by peptide bonds showing N-terminal and C-terminal ends

#### Characteristics of the Peptide Bond
*   Formed by the condensation of the alpha-carboxyl group of one amino acid and the alpha-amino group of another, with the release of a water molecule.
*   It has **partial double bond character**, making it rigid and planar.
*   It prevents free rotation around the bond, providing stability to the protein backbone.
*   It almost exclusively exists in the *trans* configuration to minimize steric hindrance between bulky side chains.

---

### Amino Acid Sequence Analysis

To understand a protein's function, its precise amino acid sequence must be deciphered. Sequencing large polypeptides is complex and involves breaking the protein down into smaller, manageable fragments, sequencing those fragments, and then determining their correct order.

#### 1. Determination of the N-Terminal Amino Acid
Identifying the N-terminal amino acid helps establish the number of distinct polypeptide chains in a protein. 

*   **Sanger's reagent (1-Fluoro-2,4-dinitrobenzene or FDNB):** Binds to the free amino group to form a yellow 2,4-dinitrophenyl derivative. Frederick Sanger used this to determine the primary structure of [[insulin]], the first protein ever fully sequenced.
*   **Edman's reagent (Phenylisothiocyanate or PITC):** Binds to the N-terminal amino acid, which is then cleaved off as a phenylthiohydantoin (PTH) derivative. 
    *   *Advantage:* It removes only one amino acid at a time without destroying the rest of the polypeptide chain, allowing for sequential cleavage. This principle is utilized in an automated machine called a sequenator.
*   **Dansyl chloride:** Reacts with the N-terminal amino group to yield highly fluorescent derivatives, offering a highly sensitive method for identification.

#### 2. Determination of the C-Terminal Amino Acid
*   **Carboxypeptidase:** An exopeptidase enzyme used to sequentially cleave amino acids from the C-terminal end.
    *   *Carboxypeptidase A:* Cleaves C-terminal aromatic and aliphatic amino acids.
    *   *Carboxypeptidase B:* Cleaves C-terminal basic amino acids (e.g., [[Lysine]], [[Arginine]]).

#### 3. Cleavage of the Polypeptide Chain
Because sequencing methods like Edman degradation are only effective for short peptides (up to 30-50 residues), large proteins must be cleaved at specific sites using specific chemicals or enzymes.

| Cleavage Agent | Type | Target Site (Cleaves on the Carboxyl Side of) |
| :--- | :--- | :--- |
| **[[Trypsin]]** | Enzyme | Basic amino acids (Arginine, Lysine) |
| **Chymotrypsin** | Enzyme | Bulky nonpolar / Aromatic amino acids ([[Phenylalanine]], [[Tyrosine]], [[Tryptophan]], [[Leucine]], [[Methionine]]) |
| **Cyanogen bromide (CNBr)** | Chemical | Methionine |

> **Mnemonic:** 
> *   *â€œTryp trips on basic thingsâ€* - Trypsin cleaves the basic amino acids Arginine and Lysine.
> *   *â€œChymo likes the aromaticsâ€* - Chymotrypsin cleaves aromatic ring-containing amino acids.

#### 4. Mass Spectrometry in Sequencing
Modern protein sequencing heavily relies on Mass Spectrometry, which has largely replaced traditional chemical methods due to its speed and sensitivity.

*   **Principle:** Identifies molecules based on their **mass-to-charge (m/z) ratio**.
*   Since the molecular mass of almost every amino acid is unique (exceptions being leucine vs. [[isoleucine]] and [[glutamine]] vs. lysine), the sequence can be reconstructed from the masses of its peptide fragments.
*   **Tandem mass spectrometry (MS/MS):** Uses two mass spectrometers in series. The first separates the peptide fragments, and the second further breaks them down to determine the exact sequence of amino acids within each fragment. It is the most powerful tool currently available for protein identification and screening for metabolic disorders.

> [!warning] Diagram Alert
> flowchart showing the steps of protein sequencing from purification and chain separation to specific cleavage, Edman degradation, and sequence overlap reconstruction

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
