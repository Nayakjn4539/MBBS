---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 497
---

# Humoral Immunity

### Definition and Overview

Humoral immunity (or antibody-mediated immunity) is a major component of the acquired immune system that is primarily responsible for defending the body against extracellular microbes, particularly bacterial infections. It is mediated by circulating [[antibodies]] (also known as [[immunoglobulins]]) found in the γ-globulin fraction of [[plasma proteins]]. These antibodies are synthesized and secreted by plasma cells, which are the terminally differentiated forms of [[B lymphocytes]]. 

### Mechanism of Humoral Immunity 

The development of a robust humoral immune response requires a highly coordinated interaction between various immune cells. 

1. **Antigen Recognition:** When a foreign [[antigen]] first enters the body, it can bind directly to the appropriate surface receptors on naive [[B cells]].
2. **Antigen Presentation:** Simultaneously, an [[Antigen Presenting Cells|antigen-presenting cell]] (APC), such as a macrophage or dendritic cell, ingests and partially digests the same antigen. The APC then presents the peptide fragment on its surface bound to a [[major histocompatibility complex]] (MHC class II) molecule.
3. **T Cell Activation:** A naive CD4 T cell (helper T cell) forms an immune synapse with the APC, recognizing the antigen-MHC complex via its T cell receptor, and becomes activated to produce cytokines like interleukin-2 (IL-2).
4. **B Cell Activation and Clonal Expansion:** While a B cell can bind an antigen directly, a full and sustained antibody response requires physical contact and cytokine signals from the activated [[helper T cells]]. These signals trigger the B cell to multiply rapidly (clonal selection).
5. **Differentiation:** The activated B cells differentiate into antibody-producing plasma cells and long-lived memory B cells. The plasma cells release large quantities of specific antibodies into the circulation.

> [!warning] Diagram Alert
> flowchart showing the activation of B cells by helper T cells and antigen presenting cells to produce plasma cells

### Structure of Antibodies

Antibodies are large [[glycoproteins]] designed to recognize specific antigens and trigger immune effector functions. 

* **Basic Subunits:** The typical antibody molecule (like IgG) is composed of heavy and light polypeptide chains linked together by disulfide bonds.
* **Fab region (Fragment antigen-binding):** The variable regions of the heavy and light chains form the antigen-binding site, which gives the antibody its extreme specificity.
* **Fc region (Fragment crystallizable):** The constant region of the heavy chains forms the effector portion of the molecule. It is responsible for critical downstream immune functions such as complement binding and macrophage binding.

> [!warning] Diagram Alert
> schematic structure of an immunoglobulin G molecule showing Fab and Fc regions heavy and light chains and disulfide bonds

### Classes of Immunoglobulins

There are five primary classes of immunoglobulins based on their heavy chain structure: **IgG, IgA, IgM, IgE,** and **IgD**.

* **Mnemonic for Antibody Classes:** **GAMED** (Ig**G**, Ig**A**, Ig**M**, Ig**E**, Ig**D**)

| Characteristic | IgG | IgA | IgM | IgD | IgE |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Structure** | Monomer | Monomer (can form dimers/trimers with a J chain and secretory component) | Pentamer (joined around a J chain) | Monomer | Monomer |
| **Heavy Chain** | γ (Gamma) | α (Alpha) | μ (Mu) | δ (Delta) | ε (Epsilon) |
| **Molecular Weight** | 150,000 | 160,000 - 385,000 | 900,000 | 180,000 | 190,000 |
| **Plasma Level** | 1000 mg% | 200 mg% | 120 mg% | 3 mg% | 2 mg% |
| **Half-life** | 21 days | 6 days | 5 days | 3 days | 2 days |
| **Complement Activation** | Yes | Yes | Yes | No | No |
| **Placental Transfer**| Yes | No | No | No | No |

### Key Functions of Antibodies

Once secreted, antibodies circulate in the blood and mucosal fluids to neutralize and eliminate threats through several mechanisms:
* **Neutralization:** Antibodies directly attack and neutralize toxins and viral particles, preventing them from interacting with host cells. 
* **Complement System Activation:** The binding of antibodies (especially IgG and IgM) to pathogens activates the [[complement system]], which can directly lyse target cells.
* **Opsonization:** The Fc region of the antibody binds to receptors on [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]], flagging the pathogen and massively enhancing [[Phagocytosis|phagocytosis]].
* **Mucosal Defense:** Secretory IgA acts as a primary defense mechanism at mucosal surfaces (GI tract, respiratory tract) and is also secreted into breast milk to provide passive immune protection to infants.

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
