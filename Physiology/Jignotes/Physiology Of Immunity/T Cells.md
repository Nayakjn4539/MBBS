---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 514
---


# T Cells (T Lymphocytes)

T Cells, or **T lymphocytes**, are a primary subtype of white blood cells that play a central role in [[Cell Mediated Immunity#Cell-Mediated Immunity|Cell-Mediated Immunity]]. They account for 20% to 40% of the total circulating Leucocytes and are primarily responsible for fighting against intracellular organisms (like viruses and fungi), rejecting transplanted tissues, and destroying tumor cells.

### Development and Maturation
*   **Origin**: T Cells originate from Pluripotent Hemopoietic Stem Cells in the Bone Marrow. These give rise to Lymphoid Stem Cells, which then migrate to the [[Thymus]].
*   **Maturation in the Thymus**: In the Thymus, the progenitor cells differentiate into immunocompetent [[T Lymphocytes]] (or Thymocytes). During this process, they acquire specific T Cell Receptors (TCRs). 
*   **Negative Selection & Tolerance**: The Thymus acts as a strict processing center. Lymphocytes that react aggressively against the body's own host tissues are destroyed. This critical process ensures [[Immunological Tolerance]] to self-antigens.

> [!warning] Diagram Alert
> Flowchart showing the origin of pluripotent stem cells in the bone marrow, migration to the thymus, maturation into CD4+ and CD8+ T cells, and distribution into peripheral lymphoid organs

### Types of T Cells
Based on their surface markers and physiological functions, T Cells are broadly classified into several categories:

#### 1. Helper T Cells (CD4+ T Cells)
These cells possess the CD4 surface protein and orchestrate the overall immune response. Upon activation, they secrete specific cytokines that dictate the behavior of other immune cells. Depending on the cytokine environment, [[Helper T Cells]] differentiate into various distinct subsets:

| T Cell Subtype | Primary Cytokines Secreted | Major Immune Reactions / Functions |
| :--- | :--- | :--- |
| **Th1 Cells** | Interleukin-2 (IL-2), Interferon-gamma (IFN-γ) | Mediate [[Cellular Immunity]]; Activate [[Macrophages]] and Cytotoxic T Cells; defend against intracellular pathogens. |
| **Th2 Cells** | [[Interleukins\|IL-4]], IL-5, [[Cytokines\|IL-6]], IL-10, IL-13 | Mediate [[Humoral Immunity]]; Stimulate [[B Cells]] to produce antibodies (especially [[IgE]]); activate [[Eosinophil Structure and Function\|Eosinophils]] and Mast Cells. |
| **Th17 Cells** | [[Psoriasis\|IL-17]], IL-22 | Promote recruitment of [[Leukocyte Classification#Neutrophils\|Neutrophils]] and [[Monocytes]]; defend against extracellular bacteria and fungi; highly implicated in [[Autoimmune Diseases]]. |
| **Regulatory T Cells (Treg)** | IL-10, TGF-beta | Suppress and dampen T cell-driven immune responses; maintain Immune Tolerance and prevent autoimmunity. |

*Mnemonic for Th1 vs Th2 functions:* **Th1** is for **1**nside the cell (intracellular pathogens/viruses). **Th2** is for **2**hings outside (extracellular parasites/allergies/antibodies).

#### 2. Cytotoxic T Cells (CD8+ T Cells)
*   **Function**: These are the "killer cells" of the immune system, possessing the CD8 surface protein. They directly attack and destroy virally infected cells, cancer cells, and transplanted allografts.
*   **Mechanism of Killing**: Upon specific binding to an infected or abnormal cell, Cytotoxic T Cells secrete hole-forming proteins called **Perforins**. These proteins punch circular holes in the target cell membrane, allowing fluid to rapidly enter and cytotoxic enzymes (like granzymes) to initiate [[Apoptosis]] and cellular lysis.

#### 3. Memory T Cells
A small subset of activated T cells remains in the Lymphoid Tissues for years or even a lifetime. These **Memory T Cells** do not actively fight the current infection but are highly sensitized. Upon re-exposure to the exact same [[Antigen]], they bypass the initial antigen-presentation processing and immediately proliferate into millions of effector T cells to mount a rapid and massive immune response.

### T Cell Receptors (TCR)
To recognize specific antigens, T cells express unique receptor complexes on their surface known as T Cell Receptors (TCRs). 
*   **$\alpha\beta$ T Cells**: About 95% of circulating T cells possess a TCR made of one alpha ($\alpha$) and one beta ($\beta$) polypeptide chain.
*   **$\gamma\delta$ T Cells**: The remaining 5% of T cells possess a TCR made of gamma ($\gamma$) and delta ($\delta$) chains. These are prominently located in the mucosa of the [[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]] and serve as an important link between [[Innate Immunity]] and [[Acquired Immunity]].

### Mechanism of T Cell Activation
T Cells cannot recognize free-floating foreign antigens directly. They require the antigen to be captured, processed, and presented by [[Antigen Presenting Cells|Antigen-Presenting Cells]] (APCs), such as Macrophages or [[Dendritic Cells]].

1.  **Antigen Processing**: An Antigen-Presenting Cell ingests the foreign pathogen, partially digests it, and couples the peptide fragments to [[Major Histocompatibility Complex]] (MHC) molecules on its surface.
2.  **Antigen Presentation**:
    *   **MHC Class I** proteins present endogenous antigens to **CD8+ Cytotoxic T Cells**.
    *   **MHC Class II** proteins present exogenous antigens to **CD4+ Helper T Cells**.
3.  **The Immunologic Synapse**: The T Cell Receptor binds to the MHC-antigen complex. However, for full activation, a "second signal" or co-stimulation is required (e.g., binding of adhesion molecules and surrounding proteins between the APC and T cell). 
4.  **Clonal Expansion**: If both signals occur, the T cell becomes activated, secretes Interleukin-2 (acting in an autocrine fashion), and undergoes massive proliferation to form a clone of effector cells designed to eliminate the specific pathogen.

> [!warning] Diagram Alert
> Illustration of an Immunologic Synapse showing an Antigen-Presenting Cell presenting an antigen fragment via an MHC Class II molecule to a CD4 receptor and TCR on a Helper T Cell

### Distribution in the Body
After maturation, T Cells circulate in the blood and populate specific zones within the secondary Lymphoid Organs:
*   **[[Lymph Nodes]]**: Concentrated in the **paracortex** (the T-cell zone), situated between the cortical follicles and the medulla.
*   **[[Spleen]]**: Concentrated in the **periarteriolar lymphoid sheaths (PALS)** of the white pulp.
*   **Blood**: They constitute the vast majority (about 80%) of the circulating lymphocytes in the peripheral blood.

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
