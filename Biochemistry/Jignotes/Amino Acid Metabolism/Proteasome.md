---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 478
---
# Proteasome

### Proteasome and the Ubiquitin-Proteasome System (UPS)

The proteasome is a large, barrel-shaped (cylindrical), macromolecular proteolytic complex located primarily in the cytosol. It functions as the cell's garbage disposal, selectively degrading damaged, misfolded, or short-lived regulatory proteins into smaller peptide fragments.

#### Key Characteristics of Proteasomal Degradation
*   **ATP-Dependent Process:** Unlike simple hydrolysis by [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] (which is ATP-independent), the selective degradation of proteins by the ubiquitin-proteasome complex heavily relies on ATP hydrolysis.
*   **Cytosolic Location:** Operates in the cytosol, distinct from lysosomal degradation.
*   **Highly Selective:** Uses a specific tagging mechanism to identify target proteins for destruction.

> [!warning] Diagram Alert
> Flowchart of the Ubiquitin-Proteasome Pathway showing E1, E2, E3 enzymes tagging a target protein with polyubiquitin chains and its subsequent degradation inside the barrel-shaped proteasome

---

### The "Kiss of Death": [[Ubiquitin]] Tagging

Proteins destined for destruction are not recognized by the proteasome directly. They must first be covalently modified by the attachment of a small, highly conserved globular protein called ubiquitin (Ub). This tagging process is colloquially known as the **"Kiss of Death"**.

#### Steps of Ubiquitination
The attachment of ubiquitin to a target protein occurs through an isopeptide bond (between the α-carboxyl group of the C-terminal glycine of ubiquitin and the ε-amino group of a lysine residue on the target protein). This requires a sequential, three-step enzyme cascade:

1.  **E1 Activating Enzyme:** Activates ubiquitin in an ATP-dependent reaction.
2.  **E2 Conjugating Enzyme:** The activated ubiquitin is transferred to the E2 enzyme.
3.  **E3 Ligase:** This enzyme identifies the specific target protein to be degraded and catalyzes the transfer of ubiquitin from E2 to the target. *Note: There are many more E3 proteins than E1 or E2, allowing for high substrate specificity.*

**Polyubiquitination:** The consecutive addition of **four or more ubiquitin molecules** to the target protein generates a polyubiquitin chain, which serves as the official recognition signal for the proteasome.

---

### Degradation within the Proteasome

Once a protein is tagged with a polyubiquitin chain, it is processed by the 26S proteasome:
1.  **Recognition:** The regulatory caps of the proteasome recognize the polyubiquitinated substrate.
2.  **Deubiquitination & Unfolding:** The ubiquitin molecules are cleaved off and recycled. The target protein is unfolded (requiring [[Adenosine Triphosphate|ATP]]) and threaded into the hollow core of the proteasome.
3.  **Cleavage:** The protease active sites within the core cut the target protein into short peptide fragments.
4.  **Final Hydrolysis:** Cytosolic proteases further degrade these peptide fragments into individual [[amino acids]], which replenish the intracellular amino acid pool.

---

### Targeting Signals: How does E3 know what to tag?

Proteins contain specific structural motifs or sequences that dictate their half-life and susceptibility to ubiquitination. 

*   **PEST sequence:** Proteins rich in specific amino acids are rapidly degraded. 
    *   *Mnemonic to remember PEST:* **P**roline, **E** ([[Glutamic acid|Glutamate]]), **S**erine, **T**hreonine.
*   **N-end rule:** The specific [[amino acid]] present at the N-terminus of a protein strongly influences its half-life and marks it for proteasomal degradation.

---

### Clinical Significance & Dysfunctions of the UPS

Defects in the ubiquitin-proteasome system or protein folding lead to the accumulation of aberrant, misfolded proteins, causing severe pathological states.

#### 1. Neurodegenerative Disorders
Accumulation of misfolded, degradation-resistant proteins (often rich in β-sheets) leads to proteotoxicity.
*   **[[Alzheimer's disease]]:** Accumulation of Amyloid-beta and Tau proteins.
*   **[[Parkinson's disease]]:** Genetic defects in ubiquitin ligase components (e.g., Parkin mutations) are linked to juvenile forms of Parkinson's.
*   **[[Huntington's disease]]:** Accumulation of mutant huntingtin protein aggregates.

#### 2. [[Cystic Fibrosis]]
The most common mutation in the Cystic Fibrosis Transmembrane Conductance Regulator (CFTR gene) results in a misfolded protein. The UPS recognizes this misfolded protein in the endoplasmic reticulum and destroys it via proteasomal degradation in the cytosol before it can reach the cell membrane.

#### 3. Therapeutic Application: Proteasome Inhibitors
*   **[[Bortezomib]]:** A pharmacological [[proteasome inhibitor]] successfully used in the treatment of **[[Multiple myeloma]]** and certain forms of [[hepatocellular carcinoma]]. By blocking the proteasome, the drug prevents the degradation of pro-apoptotic factors, forcing malignant cells into [[apoptosis]].

---

### Summary Table: Proteasomal vs. Lysosomal Degradation

| Feature | Proteasomal Degradation | Lysosomal Degradation |
| :--- | :--- | :--- |
| **Target Proteins** | Short-lived, defective, misfolded, or regulatory endogenous cytosolic proteins | Extracellular proteins, membrane proteins, and long-lived intracellular proteins (via autophagy) |
| **Energy Requirement** | Strictly **ATP-dependent** | **ATP-independent** (simple hydrolysis) |
| **Tagging Mechanism** | Requires Polyubiquitination | Does not use ubiquitin for basic lysosomal entry (uses mechanisms like Mannose-6-phosphate for enzyme targeting) |
| **Location** | Cytosol and Nucleus | Within [[Lysosomes]] |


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
