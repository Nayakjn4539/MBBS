---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 150
---

# Antigen recognition

### Antigen Recognition in the Immune System

**Antigen recognition** is a fundamental process in both innate and adaptive immunity that enables the host to identify and mount a defense against foreign antigens, pathogens, and altered self-antigens. It is mediated by specialized receptors on the surface of immune cells.

#### Antigen Recognition by T Lymphocytes
Each T lymphocyte is genetically programmed to recognize a specific cell-bound antigen via an antigen-specific T cell receptor (TCR). 

*   **αβ TCR:** Present on 95% of [[T cells]]. These receptors recognize peptide antigens exclusively when presented by [[Major Histocompatibility Complex]] (MHC) molecules.
*   **γδ TCR:** Present on 5% of T cells. These receptors recognize peptides, lipids, and small molecules *without* the need for antigen presentation by MHC molecules. They are primarily located on epithelial surfaces (skin, mucosa, gastrointestinal tract) and protect against microbes entering these barriers.

> [!warning] Diagram Alert
> schematic representation of T cell receptor (TCR) complex binding to an MHC-peptide complex on an antigen-presenting cell

**Two-Signal Requirement for T-Cell Activation**
To mount an effective immune response, naïve T cells must receive two distinct signals:
1.  **Signal 1 (Antigen Recognition):** Triggered when the TCR recognizes the specific MHC-peptide complex.
2.  **Signal 2 (Costimulation):** Triggered by costimulatory molecules produced during the innate immune response to microbes. The principal costimulators are the B7 proteins (CD80 and CD86) expressed on [[Antigen Presenting Cells|antigen-presenting cells]], which bind to the CD28 receptor on naïve T cells. This ensures that adaptive immunity is activated by true pathogens and not harmless substances.

#### The Role of Major Histocompatibility Complex (MHC)
MHC molecules (encoded by the Human Leukocyte Antigen or HLA system in humans) act as the primary peptide display system of the adaptive immune system. They dictate which type of T cell will respond to a specific antigen. 

| Feature | MHC Class I | MHC Class II |
| :--- | :--- | :--- |
| **HLA Loci** | A, B, and C | DP, DQ, and DR |
| **Expression** | All nucleated cells and [[platelets]] | Only on antigen-presenting cells ([[dendritic cells]], [[macrophages]], [[B cells]]) |
| **Source of Antigen** | Intracellular proteins (broken down by [[Waste Disposal)#Proteasomes\|proteasomes]]) | Extracellular peptides (internalized via endosomes) |
| **Responding Cell** | Cytotoxic T cells (Killer T cells) | [[Helper T cells]] |
| **Coreceptor Required**| CD8 | CD4 |

#### Antigen Recognition by B Lymphocytes
Unlike T cells, [[B lymphocytes]] can directly recognize antigens without the need for processing or MHC presentation. 
*   **Receptor:** Recognition occurs via the B-cell antigen receptor complex (BCR).
*   **Components:** Membrane-bound antibodies, specifically of the [[IgM]] and [[IgD]] isotypes, serve as the antigen-binding components of the BCR on all mature, naïve B cells.
*   **Antigen Variety:** The BCR can recognize a wide variety of chemical structures, including proteins, polysaccharides, and lipids.
*   **Outcome:** Following stimulation by antigens and helper T-cell signals, B cells differentiate into antibody-secreting plasma cells and long-lived memory B cells.

#### Antigen-Presenting Cells (APCs)
APCs are specialized cells that capture, process, and display antigens to T lymphocytes. The major types include:
*   **Dendritic Cells:** The most efficient APCs, located in epithelia and most connective tissues. [[Langerhans Cell Histiocytosis|Langerhans cells]] are the specific dendritic cells found in the epidermis.
*   **Macrophages:** Widely distributed phagocytes that engulf microbes and protein antigens, process them, and present peptide fragments to T cells to initiate and enhance immune responses.
*   **B Lymphocytes:** Capable of internalizing antigens via their BCRs and presenting peptides to helper T cells.

> [!warning] Diagram Alert
> flowchart illustrating an antigen-presenting cell phagocytosing a microbe, processing it, and presenting the peptide via MHC to a naive T cell

#### Innate Immune Antigen Recognition
Before the adaptive immune system is engaged, microbes are initially recognized by the innate immune system. This acts as the first line of defense and is crucial for upregulating the costimulatory signals required for subsequent lymphocyte activation.
*   **Pattern Recognition Receptors (PRRs):** Receptors expressed on innate immune cells (like macrophages and [[Leukocyte Classification#Neutrophils|neutrophils]]) that detect common microbial motifs.
*   **Toll-like Receptors (TLRs):** Detect various pathogen-associated molecular patterns (PAMPs) and damage-associated molecular patterns (DAMPs) derived from microbes or necrotic cells.
*   **NOD-like Receptors (NLRs):** Cytosolic receptors that sense products from damaged cells (e.g., extracellular ATP, uric acid, loss of potassium ions). NLRs activate the inflammasome, a multiprotein complex that induces the secretion of active [[Cytokines\|interleukin-1]] ([[Cytokines|IL-1]]), a potent pro-inflammatory cytokine.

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
