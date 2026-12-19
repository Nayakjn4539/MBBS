---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 551
---

# Endogenous Opioid Peptides

### Synthesis and Characteristics of Endogenous Opioid Peptides

Endogenous opioid peptides are naturally occurring neurotransmitters and neuromodulators synthesized within the body that produce morphine-like effects by binding to specific [[opioid receptors]] in the [[central nervous system]] and peripheral tissues. 

Unlike classical small-molecule neurotransmitters, endogenous opioid peptides share several unique characteristics regarding their life cycle:
*   **Synthesis:** Their synthesis requires DNA transcription into mRNA and subsequent translation into large precursor polypeptides within the perikarya (cell bodies). 
*   **Processing:** These large precursor proteins undergo proteolytic processing by endoproteases (prohormone convertases) at specific dibasic sequences to yield the active smaller peptides.
*   **Storage:** They are transported down the axon and stored in large dense-core vesicles at the nerve terminals, often co-packaged and co-released with classical neurotransmitters.
*   **Termination:** Their action is not terminated by presynaptic reuptake mechanisms, but rather by enzymatic degradation via extracellular peptidases.

### Major Families of Endogenous Opioid Peptides

There are three classical families of opioid peptides, alongside a newer, structurally related fourth family. Each is derived from a distinct precursor polypeptide and exhibits varying affinities for specific opioid receptors.

#### 1. Endorphins
*   **Precursor:** Derived from [[Pro-opiomelanocortin]] (POMC). 
*   **Processing:** Proteolytic cleavage of POMC yields multiple active products, including beta-endorphin, corticotropin (ACTH), gamma-MSH, and lipotropins.
*   **Major Peptide:** The most biologically important is beta-endorphin (a 31-amino acid peptide).
*   **Receptor Affinity:** Functions primarily as a highly potent mu agonist, but also demonstrates some delta receptor activity.

#### 2. Enkephalins
*   **Precursor:** Derived from the large precursor polypeptide proenkephalin.
*   **Processing:** The precursor contains multiple copies of enkephalin sequences (four methionine-enkephalin residues and one leucine-enkephalin residue).
*   **Major Peptides:** Methionine-enkephalin (met-ENK) and leucine-enkephalin (leu-ENK) are both pentapeptides.
*   **Receptor Affinity:** Methionine-enkephalin has an equal binding affinity for both mu receptors and delta receptors. In contrast, leucine-enkephalin preferentially binds to delta receptors. 

#### 3. Dynorphins
*   **Precursor:** Derived from prodynorphin.
*   **Processing:** Cleavage yields several active peptides, all of which contain the leucine-enkephalin sequence at their amino terminus. Examples include Dynorphin A, Dynorphin B, and alpha-neoendorphin. 
*   **Major Peptides:** Dynorphin A and Dynorphin B are larger peptides ranging from 8 to 17 amino acids.
*   **Receptor Affinity:** Dynorphin A is considered the primary endogenous ligand for the kappa receptor. While highly potent at kappa receptors, dynorphins can also activate mu receptors and delta receptors.

#### 4. Nociceptin (Orphanin FQ)
*   **Precursor:** Derived from pre-pronociceptin.
*   **Major Peptide:** Yields the peptide nociceptin (also known as Orphanin FQ).
*   **Receptor Affinity:** Acts as the endogenous ligand exclusively for the NOP receptor (nociceptin/orphanin FQ receptor), which has close structural homology to classical opioid receptors but distinct pharmacology.

### Anatomical Distribution

Endogenous opioid peptides are widely distributed throughout areas of the body involved in pain modulation, emotion, and autonomic control. 
*   **Central Nervous System:** Found in high concentrations in the spinal cord (e.g., dorsal horn), the periaqueductal grey area (a major site for pain modulation), the [[limbic system]] (associated with emotion and reward), and the cerebral cortex.
*   **Peripheral Tissues:** Present in peripheral tissues, including the [[enteric nervous system]] where they modulate gastrointestinal motility.

> [!warning] Diagram Alert
> flowchart showing the proteolytic processing of pro-opiomelanocortin, proenkephalin, and prodynorphin into their respective active endogenous opioid peptides

### Summary of Opioid Precursors, Peptides, and Receptors

| **Opioid Family** | **Precursor Polypeptide** | **Major Active Peptides** | **Primary Receptor Affinity** |
| :--- | :--- | :--- | :--- |
| **Endorphins** | Pro-opiomelanocortin (POMC) | Beta-endorphin | Mu receptor (also Delta) |
| **Enkephalins** | Proenkephalin | Methionine-enkephalin, Leucine-enkephalin | Delta receptor and Mu receptor |
| **Dynorphins** | Prodynorphin | Dynorphin A, Dynorphin B, Alpha-neoendorphin | Kappa receptor |
| **Nociceptin** | Pre-pronociceptin | Nociceptin / Orphanin FQ | NOP receptor |

### Mnemonic

To remember the precursors and their corresponding primary receptor affinities, use: **P**lease **E**xpect **D**eep **P**ain **R**elief:
*   **P**OMC → **E**ndorphins → **Mu** (μ)
*   **P**roenkephalin → **E**nkephalins → **Delta** (δ)
*   **P**rodynorphin → **D**ynorphins → **Kappa** (κ)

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
