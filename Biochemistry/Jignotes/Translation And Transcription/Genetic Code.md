---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 747
---
### The Genetic Code

The genetic code acts as a highly specific "dictionary" that translates the 4-letter nucleotide sequence of [[Transcription|messenger RNA]] (mRNA) into the 20-letter amino acid sequence of proteins during [[translation]]. 

> [!warning] Diagram Alert
> Chart showing the standard 64-codon genetic code table mapping nucleotide triplets to their respective amino acids

#### Structure of a Codon
*   **Definition**: A codon is a triplet of adjacent nucleotide bases on the mRNA strand that specifies a single amino acid.
*   **Directionality**: Codons are always written and read in the **5' to 3' direction**.
*   **Total Codons**: Since there are 4 different nucleotide bases (Adenine, Guanine, Cytosine, Uracil) read in groups of 3, there are 4³ = **64 possible codons**.
*   **Coding vs. Non-coding**:
    *   **61 codons** code for the 20 standard [[amino acids]].
    *   **3 codons** do not code for any amino acid and act as termination signals.

#### Start and Stop Codons
| Type | Codons | Function / Amino Acid Coded |
| :--- | :--- | :--- |
| **Start Codon** | **AUG** | Initiates translation. Codes for **[[Methionine]]** in eukaryotes and **N-formylmethionine** in prokaryotes. |
| **Stop Codons** (Nonsense Codons) | **UAA** (Ochre)<br>**UAG** (Amber)<br>**UGA** (Opal) | Terminates protein synthesis. They do not code for any amino acids and are recognized by release factors rather than [[tRNA]]. |

*Mnemonic for Stop Codons:*
*   **UAA** = **U** **A**re **A**way
*   **UAG** = **U** **A**re **G**one
*   **UGA** = **U** **G**o **A**way

---

### Salient Features of the Genetic Code

**1. Specificity (Unambiguous)**
A specific codon always codes for the *same* specific amino acid. There is no ambiguity in the translation machinery. For example, UGG exclusively codes for [[Tryptophan]].

**2. Degeneracy (Redundancy)**
While one codon dictates only one amino acid, a single amino acid can be coded by *more than one* codon. 
*   **Highly degenerate**: [[Arginine]], [[Leucine]], and [[Serine]] are each specified by **6 different codons**.
*   **Exceptions**: Methionine (AUG) and Tryptophan (UGG) are the only two amino acids specified by just a **single codon**.
*   Degeneracy usually occurs at the 3rd nucleotide position of the codon, effectively minimizing the deleterious impact of point mutations.

**3. Non-overlapping and Commaless**
The code is read continuously from a fixed starting point as a continuous sequence of bases, taken three at a time. There is no punctuation, spacer bases, or overlapping between consecutive codons. 
*   *Example*: The sequence AUGUCUCCA is read strictly as AUG, UCU, CCA.

**4. Universality**
The genetic code is highly conserved and virtually identical across all species, from bacteria to humans. However, there are a few notable exceptions, particularly within human [[mitochondrial DNA]] (mtDNA).

**Exceptions to Universality in Human Mitochondria:**
| Codon | Normal Nuclear Code | Mitochondrial Code |
| :--- | :--- | :--- |
| **UGA** | Stop Codon | **Tryptophan** |
| **AUA** | [[Isoleucine]] | **Methionine** |
| **AGA**, **AGG** | Arginine | **Stop Codons** |

---

### The Wobble Hypothesis

Proposed by Francis Crick, the [[Translation#Wobble Hypothesis|Wobble Hypothesis]] explains the degeneracy of the genetic code and why cells do not require 61 different tRNA molecules to read all 61 amino-acid-coding codons (a minimum of 32 tRNAs suffices).

*   **Mechanism**: The pairing between the **first two bases** of the mRNA codon and the anticodon is strict and follows standard Watson-Crick base-pairing rules. However, the pairing at the **third base of the codon** (the 3' end of the codon and the 5' end of the anticodon) is less stringent, or "wobbly."
*   **Significance**: This flexibility allows a single tRNA molecule to recognize and bind to multiple different codons that specify the same amino acid, increasing the efficiency of translation and providing resistance against minor genetic mutations.

> [!warning] Diagram Alert
> Illustration showing a tRNA anticodon base-pairing with an mRNA codon, highlighting the strict pairing at positions 1 and 2, and the relaxed "wobble" pairing at position 3

---

### Clinical Correlations: Mutations Altering the Genetic Code

Alterations in the genetic sequence (mutations) change how the genetic code is read, directly impacting protein structure and function.

#### Point Mutations (Base Substitutions)
*   **Silent Mutation**: The altered codon still codes for the *same* amino acid due to code degeneracy (usually a 3rd base change). The resulting protein is completely normal.
*   **[[DNA repair Mechanisms|Missense Mutation]]**: The altered codon codes for a *different* amino acid. 
    *   *Example*: **[[Sickle cell anemia]]** arises from a missense mutation in the β-globin gene, where a single nucleotide change (GAG → GUG) substitutes glutamic acid with valine.
*   **Nonsense Mutation**: The altered codon becomes a premature stop codon (UAA, UAG, or UGA), leading to a truncated, typically non-functional protein.

#### Frameshift Mutations
*   Insertion or deletion of nucleotides that are *not in multiples of three*.
*   This alters the entire reading frame downstream of the mutation, completely garbling the subsequent amino acid sequence and usually generating a premature stop codon.
*   *Note on in-frame deletions*: If exactly 3 nucleotides are deleted, the reading frame remains intact, but the protein loses one amino acid. 
    *   *Example*: **[[Cystic fibrosis]]** is most commonly caused by the **ΔF508 mutation**, an in-frame deletion of 3 nucleotides that removes a single [[phenylalanine]] residue, causing the CFTR protein to misfold and be degraded by the [[proteasome]].

#### Trinucleotide Repeat Expansions
*   An abnormal amplification of a specific three-base tandem repeat within a gene.
*   *Example*: **[[Huntington's Disease|Huntington disease]]** is caused by an expansion of the **CAG** triplet (coding for [[glutamine]]) in the huntingtin gene. The resulting polyglutamine tract leads to a toxic, misfolded protein that aggregates in neurons.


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
