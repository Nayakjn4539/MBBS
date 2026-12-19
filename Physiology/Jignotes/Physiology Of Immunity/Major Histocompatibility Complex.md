---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 502
---

# Major Histocompatibility Complex

### Major Histocompatibility Complex (MHC)

The Major Histocompatibility Complex (MHC) is a cluster of genes that encode for specialized surface [[glycoproteins]] critical for the immune system to recognize foreign molecules. These molecules bind to peptide fragments derived from pathogens and display them on the cell surface for recognition by the appropriate [[T cells]].

#### Types of MHC Molecules
There are two primary classes of MHC antigens involved in adaptive immunity: **MHC Class I** and **MHC Class II**. 

##### 1. MHC Class I (MHC-I)
*   **Location:** Found on the cell membranes of almost all nucleated cells in the body (notably absent on red blood cells).
*   **Structure:** Composed of a 45-kDa heavy chain (which has three α subunits: α1, α2, and α3) associated noncovalently with a smaller β2-microglobulin subunit.
*   **Peptide Size:** The antigen-binding groove typically accommodates smaller peptide fragments containing **8 to 10 amino acids**.
*   **Source of Antigen:** MHC-I presents **endogenous antigens** (intracellularly synthesized proteins). Normal cellular proteins or foreign proteins (e.g., from a virus infecting the cell) are degraded by [[Waste Disposal)#Proteasomes|proteasomes]] in the cytoplasm. The resulting peptide fragments are transported into the [[endoplasmic reticulum]] where they bind to the MHC-I molecule.
*   **Target Cell:** Presents antigens to **CD8+ Cytotoxic T cells**, which can then destroy the infected or mutated cell.

##### 2. MHC Class II (MHC-II)
*   **Location:** Expressed exclusively on the surface of professional [[Antigen Presenting Cells]] (APCs), which include [[macrophages]], [[dendritic cells]], [[B cells]], as well as thymus cells and activated T cells.
*   **Structure:** A heterodimer made up of a 29- to 34-kDa α chain (with two subunits: α1, α2) associated noncovalently with a 25- to 28-kDa β chain (with two subunits: β1, β2).
*   **Peptide Size:** The binding groove accommodates slightly larger peptide fragments containing **13 to 17 amino acids**.
*   **Source of Antigen:** MHC-II presents **exogenous antigens** (extracellular pathogens). Organisms such as bacteria are internalized into the cell by [[endocytosis]], partially digested in late endosomes or [[lysosomes]], and then loaded onto MHC-II molecules.
*   **Target Cell:** Presents antigens to **CD4+ [[Helper T cells]]**, which then coordinate the immune response by activating other cells (like B cells and macrophages) via [[Cytokines|cytokines]].

> [!warning] Diagram Alert
> Structure of MHC Class I and MHC Class II molecules showing their respective subunits, peptide-binding grooves, and their interaction with CD8+ and CD4+ T cell receptors

---

#### Comparison of MHC Class I and MHC Class II

| Feature | MHC Class I | MHC Class II |
| :--- | :--- | :--- |
| **Cellular Distribution** | All nucleated body cells (except RBCs) | Professional Antigen Presenting Cells (APCs), thymus cells, activated T cells |
| **Subunit Structure** | 3 α subunits + 1 β2-microglobulin | 2 α subunits + 2 β subunits (Heterodimer) |
| **Peptide Length Bound** | 8 – 10 amino acids | 13 – 17 amino acids |
| **Antigen Source** | Intracellular/Endogenous (e.g., viral, tumor) | Extracellular/Exogenous (e.g., phagocytosed bacteria) |
| **Processing Organelle** | [[Proteasome]] and Endoplasmic Reticulum | Late Endosomes / Lysosomes |
| **Responding T Cell** | CD8+ Cytotoxic T cells | CD4+ Helper T cells |

---

#### Mechanism of Antigen Recognition by T Cells

For a T cell to become activated, it cannot recognize an antigen in isolation; the antigen must be properly presented by an MHC molecule. 
1. **Formation of the Complex:** Once the protein is digested into peptide fragments, these fragments bind to the corresponding MHC molecule inside the cell and are trafficked to the cell surface via [[exocytosis]].
2. **The Immunologic Synapse:** The MHC-Antigen complex on the surface of the APC interacts directly with the T Cell Receptor (TCR) on the T lymphocyte. The TCR is typically a heterodimer made of α and β subunits that physically recognize both the MHC protein and the displayed peptide.
3. **Co-receptor Binding:** The interaction is stabilized by co-receptors. The CD8 protein on cytotoxic T cells selectively binds to MHC-I, whereas the CD4 protein on helper T cells selectively binds to MHC-II. 

> **Mnemonic:** 
> *The Rule of 8!* To remember which MHC class pairs with which T-cell CD marker, the product is always 8.
> *   **CD8** × **MHC I** = 8
> *   **CD4** × **MHC II** = 8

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
