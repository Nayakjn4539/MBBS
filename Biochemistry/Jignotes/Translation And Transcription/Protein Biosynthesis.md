---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 745
---

# Protein Biosynthesis

### **Overview of Protein Biosynthesis ([[Translation]])**
Translation is the highly coordinated cellular process in which the genetic information carried by mRNA is decoded to synthesize a specific sequence of amino acids, forming a polypeptide chain or [[Protein|protein]]. It represents the final step in the central dogma of molecular biology (DNA $\rightarrow$ RNA $\rightarrow$ Protein).

> [!warning] Diagram Alert
> Flowchart showing the central dogma of molecular biology from DNA replication to transcription and finally translation

### **Components Required for Translation**
The protein synthesis machinery operates primarily in the [[cytoplasm]] (on free [[ribosomes]] or those attached to the rough endoplasmic reticulum). The essential components include:
*   **[[Types of RNA|Messenger RNA]] (mRNA)**: Serves as the template carrying the genetic code.
*   **Transfer RNA ([[tRNA]])**: Acts as the adapter molecule that brings specific [[amino acids]] to the ribosome. It contains an anticodon that pairs with the mRNA codon.
*   **Ribosomes**: The nucleoprotein factories where translation occurs. 
    *   **Eukaryotes**: 80S ribosome (composed of 40S small and 60S large subunits).
    *   **Prokaryotes**: 70S ribosome (composed of 30S small and 50S large subunits).
*   **Amino acids**: The 20 standard building blocks of proteins.
*   **Aminoacyl-tRNA synthetases**: Highly specific enzymes that attach the correct amino acid to its corresponding tRNA.
*   **Energy Sources**: [[Adenosine Triphosphate|ATP]] (for amino acid activation) and GTP (for initiation, elongation, and translocation).
*   **Protein Factors**: Specific initiation factors, elongation factors, and release factors.

### **The Genetic Code**
The [[genetic code]] is a dictionary that translates the 4-letter language of [[nucleic acids]] into the 20-letter language of proteins. The genetic information is read in groups of three nucleotides called a codon.
*   **Total Codons**: 64 codons. 61 code for amino acids, and 3 are stop codons (nonsense codons).
*   **Start Codon**: **AUG** (codes for [[methionine]] in eukaryotes and N-formylmethionine in prokaryotes).
*   **Stop Codons**: **UAA**, **UAG**, **UGA**. These do not code for any amino acid and terminate translation.
    > *Mnemonic for Stop Codons:* 
    > **UAA**: **U** **A**re **A**way
    > **UAG**: **U** **A**re **G**one
    > **UGA**: **U** **G**o **A**way

#### **Salient Features of the Genetic Code**
1.  **Universal**: The same codons code for the same amino acids in almost all species (with minor exceptions in [[mitochondrial DNA]]).
2.  **Unambiguous (Specific)**: A specific codon always codes for only one specific amino acid.
3.  **Degenerate (Redundant)**: A single amino acid can be coded by multiple different codons (e.g., [[leucine]] and [[arginine]] have 6 codons each).
4.  **Non-overlapping & Comma-less**: The code is read continuously from a fixed starting point without punctuation or overlapping between adjacent codons.
5.  **[[Translation#Wobble Hypothesis|Wobble Hypothesis]]**: Proposed by Francis Crick, it states that the base pairing between the 3rd nucleotide of the mRNA codon and the 1st nucleotide of the tRNA anticodon is not strictly governed by Watson-Crick rules. This allows a single tRNA to recognize multiple codons, explaining degeneracy.

### **Stages of Protein Biosynthesis**

#### **1. Activation of Amino Acids (Charging of tRNA)**
*   Occurs in the cytosol.
*   Amino acids are covalently attached to the 3'-CCA end of their specific tRNA.
*   Catalyzed by **aminoacyl-tRNA synthetase**.
*   **Reaction**: Amino Acid + tRNA + ATP $\rightarrow$ Aminoacyl-tRNA + Adenosine monophosphate + Pyrophosphate (PPi).
*   *Note*: This step consumes 2 high-energy phosphate bonds (ATP to AMP).

#### **2. Initiation**
*   **Formation of the Initiation Complex**: The small ribosomal subunit binds to the mRNA.
    *   In prokaryotes, this relies on the **Shine-Dalgarno sequence** located upstream of the start codon.
    *   In eukaryotes, the small subunit recognizes the 5' cap of the mRNA and scans for the start codon embedded within the **Kozak sequence**.
*   The initiator tRNA (carrying methionine) binds to the **P site** (Peptidyl site) of the ribosome, pairing with the AUG start codon.
*   The large ribosomal subunit binds to complete the initiation complex. This process is mediated by initiation factors (e.g., eIFs in eukaryotes) and requires the hydrolysis of GTP.

#### **3. Elongation**
A cyclical process involving three major steps:
1.  **Binding of new Aminoacyl-tRNA**: The next charged tRNA enters the **A site** (Aminoacyl site) according to the mRNA codon. Requires elongation factors (EF-Tu in prokaryotes, eEF1A in eukaryotes) and GTP.
2.  **Peptide bond formation**: The alpha-amino group of the amino acid in the A site nucleophilically attacks the carboxyl group of the amino acid in the P site. 
    *   Catalyzed by **peptidyl transferase**.
    *   *Crucial Fact*: Peptidyl transferase is an RNA enzyme (a **ribozyme**) residing in the large ribosomal subunit (23S rRNA in prokaryotes, 28S rRNA in eukaryotes). No additional ATP/GTP is required for this specific enzymatic cleavage/joining.
3.  **Translocation**: The ribosome shifts exactly three nucleotides (one codon) forward along the mRNA in the 5' $\rightarrow$ 3' direction.
    *   The uncharged tRNA moves from the P site to the **E site** (Exit site) and is released.
    *   The growing peptidyl-tRNA moves from the A site to the P site, leaving the A site empty for the next incoming tRNA.
    *   Requires elongation factors (EF-G in prokaryotes, eEF2 in eukaryotes) and GTP.

#### **4. Termination**
*   Occurs when a stop codon (UAA, UAG, or UGA) enters the A site.
*   There are no tRNAs for stop codons. Instead, they are recognized by **release factors** (RFs).
*   The release factor triggers the peptidyl transferase to hydrolyze the bond between the polypeptide chain and the tRNA in the P site.
*   The newly synthesized protein is released, and the ribosomal subunits dissociate from the mRNA.

> [!warning] Diagram Alert
> Schematic representation of the translation process showing the ribosome, mRNA, tRNAs, A, P, and E sites, and the growing polypeptide chain

### **Energetics of Protein Synthesis**
Protein synthesis is a highly energy-consuming process. The synthesis of a single peptide bond requires the equivalent of **4 high-energy phosphate bonds**:
*   Amino acid activation: **2 ATP equivalents** (ATP $\rightarrow$ AMP + PPi).
*   Binding of aminoacyl-tRNA to A-site: **1 GTP**.
*   Translocation of the ribosome: **1 GTP**.

### **Protein Folding and Chaperones**
Newly synthesized linear polypeptides must fold into specific three-dimensional conformations to become biologically active.
*   **Chaperones**: Specialized auxiliary proteins (often **Heat shock proteins** like Hsp70 and Hsp60/chaperonins) that assist in the proper folding of proteins and prevent premature aggregation or misfolding.
*   **Protein Misfolding Diseases**: Improper folding can lead to toxic accumulation of proteins, resulting in disorders such as:
    *   **[[Alzheimer's disease]]** (accumulation of amyloid-beta and tau).
    *   **[[Prion diseases]]** (e.g., [[Creutzfeldt-Jakob disease]], where normal alpha-helical proteins misfold into beta-pleated sheets).

### **Post-Translational Modifications (PTMs)**
Modifications occurring after translation to ensure protein stability, localization, and functional activity:
*   **Proteolytic Cleavage**: Removal of signal peptides or activation of zymogens (e.g., preproinsulin $\rightarrow$ proinsulin $\rightarrow$ [[insulin]]).
*   **Covalent Modifications**:
    *   **Phosphorylation**: Addition of phosphate groups to Ser, Thr, or Tyr residues (regulates enzyme activity).
    *   **Glycosylation**: Addition of carbohydrate chains (N-linked via Asparagine or O-linked via Serine/Threonine) to form [[glycoproteins]].
    *   **Hydroxylation**: e.g., hydroxylation of proline and lysine in [[Alveolar-Capillary Membrane|collagen]] (requires [[Vitamin C]]).
    *   **Gamma-Carboxylation**: e.g., glutamate residues in [[clotting factors]] II, VII, IX, X (requires [[Vitamin K]]).
    *   **Acetylation, Methylation, and Lipidation**.

### **Inhibitors of Protein Synthesis**
Many antibiotics and toxins exert their effects by selectively targeting the translation machinery.

| Inhibitor | Target / Mechanism of Action |
| :--- | :--- |
| **[[Antibacterials that Cause misreading of m-RNA\|Tetracycline]]** | Binds 30S subunit; blocks binding of aminoacyl-tRNA to the A site (Prokaryotes). |
| **[[Streptomycin]]** (Aminoglycosides) | Binds 30S subunit; distorts structure, causing misreading of mRNA and inhibiting initiation (Prokaryotes). |
| **[[Chloramphenicol]]** | Binds 50S subunit; inhibits peptidyl transferase activity (Prokaryotes). |
| **[[Erythromycin]]** (Macrolides) | Binds 50S subunit; blocks translocation step (Prokaryotes). |
| **Puromycin** | Structural analog of aminoacyl-tRNA; enters A site, incorporates into chain, causing premature termination (Prokaryotes & Eukaryotes). |
| **Cycloheximide** | Inhibits peptidyl transferase of the 60S subunit (Eukaryotes). |
| **[[Diphtheriae toxin\|Diphtheria toxin]]** | Catalyzes ADP-ribosylation of eEF2, inactivating it and blocking translocation (Eukaryotes). |
| **Ricin** (from castor beans) | Highly toxic enzyme that depurinates a specific adenine in the 28S rRNA, inactivating the 60S subunit (Eukaryotes). |

> *Mnemonic for Bacterial Ribosome Inhibitors:*
> **"Buy AT 30, CCEL at 50"**
> **30S** inhibitors: **A**minoglycosides, **T**etracyclines
> **50S** inhibitors: **C**hloramphenicol, **C**lindamycin, **E**rythromycin (Macrolides), **L**incomycin

### **Protein Targeting and Degradation**
*   **Protein Sorting**: Proteins synthesized on free ribosomes remain in the cytosol or are targeted to the nucleus, mitochondria, or peroxisomes. Proteins synthesized on the rough endoplasmic reticulum contain a specific signal peptide and are targeted for secretion, the plasma membrane, or lysosomes.
*   **Protein Degradation**: 
    *   Intracellular half-life is strictly regulated.
    *   Defective, misfolded, or short-lived proteins are tagged by the covalent attachment of **[[ubiquitin]]** molecules.
    *   Polyubiquitinated proteins are recognized and destroyed by the **[[proteasome]]** (a large, ATP-dependent macromolecular protease complex) in the [[ubiquitin-proteasome pathway]].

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
