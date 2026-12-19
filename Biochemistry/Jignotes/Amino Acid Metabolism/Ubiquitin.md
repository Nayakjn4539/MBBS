---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 477
---

# Ubiquitin

### Ubiquitin and the Ubiquitin-Proteasome System

Ubiquitin is a small, highly conserved, globular, non-enzymic protein found across all eukaryotic species. In the context of Amino Acid Metabolism, it serves as a molecular "tag" or "death signal" that marks old, damaged, or misfolded intracellular proteins for selective destruction, ultimately recycling their components into the Amino Acid Pool.

#### Mechanism of Ubiquitination
The tagging of a target protein with Ubiquitin is an [[Adenosine Triphosphate|ATP]]-dependent process catalyzed by a tightly regulated, three-step enzymatic cascade. 

1. **Activation:** 
   * **Enzyme 1 (E1 / Ubiquitin-activating enzyme)** activates the C-terminal glycine of Ubiquitin using ATP hydrolysis.
2. **Conjugation:** 
   * The activated Ubiquitin is transferred to **Enzyme 2 (E2 / Ubiquitin-conjugating enzyme)**.
3. **Ligation:** 
   * **Enzyme 3 (E3 / Ubiquitin ligase)** identifies the specific target protein destined for degradation and mediates the transfer of Ubiquitin from E2 to the target.
   * *Note:* There are many more E3 ligases than E1 or E2 enzymes, providing high specificity for thousands of different target proteins.

* **Isopeptide Bond Formation:** The $\alpha$-carboxyl group of the C-terminal glycine of Ubiquitin is covalently attached to the $\epsilon$-amino group of a [[Lysine]] residue on the target protein. 
* **Polyubiquitination:** The consecutive addition of four or more Ubiquitin molecules generates a polyubiquitin chain, which serves as the definitive signal for degradation.

> [!warning] Diagram Alert
> flowchart showing the sequential action of E1 E2 and E3 enzymes attaching a polyubiquitin chain to a target protein which is then directed to the barrel shaped proteasome

#### Degradation by the [[Proteasome]]
Proteins tagged with a polyubiquitin chain are recognized by a massive, barrel-shaped macromolecular proteolytic complex known as the **Proteasome** (specifically the 26S proteasome).

* **Unfolding and Deubiquitination:** The Proteasome unfolds the target protein and strips off the Ubiquitin molecules so they can be recycled. This process strictly requires ATP hydrolysis.
* **Cleavage:** The target protein is threaded through the core of the Proteasome and cleaved into smaller peptide fragments.
* **Final Hydrolysis:** These fragments are released into the cytosol and further degraded by non-specific Cytosolic proteases into individual amino acids, successfully replenishing the Amino Acid Pool.

#### Signals for Ubiquitination
How does an E3 ligase know which protein to tag? The selection is primarily determined by specific structural motifs or sequences within the target protein:

* **The N-end rule:** The specific amino acid residue at the N-terminus of a protein strongly influences its half-life and susceptibility to Ubiquitination.
* **PEST sequences:** Proteins rich in these specific amino acids are rapidly targeted for destruction.

> **Mnemonic for PEST sequence:**
> Think of proteins with these sequences as "**PEST**s" that the cell needs to exterminate!
> **P** = [[Proline]]
> **E** = [[Glutamic acid|Glutamate]] (Glutamic acid)
> **S** = [[Serine]]
> **T** = [[Threonine]]

#### Functions of Ubiquitin Beyond Protein Degradation
While polyubiquitination (often linked via Lysine-48) leads to proteasomal degradation, alternative patterns of Ubiquitination (such as monoubiquitination) serve crucial non-proteolytic regulatory functions:

| Function | Mechanism / Consequence |
| :--- | :--- |
| **[[Control of gene expression and biochemical activity\|Gene Expression]] & [[Transcription]]** | Reversible linkage of Ubiquitin to Histone H2A and Histone H2B alters Chromatin structure and regulates transcription. |
| **Cell Cycle Regulation** | Rapid degradation of [[Cell Cycle\|Cyclins]] and other proteins required only at specific stages of the [[Cell cycle]]. |
| **Intracellular Trafficking** | Acts as a sorting signal directing membrane proteins toward [[Endocytosis]] and subsequent delivery to [[Lysosomes]]. |
| **DNA Repair & Segregation** | Participates in Chromosome alignment, segregation, and coordinating DNA repair mechanisms. |

#### Clinical Correlates: Defects in the Ubiquitin-Proteasome System
Genetic mutations affecting Ubiquitin, Ubiquitin ligases (E3), or Deubiquitinating enzymes lead to the toxic accumulation of target proteins. 

* **[[Angelman syndrome]]:** Associated with a defective E3 Ubiquitin ligase in the brain.
* **Juvenile Parkinson disease:** Caused by mutations in *parkin*, an E3 Ubiquitin ligase responsible for clearing damaged mitochondrial proteins.
* **[[Von Hippel-Lindau syndrome]]:** Defective E3 ligase activity prevents the degradation of Hypoxia-inducible factor (HIF), promoting tumorigenesis.
* **Congenital polycythemia:** Mutations preventing the proper Ubiquitination and degradation of factors controlling red blood cell production.
* **[[Alzheimer's Disease|Alzheimer disease]] & [[Huntington's Disease|Huntington disease]]:** While not primarily driven by primary ubiquitin mutations, the failure of the Proteasome to clear aggregating misfolded proteins heavily contributes to these neurodegenerative pathologies.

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
