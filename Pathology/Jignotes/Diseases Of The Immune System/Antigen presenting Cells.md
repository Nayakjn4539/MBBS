---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 149
---

# Antigen presenting Cells

### Antigen-Presenting Cells (APCs)

[[Antigen Presenting Cells|Antigen-presenting cells]] (APCs) are a highly specialized group of immune cells whose primary function is to capture, process, and display foreign antigens to [[T lymphocytes]], thereby forming a critical bridge between [[innate immunity]] and [[adaptive immunity]]. They are essential for the activation of naïve T cells and the initiation of a targeted immune response.

#### Major Types of Professional APCs

A simple mnemonic to remember the three main professional APCs is **DMB** (like a "Doctor's Medical Bag" carrying essential tools): **D**endritic cells, **M**acrophages, and **B** lymphocytes.

**1. [[Dendritic Cells]] (DCs)**
*   **Characteristics**: These are the most efficient and potent professional APCs in the immune system.
*   **Location**: Found widely distributed in epithelia, mucosa, lymph, and blood.
*   **Subtypes**: [[Langerhans Cell Histiocytosis|Langerhans cells]] are a specialized subtype of dendritic cells located exclusively within the epidermis of the skin. 

**2. [[Macrophages]]**
*   **Characteristics**: Highly phagocytic cells belonging to the [[mononuclear phagocyte system]].
*   **Location**: Wide distribution throughout all body tissues (e.g., [[Kupffer cells]] in the liver, alveolar macrophages in the lungs, microglia in the central nervous system).
*   **Function**: They process the antigens present in phagocytosed microbes and protein antigens. Following processing, the antigen is presented to [[T Cells|T-cells]], activating them. They also serve as key effector cells in [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]].

**3. [[B Lymphocytes]]**
*   **Characteristics**: In addition to their primary role in producing antibodies, B cells serve as highly efficient APCs. 
*   **Function**: They internalize antigens bound to their specific surface immunoglobulins, process them, and present them to [[helper T cells]] to secure the signals required for their own activation and differentiation into antibody-secreting plasma cells.

**4. Follicular Dendritic Cells (FDCs)**
*   **Location**: Reside exclusively in the germinal centers of lymphoid follicles within the [[spleen]] and [[lymph nodes]].
*   *Note*: Unlike classic dendritic cells, they do not process and present antigens via MHC class II to T cells. Instead, they trap intact antigen-antibody complexes on their surfaces for recognition by B cells. 
*   **Pathological significance**: FDCs act as a major reservoir for the [[Human immunodeficiency virus]] (HIV) in [[acquired immunodeficiency syndrome]] (AIDS).

#### Mechanism of Antigen Processing and Presentation

> [!warning] Diagram Alert
> Flowchart illustrating an APC engulfing a microbe, processing it in an endosome, loading the peptide onto an MHC Class II molecule, and presenting it to a CD4+ T cell receptor with B7-CD28 costimulation

The ability of professional APCs to activate T cells relies on a highly regulated sequence of intracellular events and surface molecular interactions:

1.  **Antigen Uptake**: Extracellular peptides and microbes are taken into the APC via endosomes. 
2.  **Processing**: The internalized proteins are degraded into smaller peptide fragments within the phagolysosome.
3.  **MHC Class II Loading**: These peptide fragments are bound to MHC class II molecules (encoded by HLA-DP, HLA-DQ, and HLA-DR loci). Class II proteins are expressed exclusively on professional APCs (B cells, macrophages, and dendritic cells).
4.  **Presentation (Signal 1)**: The MHC-peptide complex is transported to the cell surface and presented to the specific T cell receptor (TCR) of CD4+ T cells (helper T cells).
5.  **Costimulation (Signal 2)**: For full T-cell activation, the APC must provide a secondary signal. This is typically achieved when B7 proteins (CD80 and CD86) on the APC bind to the CD28 receptor on the naïve T cell. Without this second signal, the T cell becomes anergic (unresponsive).

#### Comparison of Professional Antigen-Presenting Cells

| Feature | Dendritic Cells | Macrophages | B Lymphocytes |
| :--- | :--- | :--- | :--- |
| **Primary Location** | Epithelial surfaces, mucosal barriers, blood, lymph | Connective tissues, lymphoid organs, specialized tissue niches | Lymphoid follicles, peripheral blood |
| **Antigen Uptake** | Pinocytosis and phagocytosis | Phagocytosis (especially of opsonized microbes) | Receptor-mediated endocytosis (via surface Ig) |
| **Primary Role as APC** | Capturing antigens and migrating to lymph nodes to activate *naïve* T cells | Presenting to *effector* T cells to initiate local tissue inflammation | Presenting to helper T cells to stimulate robust [[humoral immunity]] |
| **MHC Class II Expression** | Constitutive; highly upregulated upon activation | Inducible by cytokines (e.g., Interferon-gamma) | Constitutive |

#### Clinical and Pathological Significance

*   **HIV Infection**: Macrophages and Dendritic cells are critical targets for HIV. Macrophages express the CD4 receptor and chemokine co-receptors (CCR5), allowing them to act as early portals of infection and long-term viral reservoirs, especially in late-stage disease. Furthermore, infected monocytes can transport the virus across the blood-brain barrier, leading to central nervous system involvement.
*   **[[Autoimmune Diseases]]**: Defective antigen presentation or presentation of self-antigens mimicking microbial peptides (molecular mimicry) by APCs can erroneously activate self-reactive T cells, culminating in systemic autoimmunity (e.g., [[Systemic Lupus Erythematosus]]).
*   **[[Granulomatous Inflammation]]**: In chronic infections like [[Tuberculosis]], macrophages functioning as APCs interact with T-helper cells, which secrete cytokines like IFN-gamma. This transforms the macrophages into epithelioid cells and Langhans giant cells, forming a protective (but tissue-damaging) granuloma.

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
