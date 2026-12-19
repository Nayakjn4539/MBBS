---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 61
---

# Peptide Bond Formation

## Definition and Chemistry
A [[Peptide bond formation|peptide bond]] is a covalent amide linkage that connects individual [[amino acids]] to form peptides, polypeptides, and ultimately proteins. 
*   **Reaction Type:** It is formed by a **dehydration reaction** (also known as a condensation reaction). 
*   **Mechanism:** The $\alpha$-carboxyl group of one amino acid reacts with the $\alpha$-amino group of another amino acid, resulting in the elimination of a molecule of water ($H_2O$).
*   **Thermodynamics:** Under standard biochemical conditions, the equilibrium favors free amino acids rather than the dipeptide. Therefore, the carboxyl group must be chemically or biologically activated before the bond can form. 

> [!warning] Diagram Alert
> Chemical reaction showing the alpha-carboxyl group of one amino acid reacting with the alpha-amino group of a second amino acid, releasing water and forming a peptide bond

## Characteristics of the Peptide Bond
The unique physicochemical properties of the peptide bond dictate the folding, stability, and secondary structures of [[Protein|proteins]]. 

| Characteristic | Description |
| :--- | :--- |
| **Partial Double Bond Character** | The peptide bond has a partial double bond character due to resonance. Its length is **1.32 Å**, which is intermediate between a typical C-N single bond (1.49 Å) and a C=N double bond (1.27 Å). |
| **Rigid and Planar** | Due to its partial double bond nature, there is no freedom of rotation around the C-N peptide bond itself. All four atoms involved (C, O, N, H) are coplanar. |
| **Trans Configuration** | The bond generally exists in the *trans* configuration, meaning the oxygen of the carbonyl group and the hydrogen of the amide nitrogen are on opposite sides of the bond, minimizing steric hindrance. (Note: Bonds involving [[proline]] may sometimes exhibit a *cis* configuration). |
| **Uncharged but Polar** | The -C=O and -NH groups of the peptide bond do not ionize at physiologic pH (they are uncharged). However, they are highly polar and actively participate in **hydrogen bond** formation, which stabilizes secondary structures like the $\alpha$-helix and $\beta$-pleated sheet. |
| **Chemical Stability** | Peptide bonds are highly stable and resistant to conditions that denature proteins (like heat or high concentrations of urea). Breaking these bonds non-enzymatically requires prolonged exposure to strong acids or bases at highly elevated temperatures. |

## Structural Geometry and Rotation: Ramachandran Angles
While the peptide bond itself is rigid, the bonds adjacent to the $\alpha$-carbon ($C\alpha$) are true single bonds and can rotate freely, determining the spatial orientation of the polypeptide chain.
*   **Phi ($\phi$) angle:** The angle of rotation around the **$C\alpha-N$** bond.
*   **Psi ($\psi$) angle:** The angle of rotation around the **$C\alpha-C$** (carbonyl carbon) bond.
*   **Ramachandran plot:** A graphical representation that predicts the allowable and sterically restricted combinations of $\phi$ and $\psi$ angles, which ultimately define secondary structures like $\alpha$-helices and $\beta$-sheets.

> [!warning] Diagram Alert
> Ball and stick model of a polypeptide chain indicating the rigid planar peptide bond and the freely rotating Phi and Psi angles around the alpha-carbon

## Nomenclature and Directionality
Polypeptide chains have a distinct directionality, dictated by the free chemical groups at their extremities:
*   **N-terminal (Amino-terminal):** The end of the peptide chain with a free $\alpha$-amino group. By convention, this is designated as the first amino acid and is always written on the **left**.
*   **C-terminal (Carboxyl-terminal):** The opposite end with a free $\alpha$-carboxyl group, written on the **right**.
*   **Naming Rule:** When naming a peptide, the suffixes of all amino acid residues (-ine, -an, -ic, or -ate) are changed to **"-yl"**, *except* for the final C-terminal amino acid. 
    * *Example:* A tripeptide containing valine, glycine, and leucine (in that order) is named **valylglycylleucine**.

## Biological Formation (Translation)
In living cells, peptide bond formation is a highly orchestrated process during protein [[translation]] on [[ribosomes]].
*   **Catalyst:** The reaction is catalyzed by **peptidyl transferase**.
*   **Enzyme Nature:** Peptidyl transferase is not a typical protein enzyme; it is a **ribozyme** (catalytic RNA). Specifically, it is a component of the 28S rRNA of the 60S large ribosomal subunit in eukaryotes (and the 23S rRNA of the 50S subunit in prokaryotes).

## Atypical Peptide Bonds (Isopeptide / Pseudopeptide Bonds)
While standard peptide bonds occur between the $\alpha$-carboxyl and $\alpha$-amino groups, biological systems occasionally utilize side-chain functional groups to form amide linkages. These are called **isopeptide bond**s or pseudopeptide bonds.
*   **[[Glutathione]]:** A vital antioxidant tripeptide ($\gamma$-glutamyl-cysteinyl-glycine) where the peptide bond between glutamate and cysteine is formed using the **$\gamma$-carboxyl group** of glutamic acid rather than the $\alpha$-carboxyl group.
*   **Ubiquitination:** During proteasomal degradation, the small protein ubiquitin is tagged to target proteins via an isopeptide linkage. The terminal $\alpha$-carboxyl group of ubiquitin is covalently linked to the **$\epsilon$-amino group** of a [[lysine]] residue on the target protein.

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
