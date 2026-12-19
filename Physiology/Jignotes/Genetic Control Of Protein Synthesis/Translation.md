---
status: pending
tags: []
subject: Physiology
topic: Genetic Control Of Protein Synthesis
up: 32
---
# Translation

### Translation: Formation of Proteins on the Ribosomes

Translation is the fundamental biological process by which the genetic message carried by [[Transcription|messenger RNA]] (mRNA) is decoded to synthesize a specific polypeptide chain consisting of a precise sequence of [[amino acids]]. This process takes place on the [[ribosomes]] within the cell cytoplasm or on the rough endoplasmic reticulum.

#### Key Components of Translation

*   **Messenger RNA (mRNA):** Carries the genetic code in the form of triplets of nucleotide bases called codons.
*   **Transfer RNA (tRNA):** A cloverleaf-shaped RNA molecule that acts as a bridge. It contains an anticodon that pairs with the mRNA codon and carries the specific [[amino acid]] corresponding to that codon.
*   **Ribosomes:** The physical "manufacturing plants" where protein synthesis occurs. They are composed of ribosomal RNA (rRNA) and approximately 75 different proteins, organized into a small subunit (40S) and a large subunit (60S).
*   **Amino acids:** The fundamental building blocks of proteins, which are activated by combining with an enzyme and adenosine monophosphate (AMP) in the cytoplasm before attaching to their respective tRNA.

#### Steps of the Translation Process

**1. Initiation**
*   The process begins when a molecule of mRNA comes into contact with a ribosome.
*   The ribosome attaches to a predetermined end of the mRNA molecule, specified by an appropriate sequence of RNA bases known as the chain-initiating codon.
*   The starting codon is typically **AUG**, which codes for the amino acid [[methionine]].

**2. Elongation**
*   As the mRNA travels through the ribosome, the ribosome "reads" the codons of the mRNA sequentially, much like a tape passing through the playback head of a tape recorder.
*   Activated amino acids bound to their specific [[tRNA]] molecules are brought to the ribosome.
*   The anticodon of the tRNA loosely binds by hydrogen bonding to the complementary codon on the mRNA.
*   This ensures that the amino acids are aligned in the exact sequence dictated by the genetic code.
*   Peptide bonds are formed between adjacent amino acids, lengthening the growing polypeptide chain one amino acid at a time. 
*   The empty tRNA is then released back into the [[cytoplasm]] to be reused.

**3. Termination**
*   The elongation process continues until a stop codon (also known as a chain-terminating codon) slips past the ribosome.
*   The stop codons do not code for any amino acids and signal the end of the protein molecule.
*   Upon reaching a stop codon, the completed protein molecule is released from the ribosome into the cytoplasm.

> **Mnemonic for Stop Codons:**
> *   **UAA**: **U** **A**re **A**nnoying
> *   **UAG**: **U** **A**re **G**one
> *   **UGA**: **U** **G**o **A**way

> [!warning] Diagram Alert
> Physical structure of the ribosomes demonstrating their functional relationship to messenger RNA, transfer RNA, and the growing polypeptide chain during translation

#### Polyribosomes
*   A single mRNA molecule is typically large enough to accommodate multiple ribosomes simultaneously. 
*   As one ribosome moves along the mRNA, another can attach at the starting end.
*   This aggregation of a single mRNA chain along with its collection of active ribosomes is called a polyribosome or polysome.
*   This allows for the rapid and simultaneous synthesis of multiple copies of the same protein molecule. An mRNA chain is generally reused about 10 times before it is degraded.

#### Translation on the Rough Endoplasmic Reticulum (RER)
While some proteins (like cytoplasmic enzymes) are synthesized by free ribosomes in the cytoplasm, proteins destined for secretion, insertion into the [[cell membrane]], or incorporation into [[lysosomes]] are synthesized on the rough endoplasmic reticulum.

1.  **Signal Peptide:** The synthesis of these proteins begins with a 15- to 30-amino acid sequence at the N-terminus known as the signal peptide.
2.  **Arrest of Translation:** The signal peptide emerges from the ribosome and binds to a signal recognition particle (SRP). The SRP temporarily arrests further translation.
3.  **Docking to the ER:** The SRP-ribosome complex binds to a translocon (a pore made of Sec61 proteins) on the membrane of the rough endoplasmic reticulum.
4.  **Extrusion and Cleavage:** Translation resumes, and the growing polypeptide chain is extruded directly into the cavity of the [[endoplasmic reticulum]]. An enzyme called signal peptidase cleaves the signal peptide from the rest of the protein while synthesis is still ongoing.

> [!warning] Diagram Alert
> Translation of a protein into the endoplasmic reticulum according to the signal hypothesis, showing the role of the signal recognition particle and the translocon

#### Clinical Significance
Understanding the mechanism of translation is crucial in pharmacology. Many classes of antibiotics (such as macrolides, tetracyclines, and aminoglycosides) exert their bactericidal or bacteriostatic effects by specifically targeting and inhibiting steps of bacterial protein synthesis on bacterial ribosomes without significantly affecting mammalian ribosomes.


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
