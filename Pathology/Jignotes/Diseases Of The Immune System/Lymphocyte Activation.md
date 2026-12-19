---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 145
---

# Lymphocyte Activation

### Overview of Lymphocyte Activation
To mount an effective adaptive immune response, naive lymphocytes (immunologically inexperienced cells that have not yet encountered their specific antigen) must be activated. Upon encountering their specific antigen and receiving appropriate secondary signals, these lymphocytes undergo proliferation and differentiation into effector cells (which eliminate microbes) and long-lived memory cells (which provide rapid and heightened responses upon future exposure).

> [!warning] Diagram Alert
> Flowchart showing the progression of a naive lymphocyte encountering an antigen, receiving costimulatory signals, and differentiating into effector and memory cells

### The "Two-Signal" Hypothesis
The activation of antigen-specific lymphocytes requires two distinct signals to ensure that the immune system reacts only to pathogenic microbes and not to harmless environmental substances or self-antigens. 

*   **Signal 1 (Antigen Recognition):** Binding of the specific antigen to the antigen receptor on the lymphocyte (TCR on T cells, BCR on B cells).
*   **Signal 2 (Costimulation):** Molecules produced during the innate immune response to microbes (such as costimulators on [[Antigen Presenting Cells|antigen-presenting cells]] or cytokines). In the context of tumors or transplants, substances released from necrotic cells (damage-associated molecular patterns) may provide this second signal.

---

### T Lymphocyte Activation

#### 1. Antigen Recognition (Signal 1)
[[T lymphocytes]] cannot recognize free-floating antigens. They only recognize peptide fragments displayed by [[Major Histocompatibility Complex]] (MHC) molecules on the surface of antigen-presenting cells (APCs) such as [[macrophages]] and [[dendritic cells]].
*   **CD4+ helper T cells** recognize antigens presented by **MHC class II molecules**. These typically present extracellular/phagocytosed microbes.
*   **CD8+ cytotoxic T cells** recognize antigens presented by **MHC class I molecules**. These typically present intracellular/cytoplasmic microbes (e.g., viruses) and tumor antigens.

> **Mnemonic for MHC Restriction:** 
> **"Rule of 8"** 
> CD**4** × MHC **II** = 8
> CD**8** × MHC **I** = 8

#### 2. Costimulation (Signal 2)
Innate immune responses to microbes or adjuvants activate APCs to express costimulatory molecules.
*   The principal costimulators for T cells are the **B7 proteins** (specifically CD80 and CD86) expressed on activated APCs.
*   These B7 proteins are recognized by the **CD28 receptor** present on the surface of naive T cells.

#### 3. Intracellular Signaling and Proliferation
*   Activation of T cells by antigens or [[Cytokines|cytokines]] leads to the upregulation of several transcription factors, importantly **NF-κB**.
*   This stimulates the transcription of genes encoding growth cytokines, primarily **Interleukin-2** (IL-2), and its receptor.
*   IL-2 drives rapid clonal expansion (proliferation) of the activated T cells.

#### 4. Differentiation into Effector Subsets
Activated CD4+ T cells differentiate into specialized effector subsets depending on the cytokine environment:
*   **Th1 cells**: Produce Interferon-γ (IFN-γ) to activate macrophages via the classical pathway, enhancing their ability to kill intracellular microbes.
*   **Th2 cells**: Produce [[Interleukins|IL-4]], IL-5, and IL-13. These cytokines stimulate [[IgE]] production and activate [[Neutrophil Structure and Function|eosinophils]], mediating defense against helminthic parasites and playing a major role in allergic reactions.
*   **Th17 cells**: Produce [[Psoriasis|IL-17]]. They recruit [[Leukocyte Classification#Neutrophils|neutrophils]] and [[monocytes]] to destroy extracellular bacteria and fungi.

Activated CD8+ T cells differentiate into **Cytotoxic T lymphocytes** (CTLs) that directly kill infected cells or tumor cells harboring abnormal cytoplasmic proteins.

---

### B Lymphocyte Activation

#### 1. Antigen Recognition (Signal 1)
[[B lymphocytes]] recognize antigens directly via the **B-cell receptor** (BCR) complex, which includes membrane-bound [[IgM]] and [[IgD]] antibodies present on all mature, naive B cells. Antigens can be of various chemical types, including proteins, polysaccharides, and lipids.

#### 2. T-Cell Dependent Activation (For Protein Antigens)
Protein antigens generally cannot fully activate B cells on their own and require assistance from CD4+ helper T cells.
*   The B cell ingests the protein antigen, processes it, and presents peptide fragments on its MHC class II molecules to a helper T cell.
*   **Costimulation (Signal 2):** The activated helper T cell expresses **CD40 ligand** (CD40L) on its surface, which binds to the **CD40 receptor** on the B cell.
*   This second signal, along with specific T-cell derived cytokines, is absolutely necessary for **immunoglobulin class switching** (e.g., switching from IgM to IgG, IgA, or IgE) and affinity maturation.
*   *Note: A mutation in the gene encoding CD40L or CD40 receptor leads to [[Hyper-IgM syndrome]], characterized by an inability to class switch, resulting in elevated IgM and low IgG, IgA, and IgE.*

#### 3. T-Cell Independent Activation
Non-protein antigens (like polysaccharides and lipids) can directly activate B cells by cross-linking multiple BCRs, usually resulting in the production of IgM without significant class switching.

#### 4. Differentiation
Upon full activation, B cells differentiate into:
*   **Plasma cells**: Veritable protein factories capable of secreting hundreds to thousands of antibody molecules per second.
*   **Memory B cells**: Long-lived cells that mount rapid anamnestic responses upon re-exposure.

> [!warning] Diagram Alert
> Illustration showing T-dependent B cell activation featuring the interaction between CD40 on the B cell and CD40L on the T cell, along with cytokine release leading to plasma cell differentiation

---

### Key Molecules in Lymphocyte Activation

| Molecule | Cellular Location | Primary Function in Activation |
| :--- | :--- | :--- |
| **T-cell receptor** (TCR) | T Lymphocytes | Recognizes peptide-MHC complexes (Signal 1 for T cells) |
| **B-cell receptor** (BCR) | B Lymphocytes | Membrane-bound IgM/IgD that recognizes free antigens (Signal 1 for B cells) |
| **CD28 receptor** | Naive T Lymphocytes | Binds B7 on APCs to provide costimulation (Signal 2 for T cells) |
| **B7 proteins** (CD80/CD86) | Antigen-Presenting Cells | Binds CD28 on T cells to provide costimulation |
| **CD40 receptor** | B Lymphocytes | Binds CD40L to receive helper signals for class switching and activation |
| **CD40 ligand** (CD40L) | CD4+ Helper T cells | Binds CD40 on B cells, delivering critical activation signals (Signal 2 for B cells) |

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
