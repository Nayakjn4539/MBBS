---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 852
---

# Pro-Opiomelanocortin

### Overview of Pro-Opiomelanocortin (POMC)
Pro-Opiomelanocortin (POMC) is a large precursor protein, or prohormone, that is synthesized in pituitary cells, neurons, and other tissues. It undergoes complex post-translational processing via proteolytic cleavage to generate a variety of smaller, biologically active [[peptide hormones]], including [[adrenocorticotropic hormone]] (ACTH), melanocyte-stimulating hormones (MSHs), lipotropins (LPH), and endogenous opioids.

*Mnemonic to remember the major derivatives of POMC:* **POMC** makes **A**ll **M**y **L**ittle **E**ndorphins -> **A**CTH, **M**SH, **L**ipotropin, **E**ndorphins.

### Synthesis and Enzymatic Cleavage
*   **Gene Expression**: Transcription of the POMC gene is promoted by TPIT, a transcription factor involved in the differentiation of [[corticotropes]] in the anterior pituitary.
*   **Enzymatic Cleavage**: The conversion of the POMC prohormone into its active bioactive peptides is mediated by specific enzymes called [[Prohormones#Prohormone Convertases|prohormone convertases]] (PCs), primarily **PC1** and **PC2**. 
*   **Cleavage Sites**: Proteolytic cleavage typically occurs at pairs of basic amino acid residues, most notably at Lys-Arg or Arg-Arg sites within the parent molecule.

### Tissue-Specific Processing
The processing of POMC is highly tissue-specific and depends heavily on which prohormone convertases are expressed within the given cell type.

1.  **Anterior Lobe of the Pituitary (AL)**
    *   Contains corticotropes that express only **PC1**.
    *   Consequently, POMC is primarily cleaved to yield ACTH and beta-lipotropin ($\beta$-LPH).
    *   These serve as the major functional secretory products from the anterior lobe, releasing ACTH as a definitive bioactive peptide.
2.  **Intermediate Lobe of the Pituitary (IL) and Other Tissues**
    *   Cells in the intermediate lobe (as well as certain [[keratinocytes]] and specific neuronal cell types) express both **PC1** and **PC2**.
    *   This allows for the further secondary cleavage of the primary products.
    *   ACTH is further cleaved into **$\alpha$-MSH** and corticotropin-like intermediate-lobe peptide (CLIP).
    *   $\beta$-LPH is further cleaved into **$\gamma$-LPH** and **$\beta$-endorphin**.

### Major Peptide Derivatives of POMC
POMC yields several distinct families of peptide hormones, each with specialized physiological roles.

*   **Adrenocorticotropic Hormone (ACTH)**: Contains 39 amino acids and is secreted primarily from the anterior pituitary.
*   **Melanocyte-Stimulating Hormones (MSHs)**:
    *   **$\alpha$-MSH** (amino acids 1-13): Derived from the cleavage of ACTH.
    *   **$\beta$-MSH** (amino acids 84-101): Derived from the cleavage of $\gamma$-LPH.
    *   **$\gamma$-MSH** (-55 to -44): Located within the amino-terminal fragment of the POMC molecule.
*   **Lipotropins (LPH)**:
    *   **$\beta$-LPH** (amino acids 42-134): A primary cleavage product alongside ACTH.
    *   **$\gamma$-LPH** (amino acids 42-101): Derived from the secondary cleavage of $\beta$-LPH.
*   **Endogenous Opioid Peptides**:
    *   **$\beta$-Endorphin** (amino acids 104-134): Cleaved from $\beta$-LPH, acting as a potent endogenous opioid.
    *   **Met-enkephalin** (amino acids 104-108): The specific amino acid sequence for this peptide is contained directly within the structure of $\beta$-endorphin.

#### Summary of Cleavage Products

| Precursor / Parent Peptide | Primary Cleavage Products (Anterior Lobe) | Secondary Cleavage Products (Intermediate Lobe) |
| :--- | :--- | :--- |
| **POMC** | Amino-terminal fragment | $\gamma$-MSH |
| | ACTH (1-39) | $\alpha$-MSH (1-13), CLIP (18-39) |
| | $\beta$-LPH (42-134) | $\gamma$-LPH (42-101), $\beta$-Endorphin (104-134) |
| | | $\beta$-MSH (84-101) *(from $\gamma$-LPH)* |

> [!warning] Diagram Alert
> Schematic representation of the preproopiomelanocortin (POMC) molecule, detailing the sequence of Lys-Arg cleavage sites that form the distinct ACTH, LPH, MSH, and endorphin fragments across the anterior and intermediate lobes

### Pathophysiological Significance
*   **TPIT Gene Mutations**: Rare mutations in the human *TPIT* gene result in an isolated ACTH deficiency. This leads to a form of secondary adrenal insufficiency that demands lifelong replacement therapy with [[glucocorticoids]].
*   **PC1 Mutations**: Rare genetic mutations in the PC1 enzyme disrupt the proper processing of POMC into its downstream products. In humans, this presents clinically with extreme childhood obesity, defects in glucose homeostasis, low glucocorticoid levels, [[Erectile Dysfunction|hypogonadism]] with loss of menstrual cycles, and significant gastrointestinal dysfunction.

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
