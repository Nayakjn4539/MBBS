---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 476
---

# Ubiquitin-Proteasome Pathway

The Ubiquitin-Proteasome Pathway is the major ATP-dependent mechanism for the selective intracellular degradation of proteins in eukaryotes. It functions to eliminate aberrant or defective proteins, dispose of misfolded proteins, and regulate the turnover of short-lived regulatory enzymes (such as [[Cell Cycle|cyclins]]).

#### 1. Core Components
*   **[[Ubiquitin]] (Ub):** A small, highly conserved, globular nonenzymic protein consisting of 76 [[amino acids]]. The covalent attachment of ubiquitin to a target protein is famously known as the "**Kiss of Death**".
*   **[[Proteasome]]:** A large, cylindrical (barrel-shaped) macromolecular proteolytic complex located in the [[cytosol]] that identifies and degrades ubiquitinated proteins.

#### 2. Mechanism of Ubiquitination (The Tagging Process)
The selection and tagging of proteins for degradation is an ATP-dependent process executed via a three-step enzyme-catalyzed cascade:
1.  **Activation:** The E1 activating enzyme activates the ubiquitin molecule.
2.  **Conjugation:** The activated ubiquitin is transferred to an E2 conjugating enzyme.
3.  **Ligation:** An E3 ligase identifies the specific target protein slated for degradation and interacts with the E2-Ub complex to facilitate the transfer of ubiquitin onto the target.

**Chemical Linkage and Polyubiquitination:**
*   Ubiquitin binds to the target protein via an **isopeptide linkage** (a pseudopeptide or non-alpha peptide bond). This bond is formed between the alpha-carboxyl group of the C-terminal [[glycine]] of ubiquitin and the epsilon-amino group of a [[lysine]] residue on the target protein.
*   A single ubiquitin is not enough; a minimum of **four ubiquitin molecules** must be sequentially attached to form a polyubiquitin chain to definitively commit the target molecule to degradation.

> **Mnemonic for the Ubiquitination Enzyme Cascade:**
> **"A-C-L"** (Tear the ACL to break down the protein)
> **A**ctivation (E1) $\rightarrow$ **C**onjugation (E2) $\rightarrow$ **L**igation (E3)

#### 3. Proteasomal Degradation
Once the target protein is tagged with a polyubiquitin chain, it is recognized by the 26S proteasome.
*   The proteasome unfolds the target protein, deubiquitinates it (allowing the ubiquitin to be recycled), and cleaves the target protein into smaller peptide fragments.
*   These fragments are subsequently broken down by cytosolic proteases into individual amino acids, which replenish the intracellular amino acid pool.

> [!warning] Diagram Alert
> Flowchart demonstrating the three-step ATP-dependent ubiquitination cascade using E1, E2, and E3 enzymes followed by the target protein entry into the cylindrical proteasome, resulting in peptide fragments and recycled ubiquitin

#### 4. Target Recognition Signals
How does the E3 ligase know which protein to destroy?
*   **N-end Rule:** The specific [[amino acid]] residue at the N-terminus of a protein is a major determinant of its susceptibility to ubiquitination and its overall half-life.
*   **PEST Sequence:** Proteins containing regions rich in specific amino acids are rapidly targeted for destruction. 
    *   **P**roline
    *   **E**lutamate ([[Glutamic acid]])
    *   **S**erine
    *   **T**hreonine

#### 5. Clinical and Pathological Significance
Dysfunction of the ubiquitin-proteasome system leads to the toxic accumulation of misfolded proteins and is implicated in numerous diseases:
*   **Neurodegenerative Disorders:** Impaired degradation is heavily linked to diseases characterized by protein aggregation, such as [[Alzheimer's disease]] and [[Parkinson's disease]] (specifically, autosomal recessive juvenile Parkinson disease is linked to defective ubiquitination enzymes).
*   **Genetic Syndromes:** Defects in ubiquitin or specific E3 ligases cause [[Angelman syndrome]], [[Von Hippel-Lindau syndrome]], and congenital polycythemia.
*   **[[Cystic Fibrosis]]:** The mutant CFTR protein is misfolded in the endoplasmic reticulum. It is recognized as defective and prematurely degraded by the ubiquitin-proteasome pathway, preventing it from reaching the cell surface.
*   **Pharmacology:** Proteasome inhibitors (e.g., [[Bortezomib]]) are utilized therapeutically to treat certain cancers, notably [[multiple myeloma]].

#### 6. Non-Degradative Roles of Ubiquitin
Ubiquitination does not *always* lead to destruction. 
*   The reversible linkage of ubiquitin to [[histones]] (such as H2A and H2B) alters chromatin structure and regulates gene transcription without causing protein turnover. 
*   It also actively participates in DNA repair, cell cycle regulation, and the inflammatory immune response.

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
