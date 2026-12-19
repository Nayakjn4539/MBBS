---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 517
---

# Cytokine Receptors

[[Cytokines]], [[hematopoietic growth factors]], [[prolactin]], and [[growth hormone]] exert their effects on target cells by binding to specific membrane-bound receptors. Most of these receptors belong to the large **[[Cytokines#Cytokine-Receptor Superfamily|cytokine-receptor superfamily]]**, which is functionally and structurally distinct from other receptor classes like [[receptor tyrosine kinases]].

#### Classification of the Cytokine-Receptor Superfamily
The cytokine-receptor superfamily is broadly divided into three main subfamilies based on their structural composition and the nature of their receptor subunits.

| Subfamily | Structural Composition | Examples of Receptors |
| :--- | :--- | :--- |
| **Subfamily 1** | Homodimers (two identical polypeptide chains) | IL-4 receptor, IL-7 receptor |
| **Subfamily 2** | Heterodimers (two different polypeptide chains) | IL-3 receptor, IL-5 receptor, IL-6 receptor |
| **Subfamily 3** | Heterodimer + an unrelated protein (e.g., Tac antigen) | IL-2 receptor and several other cytokine receptors sharing a common Î³ chain |

*Mnemonic:* **1 Ho, 2 He, 3 HeT** 
* **1 Ho**: Subfamily **1** = **Ho**modimers
* **2 He**: Subfamily **2** = **He**terodimers
* **3 HeT**: Subfamily **3** = **He**terodimer + **T**ac antigen

> [!warning] Diagram Alert
> Structure of the three subfamilies of the cytokine-receptor superfamily showing extra- and intra-cellular domains and associated tyrosine kinases

#### Key Structural Characteristics
Members of the cytokine-receptor superfamily share highly conserved structural motifs that are essential for their proper folding, ligand binding, and signaling. 

*   **Extracellular Domain:** 
    *   Contains four highly conserved cysteine residues.
    *   Contains a specific, highly conserved amino acid sequence motif known as the **Trp-Ser-X-Trp-Ser domain** (Tryptophan-Serine-X-Tryptophan-Serine).
*   **Intracellular Domain:** 
    *   Notably *lacks* intrinsic tyrosine kinase catalytic domains (unlike standard receptor tyrosine kinases such as the insulin receptor).

#### Mechanism of Action and Signal Transduction
Because the intracellular portion of the cytokine receptor lacks intrinsic enzymatic activity, it must recruit and activate separate intracellular enzymes to relay the signal to the [[nucleus]].

1.  **Ligand Binding:** The specific cytokine binds to the extracellular domain of the receptor.
2.  **Receptor Dimerization:** Ligand binding induces a conformational change that brings the receptor subunits together (dimerization or oligomerization).
3.  **Enzyme Activation:** The activated receptor complex interacts with and activates free cytoplasmic tyrosine kinases (most notably the Janus kinases or JAK family kinases).
4.  **Downstream Signaling:** The activated tyrosine kinases phosphorylate downstream targets (such as STAT proteins), which then translocate to the nucleus to regulate gene transcription and dictate the immune response.

#### Chemokine Receptors
While many cytokines use the superfamily described above, **[[chemokines]]** (chemoattractant cytokines that guide cell migration) utilize a completely different class of receptors. 

*   **Receptor Type:** Chemokine receptors belong to the family of **G-protein-coupled receptors** (GPCRs).
*   **Mechanism:** Binding of a chemokine to its GPCR activates intracellular [[G Proteins|G-proteins]].
*   **Physiological Effect:** This triggers downstream pathways that result in the extension of pseudopodia and the directed migration (chemotaxis) of immune effector cells (like [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]]) toward the site of [[inflammation]] or [[Hospital Infection Control|infection]].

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
