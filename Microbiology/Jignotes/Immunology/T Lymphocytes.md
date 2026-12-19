---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 372
---

# T Lymphocytes

### Development and Maturation of T Lymphocytes

T Lymphocytes (or T cells) are the chief mediators of [[Cell Mediated Immunity]] (CMI). They originate from Pluripotent hematopoietic stem cells in the Bone marrow and migrate to the [[Thymus]] for maturation, education, and acquisition of immunological competence.

**Stages of T Cell Maturation in the Thymus:**
1.  **Progenitor T cells**: Enter the thymic cortex.
2.  **Double negative T cells**: These cells lack both CD4 and CD8 surface markers.
3.  **Double positive T cells**: The cells begin expressing both CD4 and CD8 markers, along with the T-cell receptor (TCR).
4.  **Selection Processes**:
    *   **Positive selection**: Only T cells capable of recognizing Self-MHC molecules are allowed to survive.
    *   **Negative selection**: T cells that strongly react to self-antigens undergo [[Apoptosis]]. This process ensures [[Immunological tolerance]] and prevents autoimmune diseases.
5.  **Single positive T cells**: Surviving cells downregulate one of the coreceptors to become either strictly CD4+ T cells or CD8+ T cells before migrating to the [[Peripheral lymphoid organs]] (e.g., the Paracortical area of [[Lymph nodes]]).

> [!warning] Diagram Alert
> Flowchart illustrating the maturation stages of T lymphocytes in the thymus, starting from double negative, progressing to double positive, undergoing positive and negative selection, and exiting as single positive CD4 or CD8 T cells

### Structural Components

*   **T-cell receptor (TCR)**: The surface receptor responsible for recognizing a specific Antigenic epitope presented by [[Major Histocompatibility Complex]] (MHC) molecules.
*   **CD3 complex**: A pan-T cell marker physically associated with the TCR. It consists of multiple polypeptide chains ($\gamma$, $\delta$, $\epsilon$, $\zeta$) and transmits the activation signal into the cell cytoplasm upon antigen binding.

### Antigen Presentation and MHC Restriction

T cells cannot recognize free or native antigens. They only recognize processed Antigenic peptides presented by [[Antigen Presenting Cells|Antigen-presenting cells]] (APCs) in association with MHC molecules. This phenomenon is termed **[[Antigen Presentation#MHC Restriction|MHC restriction]]**.

> **Mnemonic for MHC Restriction: "The Rule of 8"**
> Multiply the CD number by the MHC class number to always get 8!
> *   **CD4+ T cells** $\times$ **MHC class II molecules** = 8
> *   **CD8+ T cells** $\times$ **MHC class I molecules** = 8

*   **Endocytic Pathway**: Exogenous antigens are processed by APCs (like [[Macrophages]] and [[Dendritic cells]]) and presented via MHC class II molecules to [[Helper T cells]] (CD4+).
*   **Cytosolic Pathway**: Endogenous antigens (e.g., viral or tumor antigens) are processed and presented via MHC class I molecules on all nucleated cells to Cytotoxic T cells (CD8+).

> [!warning] Diagram Alert
> Schematic diagram showing an Antigen-Presenting Cell presenting an antigen via MHC-II to the TCR of a CD4+ Helper T cell, and a target cell presenting an antigen via MHC-I to the TCR of a CD8+ Cytotoxic T cell

### Subpopulations of T Lymphocytes

T lymphocytes differentiate into distinct functional subsets based on their surface markers and cytokine profiles.

| T Cell Subset | Surface Marker | Primary Functions & Cytokines Secreted |
| :--- | :--- | :--- |
| **Th1 cells** | CD4+ | Secrete Interleukin-2 (IL-2) and Interferon-gamma (IFN-$\gamma$). Activate Macrophages and promote Cell Mediated Immunity against intracellular pathogens. |
| **Th2 cells** | CD4+ | Secrete IL-4, IL-5, IL-6, and IL-10. Activate [[B lymphocytes]] to differentiate into Plasma cells and produce antibodies (Antibody-mediated immunity). |
| **Th17 cells** | CD4+ | Secrete IL-17 and IL-22. Recruit [[Leukocyte Classification#Neutrophils\|Neutrophils]] and mediate inflammation; involved in autoimmune pathogenesis (e.g., [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]). |
| **Cytotoxic T cells ($T_C$)** | CD8+ | Recognize virally infected or tumor cells. Induce target cell lysis via the release of Perforins (create pores) and Granzymes (induce apoptosis). |
| **Regulatory T cells ($T_{reg}$)** | CD4+, CD25+, Foxp3+ | Maintain [[Immunological tolerance#Peripheral Tolerance\|Peripheral tolerance]] by suppressing self-reactive T cells. Deficiency in the *Foxp3* gene leads to IPEX syndrome. |
| **Memory T cells** | CD4+ or CD8+ | Long-lived cells that provide a rapid and robust Secondary immune response upon re-exposure to the same antigen. |

### Rare and Specialized T Cell Classes

*   **Gamma-Delta T cells ($\gamma\delta$ T cells)**: Found primarily in the gut mucosa as Intraepithelial lymphocytes. They possess a distinct TCR ($\gamma$ and $\delta$ chains), lack CD4 and CD8, and do not require MHC presentation. They bridge innate and acquired immunity.
*   **NK-T cells**: Share properties of both T cells and [[Natural Killer cells]]. They are found in the epithelium and lymphoid organs.

### Clinical and Laboratory Identification

*   **E-rosettes**: A classical in-vitro test where normal human T cells form rosettes when incubated with Sheep erythrocytes.
*   **Surface Markers**: CD3 is the universal T-cell marker. Subtyping heavily relies on CD4 and CD8 markers.
*   **Delayed-type hypersensitivity**: T cells (specifically $T_{dth}$ subsets) are the primary mediators of [[Type IV Hypersensitivity]] reactions (e.g., [[Mycobacterium Tuberculosis|Tuberculin skin test]], granuloma formation).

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
