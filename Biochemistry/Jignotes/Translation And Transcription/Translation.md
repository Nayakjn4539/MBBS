---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 739
---

# Translation

### Translation (Protein Biosynthesis)

Translation is the highly coordinated cellular process wherein the genetic message encoded within [[Transcription\|messenger RNA]] (mRNA) is decoded to synthesize a specific sequence of amino acids, forming a polypeptide chain. The process takes place in the [[cytoplasm]] and involves translating the 4-letter nucleotide language of [[nucleic acids]] into the 20-letter amino acid language of [[Protein|proteins]]. 

The direction of reading the mRNA transcript is strictly **5′ to 3′**, and the polypeptide chain is synthesized from the **N-terminal (amino-terminal)** to the **C-terminal (carboxyl-terminal)**.

---

### The [[Genetic Code]]

The genetic code is the set of rules by which information encoded in genetic material is translated into proteins. It consists of triplet nucleotide sequences called **codons**. 

*   **Total Codons:** 64 possible codons (4³ = 64).
*   **Sense Codons:** 61 codons specify amino acids.
*   **Nonsense/Stop Codons:** 3 codons act as termination signals. 

#### Characteristics of the Genetic Code
1.  **Triplet in Nature:** Each amino acid is specified by a sequence of three consecutive nucleotides.
2.  **Unambiguous (Specific):** A specific codon designates only one single amino acid.
3.  **Degenerate (Redundant):** Multiple codons can code for the same amino acid. (e.g., [[Serine]], [[Arginine]], and [[Leucine]] each have 6 codons). Only [[Methionine]] (AUG) and [[Tryptophan]] (UGG) are represented by a single codon.
4.  **Non-overlapping:** The sequence is read sequentially in discrete triplets from a fixed starting point, without sharing bases between adjacent codons.
5.  **Punctuation-free (Comma-less):** The code is read continuously without any spacers or skipped bases.
6.  **Universal:** The same codons specify the same amino acids in almost all species, from bacteria to humans. 
    *   *Exception:* In human [[mitochondria]], UGA codes for Tryptophan (instead of stop), AUA codes for Methionine (instead of [[Isoleucine]]), and CUA codes for [[Threonine]] (instead of Leucine).

#### Wobble Hypothesis
Proposed by Francis Crick, the Wobble phenomenon explains that the base-pairing between the 3rd nucleotide of the mRNA codon and the 1st nucleotide of the [[tRNA]] anticodon is not strictly regulated by standard Watson-Crick pairing. This allows a single tRNA to recognize multiple codons, explaining why the 61 sense codons can be read by fewer than 61 distinct tRNA species.

#### Start and Stop Codons
*   **Initiator Codon:** **AUG** is the universal start codon. It codes for Methionine in eukaryotes and N-formylmethionine in prokaryotes.
*   **Terminator Codons:** **UAA**, **UAG**, and **UGA**.

> **Mnemonic for Stop Codons:**
> *   **U A A** = **U** **A**re **A**way (Ochre)
> *   **U A G** = **U** **A**re **G**one (Amber)
> *   **U G A** = **U** **G**o **A**way (Opal)

---

### Components of the Translational Apparatus

1.  **Messenger RNA (mRNA):** Acts as the template conveying genetic information from DNA to the translation machinery.
2.  **Transfer RNA (tRNA):** Serves as the bilingual "adapter molecule" that translates codons into amino acids. It has an anticodon arm that base-pairs with the mRNA and a 3'-CCA acceptor arm that covalently binds the corresponding amino acid.
3.  **[[Ribosomes]]:** The ribonucleoprotein "factories" of protein synthesis. 
    *   *Prokaryotic Ribosomes:* 70S (comprising 30S and 50S subunits).
    *   *Eukaryotic Ribosomes:* 80S (comprising 40S and 60S subunits).
4.  **Aminoacyl-tRNA synthetases:** The enzymes responsible for accurately attaching the correct amino acid to its corresponding tRNA. They possess highly specific proofreading activity.

> [!warning] Diagram Alert
> Diagram illustrating the cloverleaf structure of a tRNA molecule showing the 3'-CCA acceptor stem, anticodon loop, D-loop, and TψC loop

---

### Steps of Protein Synthesis

#### Phase 1: Activation of Amino Acids
Before translation begins, amino acids must be activated and attached to their specific tRNA. 
*   This reaction is catalyzed by **Aminoacyl-tRNA synthetase**.
*   The amino acid is covalently linked to the 3'-adenosine of the CCA sequence at the tRNA acceptor stem.
*   **Energy cost:** Requires the hydrolysis of 1 [[Adenosine Triphosphate|ATP]] into AMP + PPi (equivalent to 2 high-energy phosphate bonds).

#### Phase 2: Initiation
Initiation ensures the ribosome properly aligns with the start codon on the mRNA.
*   **In Prokaryotes:** The 30S ribosomal subunit binds to a purine-rich region on the mRNA known as the **Shine-Dalgarno sequence**, located just upstream of the AUG start codon. The first amino acid brought in is N-formylmethionine.
*   **In Eukaryotes:** The 40S subunit (along with various eukaryotic initiation factors or eIFs) binds to the 5'-cap of the mRNA and scans downstream until it recognizes the start codon embedded within the **Kozak sequence**. The initiator amino acid is unmodified Methionine.
*   Initiation requires GTP hydrolysis and various Initiation Factors (IFs in prokaryotes, eIFs in eukaryotes).

#### Phase 3: Elongation
Elongation is a cyclic process involving the sequential addition of amino acids to the growing polypeptide chain. The ribosome contains three functional sites for tRNA:
1.  **A site (Aminoacyl site):** Binds the incoming incoming aminoacyl-tRNA.
2.  **P site (Peptidyl site):** Carries the tRNA holding the growing polypeptide chain.
3.  **E site (Exit site):** Harbors the deacylated tRNA before it exits the ribosome.

**Steps in Elongation Cycle:**
1.  **Decoding/Binding:** An incoming aminoacyl-tRNA enters the A site, facilitated by elongation factors (EF-Tu in prokaryotes; eEF1A in eukaryotes) and GTP hydrolysis.
2.  **Peptide Bond Formation:** The amino acid in the P site is transferred and bonded to the amino acid in the A site. This reaction is catalyzed by **peptidyl transferase**, which is fundamentally a **ribozyme** (the 23S rRNA in prokaryotes and 28S rRNA in eukaryotes).
3.  **Translocation:** The ribosome shifts exactly three nucleotides (one codon) along the mRNA in the 5′ to 3′ direction. This moves the uncharged tRNA to the E site, the peptidyl-tRNA to the P site, and leaves the A site empty for the next cycle. This requires **translocase** (EF-G in prokaryotes; eEF2 in eukaryotes) and another GTP.

> [!warning] Diagram Alert
> Flowchart demonstrating the Translation Elongation Cycle moving through the A, P, and E sites of the Ribosome

#### Phase 4: Termination
*   Termination occurs when one of the three stop codons (UAA, UAG, or UGA) enters the A site.
*   There are no tRNAs that recognize stop codons. Instead, **Release Factors** (RF1, RF2, RF3 in prokaryotes; eRF in eukaryotes) recognize the stop codons.
*   These factors trigger the peptidyl transferase to hydrolyze the bond between the completed polypeptide chain and the final tRNA, releasing the newly synthesized protein.
*   The ribosomal subunits then dissociate to be recycled.

---

### Energetics of Protein Synthesis

Translating genetic information is highly energy-dependent. The formation of a single peptide bond consumes **4 high-energy phosphate bonds**:
*   **2 ATP equivalents** are used during the activation of the amino acid (charging the tRNA).
*   **1 GTP** is hydrolyzed during the binding of the aminoacyl-tRNA to the A site (via EF-Tu/eEF1A).
*   **1 GTP** is hydrolyzed during the translocation of the ribosome (via EF-G/eEF2).

---

### Inhibitors of Translation

Many powerful antibiotics and toxins exert their biological effects by selectively inhibiting steps in protein synthesis. The structural differences between prokaryotic (70S) and eukaryotic (80S) ribosomes allow for selective toxicity.

| Inhibitor | Target / Mechanism of Action |
| :--- | :--- |
| **[[Antibacterials that Cause misreading of m-RNA\|Tetracycline]]** | Binds reversibly to the 30S subunit; prevents the binding of incoming aminoacyl-tRNA to the A site. |
| **[[Streptomycin]]** | Binds to the 30S subunit; interferes with initiation and causes misreading of the genetic code. |
| **[[Chloramphenicol]]** | Binds to the 50S subunit; competitively inhibits prokaryotic peptidyl transferase, preventing peptide bond formation. |
| **[[Erythromycin]] / [[Clindamycin]]** | Binds to the 50S subunit; inhibits the translocation step. |
| **Puromycin** | Structural analog of tyrosinyl-tRNA. Enters the A site and accepts the peptide chain, leading to premature termination (acts in both prokaryotes and eukaryotes). |
| **Cycloheximide** | Inhibits eukaryotic peptidyl transferase activity in the 60S ribosomal subunit. |
| **[[Diphtheriae toxin\|Diphtheria Toxin]]** | An exotoxin from *Corynebacterium diphtheriae*. Inactivates eukaryotic elongation factor 2 (eEF2) via ADP-ribosylation, halting mammalian protein synthesis completely. |

> **Mnemonic for Antibiotic Targets:**
> **"Buy AT 30, CELL at 50"**
> *   **AT 30S:** **A**minoglycosides (Streptomycin), **T**etracyclines
> *   **CELL at 50S:** **C**hloramphenicol, **E**rythromycin, **L**incomycin/Linezolid

---

### Post-translational Modifications

Following translation, the linear polypeptide is generally not biologically active until it folds into its native 3D conformation (often assisted by chaperones) and undergoes various covalent modifications. Common modifications include:
*   **Proteolytic Cleavage:** Trimming of pro-enzymes or removal of signal sequences.
*   **Covalent Additions:** Hydroxylation, glycosylation, phosphorylation, methylation, or lipidation.
*   **Protein Degradation Targeting:** Addition of [[ubiquitin]] tags misfolded or short-lived proteins for destruction by the [[proteasome]].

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
