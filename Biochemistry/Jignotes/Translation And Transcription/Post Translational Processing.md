---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 749
---
# Post Translational Processing

# Post-Translational Processing

[[Translation#Post-translational Modifications|Post-translational modifications]] (PTMs) refer to the chemical changes and processing events that a polypeptide undergoes after its synthesis (translation) to become a fully functional, active, and targeted protein. These modifications dictate the protein's conformation, stability, activity, and intracellular destination.

> [!warning] Diagram Alert
> Flowchart summarizing the major steps of post-translational processing including folding, cleavage, and covalent modifications

## 1. Protein Folding
The primary structure of a newly synthesized polypeptide chain must fold into a specific three-dimensional conformation to become biologically active. 
*   **Spontaneous Folding**: Some proteins fold spontaneously based on their amino acid sequence.
*   **Assisted Folding**: Most proteins require auxiliary proteins called Chaperones (often Heat shock proteins or HSPs) to fold correctly.
    *   **Functions**: They stabilize unfolded intermediates, prevent premature or incorrect folding, and prevent undesirable aggregation.
    *   **Examples**: Hsp70, Hsp90, BiP (Immunoglobulin heavy chain-binding protein), Calreticulin, and Calnexin.
*   **Folding Enzymes**: 
    *   **Protein disulfide isomerase**: Catalyzes the formation and rearrangement of disulfide bonds.
    *   **Peptidyl prolyl isomerase**: Facilitates the cis-trans isomerization of proline peptide bonds.

## 2. Proteolytic Cleavage (Trimming)
Many proteins are synthesized as large, inactive precursors that must be cleaved to attain their active form.
*   **Removal of Signal Sequences**: The N-terminal signal peptide, which targets proteins to the [[endoplasmic reticulum]] (ER), is cleaved by signal peptidase once the protein enters the ER lumen.
*   **Activation of Zymogens**: Inactive precursor enzymes (zymogens or proenzymes) are activated by the cleavage of specific peptide bonds. 
    *   *Example*: Trypsinogen is cleaved to active [[Trypsin]]; Pepsinogen to [[Pepsin]].
*   **Protein Maturation**: Some proteins undergo extensive trimming.
    *   *Example*: Preproinsulin is cleaved in the ER to form [[proinsulin]], which is subsequently cleaved in the [[Golgi apparatus]] to yield active [[Insulin]] and the [[C-peptide]].

> [!warning] Diagram Alert
> Formation of mature insulin from preproinsulin by proteolytic cleavage showing removal of signal sequence and C-peptide

## 3. Covalent Modifications
Covalent attachment of specific chemical groups to amino acid side chains drastically alters protein function, localization, or interaction. 

### Table: Common Covalent Post-Translational Modifications
| Modification | Added Group | Target Amino Acid Residues | Biological Significance / Example |
| :--- | :--- | :--- | :--- |
| **Phosphorylation** | Phosphate | Serine, Threonine, Tyrosine | Reversible activation/inactivation of metabolic enzymes (e.g., [[Glycogen phosphorylase]]); signal transduction. |
| **Glycosylation** | Carbohydrate chains | N-linked (Asparagine), O-linked (Serine/Threonine) | Protein targeting, cell-cell recognition, increasing solubility (e.g., [[Immunoglobulins]], cell surface receptors). |
| **Hydroxylation** | Hydroxyl (-OH) | Proline, Lysine | Stabilizes the triple helix of Collagen; requires [[Vitamin C]] as a coenzyme. |
| **Gamma-carboxylation**| Carboxyl (-COOH)| Glutamate | Ca2+ binding in blood clotting factors (II, VII, IX, X); requires [[Vitamin K]]. |
| **[[Post Transcriptional Processing\|Methylation]]** / **Acetylation** | Methyl / Acetyl | Lysine, Arginine | Epigenetic regulation of gene expression by altering [[Histones]]. |
| **Prenylation** | Farnesyl or Geranylgeranyl | C-terminal Cysteine | Anchoring of proteins (like Ras protein) to the [[plasma membrane]]. |
| **ADP-ribosylation** | ADP-ribose | Arginine, Histidine, Cysteine | Mechanism of action for certain bacterial toxins (e.g., Cholera toxin, [[Diphtheriae toxin\|Diphtheria toxin]]). |
| **Ubiquitination** | [[Ubiquitin]] | Lysine | Tags defective or short-lived proteins for destruction by the [[Proteasome]]. |

> **Mnemonic for Vitamin K-dependent clotting factors:** 
> **"1972"** → Factors **1**0 (X), **9** (IX), **7** (VII), and **2** (II - Prothrombin) undergo gamma-carboxylation.

## 4. Intein Splicing
Similar to RNA splicing, some precursor proteins undergo protein splicing. Intervening non-functional protein sequences called Inteins are catalytically removed, and the remaining active segments, called Exteins, are ligated together to form the mature protein.

## 5. Protein Targeting (Sorting)
Proteins must be delivered to their appropriate cellular or extracellular locations. This is directed by specific signal sequences.
*   **Lysosomal Targeting**: Enzymes destined for [[lysosomes]] are tagged with Mannose-6-phosphate in the Golgi apparatus.
*   **Mitochondrial Import**: Proteins targeted to the [[mitochondria]] have an N-terminal positively charged amphipathic alpha-helix.
*   **Nuclear Localization**: Proteins destined for the [[nucleus]] contain a Nuclear localization signal (NLS), which is typically a short sequence rich in basic amino acids (Lysine, Arginine).

## 6. Protein Degradation
When proteins are misfolded, damaged, or no longer needed, they are degraded.
*   **[[Ubiquitin-Proteasome Pathway]]**: ATP-dependent pathway where proteins are tagged with multiple Ubiquitin molecules and subsequently degraded by a massive cylindrical protease complex called the 26S Proteasome.
*   **Lysosomal Degradation**: ATP-independent pathway where extracellular proteins (via [[endocytosis]]) and obsolete organelles (via [[autophagy]]) are degraded by lysosomal acid hydrolases.

## Clinical Correlates of Post-Translational Processing

*   **I-Cell Disease (Inclusion Cell Disease)**: A failure in Golgi post-translational modification. Defective GlcNAc phosphotransferase prevents the addition of the Mannose-6-phosphate tag. Consequently, lysosomal enzymes are secreted into the plasma instead of reaching the lysosomes, leading to the accumulation of undigested substrates (inclusion bodies).
*   **[[Scurvy]]**: Vitamin C deficiency leads to defective hydroxylation of proline and lysine residues in procollagen. The resulting collagen fibers lack stable cross-linking, causing bleeding gums, poor wound healing, and fragile blood vessels.
*   **[[Prion Diseases]] (e.g., Creutzfeldt-Jakob disease)** and **[[Alzheimer's Disease]]**: Caused by errors in protein folding. Normal alpha-helical structures misfold into beta-pleated sheets, leading to the formation of insoluble, toxic Amyloid fibrils that accumulate in the brain.
*   **[[Cystic Fibrosis]]**: The most common mutation (ΔF508) causes the CFTR protein to misfold. Because of this abnormal folding, the protein is tagged by ubiquitin and prematurely degraded by the proteasome before it can reach the cell membrane.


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
