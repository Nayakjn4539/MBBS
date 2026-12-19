---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 105
---

# RNA-based enzymatic activity

### RNA-Based Enzymatic Activity ([[Ribozymes]])

> [!warning] Diagram Alert
> flowchart showing the classification and roles of different ribozymes in the cell

While the vast majority of biological catalysts are specialized proteins, there is a crucial exception in the field of [[Co-enzymes|enzymology]]: **Ribozymes**. These are RNA molecules that possess intrinsic enzymatic activity and can catalyze specific biochemical reactions, playing an indispensable role in gene expression, protein synthesis, and post-transcriptional processing.

#### Core Properties of Ribozymes
*   **Chemical Nature:** Composed of [[ribonucleic acid]] (RNA) rather than [[amino acids]].
*   **Catalytic Function:** Can accelerate reaction rates without being consumed in the process.
*   **Mechanism:** Frequently catalyze transesterification reactions or hydrolytic cleavage of phosphodiester bonds and peptide bonds.
*   **Discovery:** First discovered by Thomas Cech and Sidney Altman, challenging the traditional dogma that only [[Protein|proteins]] could act as [[Enzyme|enzymes]].

#### Key Examples of Ribozymes and Their Functions

| Ribozyme | Cellular Location / Complex | Specific Function and Reaction Catalyzed |
| :--- | :--- | :--- |
| **Peptidyl transferase** | [[Ribosome]] (specifically 28S rRNA of the 60S subunit in eukaryotes) | Catalyzes peptide bond synthesis between amino acids during [[translation]]. |
| **Ribonuclease P** (**RNase P**) | Nucleus and Cytosol | Catalyzes the post-transcriptional modification of [[tRNA]] by cleaving precursor RNA. |
| **snRNA** (**Small nuclear RNA**) | Spliceosome | Catalyzes the splicing of exons and removal of [[introns]] during mRNA processing. |
| **[[Introns#Self-Splicing Introns\|Self-splicing introns]]** | Primary transcripts | Capable of excising themselves from pre-mRNA without additional proteins. |

#### Detailed Breakdown of Major Ribozymes

**1. Peptidyl Transferase**
*   This forms the catalytic center of the ribosome.
*   In eukaryotes, the 28S rRNA component acts as the actual enzyme driving the formation of the [[Peptide bond formation\|peptide bond]] between the growing polypeptide chain and the incoming aminoacyl-tRNA.
*   This is arguably the most biologically significant ribozyme, as it is responsible for all [[protein biosynthesis]] in living organisms.

**2. Ribonuclease P (RNase P)**
*   An [[DNA repair Mechanisms|endonuclease]] that cleaves RNA.
*   It precisely processes the 5' end of precursor tRNA (transfer RNA) molecules, maturing them into their functional forms.
*   It exists as a ribonucleoprotein complex, but the RNA subunit holds the true catalytic activity.

**3. snRNA and the Spliceosome**
*   snRNA molecules (like U1, U2, U4, U5, and U6) combine with proteins to form snRNPs (snurps), which aggregate to build the spliceosome.
*   The uracil-rich snRNA acts as a catalyst to perform the precise cleavage and ligation needed for RNA splicing (joining [[exons]] and removing non-coding introns).

**4. Group I introns and Group II introns**
*   These are introns that possess true **self-splicing activity**.
*   They fold into complex three-dimensional structures that generate an active site, allowing them to catalyze their own excision from the mRNA transcript via transesterification reactions.

#### Mnemonic for Ribozyme Examples
**"P-P-S-S"** (To easily remember the major ribozymes inside the cell):
*   **P** - Peptidyl transferase
*   **P** - RNase **P**
*   **S** - Spliceosome (snRNA)
*   **S** - Self-splicing introns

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
