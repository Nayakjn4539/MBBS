---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 381
---

# Antigen Presentation

### Definition and Core Concept
Antigen presentation is a highly coordinated immunological process by which host cells capture antigens, process them into smaller antigenic peptides, and display them on the cell surface bound to [[Major histocompatibility complex]] (MHC) molecules. This step is absolutely essential for the induction of an immune response because [[T cells]] cannot recognize free, native antigens directly; they only recognize antigens that have been properly processed and presented. 

### Professional Antigen-Presenting Cells (APCs)
While almost all nucleated cells can present certain types of antigens, **professional APCs** are specialized cells primarily responsible for presenting antigens to helper T cells to initiate a comprehensive immune response. The major professional [[Antigen Presenting Cells|Antigen-presenting cells]] include:
*   **[[Dendritic cells]]:** The most potent APCs. They are found in lymphoid organs and under the skin/mucosa (e.g., [[Langerhans Cell Histiocytosis|Langerhans cells]]) and are highly efficient at trapping and processing microbial antigens.
*   **[[Macrophages]]:** They phagocytose foreign particles, process them within phagolysosomes, and present the peptide fragments to T cells.
*   **[[B cells]]:** They recognize specific antigens via surface immunoglobulins, endocytose them, and present the processed peptides to activated helper T cells, which in turn secrete cytokines to stimulate antibody production.

### Pathways of Antigen Presentation
There are two well-defined pathways used by the immune system to process and present antigens. They differ based on the origin of the antigen and the type of MHC molecule involved.

#### 1. Cytosolic Pathway (Endogenous Pathway)
This pathway handles antigens that are generated *inside* the host cell.
*   **Target Antigens:** Endogenous antigens such as viral antigens and tumor antigens.
*   **Processing:** Proteins synthesized in the cytosol are degraded into smaller peptides (typically 8-10 amino acids long).
*   **MHC Association:** These peptides are transported into the endoplasmic reticulum and complexed with **MHC class I molecules**.
*   **Presentation Site:** Occurs on the surface of almost all nucleated cells.
*   **Cellular Target:** The MHC I-peptide complex is presented to **CD8 T cells** (Cytotoxic T lymphocytes).

#### 2. Endocytic Pathway (Exogenous Pathway)
This pathway handles extracellular antigens that are taken up by the host cell from the outside environment.
*   **Target Antigens:** Exogenous antigens such as extracellular bacteria, fungi, and bacterial toxins.
*   **Processing:** Antigens are internalized via phagocytosis or endocytosis and degraded into peptides (typically 13-18 amino acids long) within acidic endosomes and lysosomes.
*   **MHC Association:** These peptides are complexed with **MHC class II molecules**.
*   **Presentation Site:** Occurs exclusively on the surface of professional Antigen-presenting cells (APCs).
*   **Cellular Target:** The MHC II-peptide complex is presented to **[[Cell Mediated Immunity|CD4 T cells]]** (Helper T lymphocytes).

### Comparison of Antigen Presentation Pathways

| Property | Cytosolic Pathway | Endocytic Pathway |
| :--- | :--- | :--- |
| **Nature of Antigen** | Endogenous antigens (intracellular) | Exogenous antigens (extracellular) |
| **Antigen Processed into** | 8–10 amino acid long peptides | 13–18 amino acid long peptides |
| **Complexed with** | MHC class I molecules | MHC class II molecules |
| **Presented by** | All nucleated cells | Antigen-presenting cells (APCs) |
| **Presented to** | CD8 T cells | CD4 T cells |

### MHC Restriction
For an effective immune response, T cells will only recognize and accept a processed antigen if the Antigen-presenting cells and the T cells possess surface determinants coded by the exact same MHC genes. This vital immunological rule is known as **[[Antigen Presentation#MHC Restriction|MHC restriction]]**.

> [!warning] Diagram Alert
> flowchart comparing cytosolic and endocytic pathways of antigen presentation showing intracellular vs extracellular antigen processing and binding to mhc class i vs class ii molecules

### Helpful Mnemonic
To easily remember which MHC class pairs with which T cell type, use the **"Rule of 8"**:
*   **MHC I** × **CD8** = 8 (Endogenous pathway)
*   **MHC II** × **CD4** = 8 (Exogenous pathway)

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
