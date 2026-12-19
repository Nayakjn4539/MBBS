---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 829
---


# Intracellular Receptors in Hormone Physiology

Intracellular receptors are specialized protein molecules located inside the cellâ€”either in the [[cytoplasm]] or within the [[nucleus]]. They primarily mediate the actions of lipophilic hormones that can easily cross the [[cell membrane]] lipid bilayer. These receptors function essentially as ligand-dependent [[Cellular Activation#Transcription Factors|transcription factors]] that regulate gene expression and protein synthesis.

### Classes of Hormones Using Intracellular Receptors
Because these hormones must cross the cell membrane, they are highly lipid-soluble (lipophilic) and usually bound to [[plasma proteins]] in the blood. 
*   **[[Steroid hormones]]**: [[Cortisol]], [[Aldosterone]], [[Testosterone]], [[Estrogen]], [[Progesterone]].
*   **[[Thyroid hormones]]**: [[Thyroxine]] (T4) and [[Triiodothyronine]] (T3).
*   **Vitamin derivatives**: [[1,25-Dihydroxycholecalciferol|Calcitriol]] (active Vitamin D) and Retinoic acid (Vitamin A).

> **Mnemonic for lipophilic hormones acting on intracellular receptors:**
> **"STeVe is Inside"**
> **S**teroids
> **T**hyroid hormones
> **V**itamin D & Vitamin A
> **Inside** = Intracellular receptors

---

### Classification of Intracellular Receptors
Intracellular receptors are traditionally divided into two main categories based on their resting cellular location before hormone binding:

| Feature | Type I: Cytoplasmic Receptors | Type II: Nuclear Receptors |
| :--- | :--- | :--- |
| **Resting Location** | Cytoplasm (bound to chaperone proteins) | Nucleus (often pre-bound to DNA) |
| **Ligands** | [[Glucocorticoids]], [[Mineralocorticoids]], [[Androgens]] | Thyroid hormones, Estrogen, Calcitriol, Retinoic acid |
| **Chaperone Proteins** | Bound to Heat shock proteins (e.g., HSP90) at rest | Generally not bound to heat shock proteins |
| **Dimerization** | Typically form homodimers | Typically form heterodimers (e.g., with Retinoid X receptor) |

---

### Structure of Intracellular Receptors
All intracellular receptors share a highly conserved structural organization, typically consisting of distinct functional domains:
1.  **Ligand-Binding Domain (LBD):** Located near the carboxyl-terminus; highly specific for the corresponding hormone.
2.  **DNA-Binding Domain (DBD):** Located in the central region; contains zinc fingers that physically slot into the major groove of the DNA double helix to bind the hormone response element.
3.  **Transcription Activation Domain (TAD):** Located at the amino-terminus; interacts with other coactivators or corepressors to initiate or inhibit gene transcription.

---

### Mechanism of Action: The Genomic Pathway
The classic action of hormones via intracellular receptors involves altering gene expression (genomic effects), which typically takes hours to days to manifest fully.

1.  **Diffusion:** The lipophilic hormone dissociates from its carrier protein in the blood and diffuses freely across the phospholipid bilayer of the target cell.
2.  **Receptor Binding:** The hormone binds to its specific intracellular receptor in the cytoplasm or nucleus. 
3.  **Activation & Conformational Change:** Binding induces a conformational change. For cytoplasmic receptors, this causes the dissociation of inhibitory heat shock proteins (like HSP90).
4.  **Translocation (if cytoplasmic):** The activated hormone-receptor complex moves from the cytoplasm into the nucleus.
5.  **Dimerization:** Two hormone-receptor complexes pair up to form a dimer (homodimer or heterodimer).
6.  **DNA Binding:** The dimer binds to a specific regulatory DNA sequence known as the hormone response element (HRE) located in the promoter region of the target gene.
7.  **Transcription Regulation:** The complex acts as a transcription factor, recruiting RNA polymerase to either enhance or repress the transcription of target genes into [[Transcription|messenger RNA]] (mRNA).
8.  **Translation:** The newly synthesized mRNA leaves the nucleus and is translated by [[ribosomes]] into new [[Protein|proteins]] (e.g., enzymes, transport proteins, structural proteins).
9.  **Physiological Response:** These newly synthesized proteins alter cell function, resulting in the physiological action of the hormone.

> [!warning] Diagram Alert
> flowchart showing a steroid hormone diffusing across the cell membrane binding to a cytoplasmic receptor translocating to the nucleus binding to DNA and triggering mRNA and protein synthesis

### Primary vs. Secondary Response Genes
The genomic action of intracellular receptors often occurs in two waves:
*   **Early Primary Response:** The hormone-receptor complex quickly induces the synthesis of a few primary-response proteins.
*   **Secondary Response:** These newly formed primary-response proteins often act as transcription factors themselves, turning on a much larger set of secondary-response genes, amplifying the hormonal signal.

---

### Rapid Non-Genomic Actions of Steroids
While the classic mechanism is genomic, it is now established that some lipophilic hormones also exhibit **rapid non-genomic actions** (occurring in seconds to minutes).
*   **Mechanism:** These rapid effects do not require new protein synthesis. Instead, they are mediated by variant receptors located in or near the cell membrane.
*   **Action:** Binding to these membrane-associated receptors activates classic second messenger cascades (e.g., [[cyclic AMP]], IP3, intracellular calcium ions) or directly modulates ion channels.
*   **Example:** Rapid effects of Aldosterone on the sodium-hydrogen exchanger in the kidneys, or rapid vascular relaxation caused by Estrogen.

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
