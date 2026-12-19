---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 741
---

# Ribosome

### Ribosome: The Cellular Machinery for Translation

The ribosome is a highly complex, subcellular ribonucleoprotein organelle responsible for [[protein biosynthesis]] (translation). It serves as the primary workbench where the genetic code carried by [[Transcription|messenger RNA]] (mRNA) is decoded by transfer RNA (tRNA) to synthesize polypeptide chains.

> [!warning] Diagram Alert
> Model of Ribosome Structure showing Large and Small Subunits, mRNA groove, and A, P, E binding sites

#### Structural Organization of Ribosomes
Ribosomes lack a bounding membrane and are assembled from two distinct subunits: a **Large Subunit** and a **Small Subunit**. Each subunit is a complex composed of ribosomal RNA (rRNA) and numerous ribosomal proteins. 

*   **Small Subunit:** Contains the **decoding site** where the messenger RNA and transfer RNA interact. It ensures that the correct aminoacyl-tRNA pairs with the mRNA codon.
*   **Large Subunit:** Contains the **translocation domain** and the catalytic site for peptide bond formation, known as peptidyl transferase. It features a groove or tunnel through which the growing polypeptide chain exits the ribosome.

The sizes of ribosomes and their subunits are measured in **Svedberg units (S)**, which denote their sedimentation rate during ultracentrifugation. 

| Feature | Prokaryotic Ribosome | Eukaryotic Ribosome |
| :--- | :--- | :--- |
| **Complete Ribosome** | **70S** | **80S** |
| **Small Subunit** | **30S** | **40S** |
| **Small Subunit rRNA** | 16S rRNA | 18S rRNA |
| **Large Subunit** | **50S** | **60S** |
| **Large Subunit rRNA** | 23S rRNA, 5S rRNA | 28S rRNA, 5.8S rRNA, 5S rRNA |
| **Protein Content** | ~55 proteins total | ~80 proteins total |

*Funny and easy mnemonic to remember subunit math:* 
*   **Prokaryotes are ODD:** **3**0S + **5**0S = **7**0S (3, 5, 7)
*   **Eukaryotes are EVEN:** **4**0S + **6**0S = **8**0S (4, 6, 8)

#### Functional Sites of the Ribosome
The integrated ribosome contains three distinct, overlapping tRNA-binding sites that span both the large and small subunits. These sites facilitate the stepwise addition of amino acids during the elongation phase of [[translation]]:

1.  **A Site (Aminoacyl Site):** Binds the incoming aminoacyl-tRNA carrying the next amino acid to be added to the chain.
2.  **P Site (Peptidyl Site):** Binds the tRNA holding the growing polypeptide chain. During initiation, the initiator tRNA (carrying methionine or formylmethionine) binds directly here.
3.  **E Site (Exit Site):** The site where the deacylated (empty) tRNA resides transiently before it is released back into the cytosol.

*Mnemonic for Ribosome Sites:* **A-P-E**
*   **A**ccepts the new tRNA.
*   **P**rocesses the **P**eptide bond.
*   **E**xits the ribosome.

#### Catalytic Activity: The Ribozyme
Historically, enzymes were thought to be exclusively proteins. However, the peptidyl transferase activity—which catalyzes the actual formation of the peptide bond between amino acids—resides completely within the ribosomal RNA structure, not the ribosomal proteins. 
*   In eukaryotes, this is the **28S rRNA** of the 60S subunit.
*   In prokaryotes, this is the **23S rRNA** of the 50S subunit.
Because RNA acts as the biological catalyst here, the ribosome is officially classified as a **ribozyme**.

#### Cellular Localization of Ribosomes
In eukaryotic cells, ribosomes are found in two distinct locations, dictating the ultimate destination of the proteins they synthesize:

*   **Free Ribosomes:** Suspended freely in the [[cytosol]]. They primarily synthesize intracellular proteins destined to remain in the cytosol, or to be imported into the [[nucleus]], [[mitochondria]], or peroxisomes.
*   **Bound Ribosomes:** Attached to the cytosolic face of the Rough Endoplasmic reticulum (RER). They synthesize proteins destined for secretion from the cell, incorporation into the [[plasma membrane]], or targeting to [[lysosomes]].

**Polysomes (Polyribosomes):**
Multiple ribosomes can translate a single messenger RNA molecule simultaneously to maximize protein production efficiency. This bead-like structure of one mRNA actively being translated by several ribosomes is called a polysome or polyribosome.

#### Medical Relevance: Antibiotics and Toxins Targeting the Ribosome
Because prokaryotic (70S) and eukaryotic (80S) ribosomes differ significantly in structure, many antimicrobial drugs selectively target bacterial ribosomes to inhibit protein biosynthesis without harming human cells. Conversely, certain potent biological toxins specifically attack the eukaryotic ribosome.

| Agent | Target Subunit/Component | Mechanism of Action / Clinical Significance |
| :--- | :--- | :--- |
| **Streptomycin** | Prokaryotic 30S | Binds the small subunit, interferes with initiation, and causes mRNA misreading. |
| **Tetracyclines** | Prokaryotic 30S | Blocks access of the aminoacyl-tRNA to the A site, inhibiting elongation. |
| **Erythromycin / Macrolides** | Prokaryotic 50S | Binds the large subunit and blocks the tunnel through which the peptide leaves the ribosome, inhibiting translocation. |
| **Chloramphenicol** | Prokaryotic 50S | Inhibits prokaryotic peptidyl transferase activity. |
| **Puromycin** | Both 70S and 80S | Resembles aminoacyl-tRNA; incorporates into the growing chain and causes premature termination. |
| **Cycloheximide** | Eukaryotic 60S | Inhibits peptidyl transferase activity specifically in eukaryotes. |
| **Ricin (Toxin)** | Eukaryotic 60S (28S rRNA) | Derived from castor beans; specifically inactivates eukaryotic 28S rRNA, causing cell death. |
| **Diphtheria Toxin** | Eukaryotic Elongation Factor-2 | Catalyzes ADP-ribosylation of EF-2, blocking ribosomal translocation in mammalian cells. |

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
