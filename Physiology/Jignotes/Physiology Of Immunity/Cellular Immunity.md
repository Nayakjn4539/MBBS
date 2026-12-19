---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 496
---

# Cellular Immunity

### Overview of Cellular Immunity

Cellular immunity (or cell-mediated immunity) is a branch of the adaptive immune system mediated primarily by [[T lymphocytes]] (T cells). Unlike humoral immunity which relies on circulating antibodies, cellular immunity involves direct cellular actions to eliminate threats. 

It is highly specific and particularly effective in defending the body against:
*   **Intracellular organisms:** Such as viruses, parasites, fungi, and specific bacteria like the tubercle bacillus.
*   **Abnormal Host Cells:** Such as [[Molecualr Basis of Cancer|cancer cells]] and tumor cells.
*   **Foreign Tissue:** It is the primary mechanism responsible for [[transplant rejection]] and delayed allergic reactions (delayed hypersensitivity).

> [!warning] Diagram Alert
> Flowchart illustrating the development of cellular immunity from antigen presentation to T cell activation and target cell destruction

### Steps of the Cellular Immune Response

The mechanism of cell-mediated immunity is a highly regulated, step-wise cascade:

#### 1. Antigen Processing and Presentation
Because T cells cannot recognize free-floating antigens directly, the antigen must first be processed.
*   An [[Antigen Presenting Cells|antigen-presenting cell]] (APC), such as a macrophage or dendritic cell, ingests the pathogen via [[Phagocytosis|phagocytosis]].
*   Inside the APC, the antigen undergoes partial digestion into smaller peptide fragments within a vesicle.
*   The APC synthesizes [[Major Histocompatibility Complex]] (MHC) molecules.
*   The vesicles containing the digested antigen fragments fuse with the MHC molecules, and this MHC-antigen complex is transported to and incorporated on the outer cell membrane of the APC.

#### 2. Recognition and The Immune Synapse
*   The APC presents the antigen fragment to a naive immunocompetent lymphocyte. 
*   The T cell receptor (TCR) on the surface of the T cell binds specifically to the MHC-peptide complex on the APC, forming an [[immune synapse]].

> **Mnemonic: The "Rule of 8" for T-Cell Recognition**
> To remember which T cells bind to which MHC class, multiply the CD number by the MHC number. The product is always 8!
> *   **CD4+ T cells** bind to **MHC-II** (4 x 2 = 8).
> *   **CD8+ T cells** bind to **MHC-I** (8 x 1 = 8).

#### 3. Activation and Clonal Selection
*   Upon successful binding at the immune synapse, the naive CD4+ T cell is activated and begins to secrete [[Cytokines|cytokines]], most notably interleukin-2 (IL-2).
*   IL-2 acts in an autocrine fashion (acting on the cell that secreted it) to stimulate rapid cell division and multiplication. 
*   This massive proliferation forms a clone of specific, antigen-reactive T cells, a process known as clonal selection.

#### 4. Target Cell Destruction
Once activated, cytotoxic T cells (CD8+ cells, also known as killer cells) track down and destroy host cells that bear the specific antigen. 
*   The cytotoxic T cells bind tightly to the target cells via specific receptor proteins.
*   They secrete specialized hole-forming proteins called **perforins** that literally punch round pores into the membrane of the target cell.
*   Extracellular fluid rapidly rushes into the cell through these pores.
*   The T cells simultaneously release cytotoxic enzymes directly into the attacked cell, initiating **[[apoptosis]]** (programmed cell death).
*   The targeted cell becomes greatly swollen and quickly dissolves.

---

### Subsets of T Lymphocytes

Most circulating T cells (~90%) are **αβ T cells**, which possess TCRs made of alpha and beta polypeptide units. About 10% are **γδ T cells**, which are prominent in the mucosa of the gastrointestinal tract and secrete cytokines that form a crucial link between innate and acquired immunity.

When activated, naive CD4+ helper T cells can differentiate into several specialized subsets, each producing specific lymphokines to orchestrate different immune responses. 

| T-Helper Subset | Inducing Cytokines | Major Lymphokines Secreted | Major Immune Reactions |
| :--- | :--- | :--- | :--- |
| **TH1 cells** | IFN-γ, IL-12 | IFN-γ, IL-2, TNF-α, GM-CSF | [[Macrophage activation]]; stimulates IgG antibody production |
| **TH2 cells** | IL-4 | IL-4, IL-5, IL-6, IL-10, IL-13 | Stimulates IgE production; activates mast cells and [[Neutrophil Structure and Function\|eosinophils]] |
| **TH17 cells** | TGF-β, IL-1, IL-6, IL-23 | IL-17, IL-22 | Recruitment of [[Leukocyte Classification#Neutrophils\|neutrophils]] and [[monocytes]] |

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
