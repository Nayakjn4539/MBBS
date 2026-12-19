---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 475
---

# Intracellular Protein Degradation

### Overview of Intracellular Protein Degradation
The constant balance between protein synthesis and protein breakdown maintains cellular homeostasis, a process known as [[protein turnover]]. All body proteins have a specific half-life, which dictates how quickly they are degraded. The half-life is highly variable; for instance, the regulatory enzyme ornithine decarboxylase has a half-life of only 11 minutes, whereas [[hemoglobin]] lasts for the lifespan of an RBC, and the lens protein crystallin remains virtually unchanged throughout life. 

Defective, aberrant, or misfolded proteins are prematurely degraded to prevent cellular toxicity. The resulting peptides are ultimately broken down into free [[amino acids]] by endopeptidases, aminopeptidases, and carboxypeptidases to replenish the cellular amino acid pool.

### Major Pathways of Protein Degradation
There are two primary systems responsible for intracellular protein degradation:
1.  **Lysosomal degradation pathway** 
2.  **Ubiquitin-proteasome system (UPS)**

#### 1. Lysosomal Degradation Pathway
*   **Energy Requirement:** This pathway is strictly ATP-independent.
*   **Mechanism:** [[Lysosomes]] are membrane-bound organelles containing acid hydrolases that degrade macromolecules. Extracellular proteins and particles are taken up by [[endocytosis]] and fused with lysosomes. 
*   **Target Proteins:** Primarily degrades extracellular proteins (like circulating asialoglycoproteins), cell membrane proteins, and long-lived intracellular proteins via autophagy.

#### 2. Ubiquitin-Proteasome System (UPS)
*   **Energy Requirement:** This pathway is an ATP-dependent process.
*   **Target Proteins:** Primarily degrades short-lived intracellular proteins, misfolded/aberrant proteins, and regulatory proteins (such as those controlling the cell cycle).
*   **Key Molecules:** 
    *   **[[Ubiquitin]]**: A small, highly conserved globular protein consisting of 76 amino acids. Attachment of ubiquitin to a target protein is famously known as the "Kiss of Death".
    *   **26S Proteasome**: A large, barrel-shaped cylindrical macromolecular proteolytic complex. It consists of four rings forming a hollow core with protease active sites, capped by regulatory particles that recognize ubiquitinated substrates.

> [!warning] Diagram Alert
> Flowchart demonstrating the Ubiquitin-Proteasome System showing E1, E2, E3 enzyme cascade, polyubiquitination of the target protein, and its subsequent entry into the 26S proteasome for peptide cleavage.

### Mechanism of the Ubiquitin-Proteasome System
The selective degradation of proteins by the UPS is a highly orchestrated, multi-step enzymatic process:

1.  **Ubiquitin Activation:** The E1 enzyme (activating enzyme) activates ubiquitin in a reaction that hydrolyzes ATP.
2.  **Ubiquitin Conjugation:** The activated ubiquitin is transferred to the E2 enzyme (conjugating enzyme).
3.  **Ubiquitin Ligation:** The E3 enzyme (ubiquitin ligase) identifies the specific target protein and facilitates the transfer of ubiquitin from E2 to the target. There are many different E3 ligases, each specific for certain protein substrates.
4.  **Isopeptide Bond Formation:** Ubiquitin attaches via an isopeptide bond (a non-alpha peptide bond) between the alpha-carboxyl group of the C-terminal glycine of ubiquitin and the epsilon-amino group of a lysine residue on the target protein.
5.  **Polyubiquitination:** The consecutive addition of a minimum of four ubiquitin molecules forms a polyubiquitin chain, firmly committing the protein to degradation.
6.  **Proteasomal Degradation:** The [[proteasome]] recognizes the polyubiquitin chain, unfolds the target protein, deubiquitinates it (recycling the ubiquitin), and cuts the protein into peptide fragments.

> **Mnemonic for UPS Enzymes:**
> Remember **A-C-L** (like the knee ligament that gets *broken down/torn*):
> **E1** = **A**ctivates
> **E2** = **C**onjugates
> **E3** = **L**igates

### Signals Determining Protein Half-Life
Specific structural signals inherent in a protein's sequence dictate its susceptibility to degradation:
*   **PEST sequence:** Regions rich in **P**roline (P), **G**lutamate (E), **S**erine (S), and **T**hreonine (T) serve as an inherent message for rapid degradation and strongly bind ubiquitin.
*   **N-end rule:** The identity of the amino-terminal (N-terminal) amino acid determines the protein's half-life and its selection for ubiquitination.

### Comparison of Degradation Pathways

| Feature | Ubiquitin-Proteasome System | Lysosomal Degradation |
| :--- | :--- | :--- |
| **Energy Requirement** | ATP-dependent | ATP-independent |
| **Target Proteins** | Short-lived, misfolded, intracellular proteins | Long-lived, extracellular, membrane proteins |
| **Site of Action** | Cytosol and Nucleus | Lysosomes |
| **Marker required** | Polyubiquitination | None (or specific signals like M6P for lysosomal enzymes) |
| **Degrading Machinery**| 26S Proteasome | Lysosomal acid hydrolases / cathepsins |

### Clinical Significance of Protein Degradation

*   **Neurodegenerative Disorders:** Dysfunction in protein degradation leads to the toxic accumulation of misfolded or aberrant proteins. This is a central pathogenic mechanism in [[Alzheimer's disease]] and [[Parkinson's disease]].
*   **[[Cystic Fibrosis]]:** The most common mutation in cystic fibrosis results in a misfolded CFTR protein (cystic fibrosis transmembrane conductance regulator). This misfolded protein is recognized by the Endoplasmic Reticulum Associated Degradation (ERAD) machinery and prematurely destroyed in the cytosol by proteasomes before it can reach the cell surface.
*   **Proteasome Inhibitors in Oncology:** Drugs that inhibit the proteasome block the degradation of pro-apoptotic proteins, leading to cancer cell death. [[Bortezomib]] is a well-known proteasome inhibitor used successfully in the treatment of [[multiple myeloma]].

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
