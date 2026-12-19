---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 141
---

# Adaptive Immunity

Adaptive Immunity (also known as acquired immunity) is the highly specific, powerful, and specialized defense mechanism of the human body. Unlike innate immunity, it develops slowly but provides long-lasting protection against specific pathogens by generating Immunologic memory. 

The adaptive immune system consists of [[Lymphocytes]] and their products, including [[Antibodies]]. It is fundamentally divided into two distinct but interconnected types: [[Humoral Immunity]] and [[Cell Mediated Immunity#Cell-Mediated Immunity|Cell-Mediated Immunity]].

### Types of Adaptive Immunity
| Feature | Humoral Immunity | Cell-Mediated Immunity |
| :--- | :--- | :--- |
| **Mediating Cells** | [[B Lymphocytes]] (B cells) | [[T Lymphocytes]] (T cells) |
| **Principal Defense** | Extracellular microbes and their toxins | Intracellular microbes (e.g., viruses, mycobacteria) |
| **Effector Mechanism** | Secretion of Antibodies by Plasma cells | Direct cytotoxicity, Macrophage activation via [[Cytokines]] |
| **Antigen Recognition** | Free antigens in blood, lymph, and mucosal surfaces | Peptide antigens displayed by [[Major Histocompatibility Complex]] (MHC) molecules on host cells |

> [!warning] Diagram Alert
> Flowchart illustrating the activation pathways of Humoral Immunity versus Cell-Mediated Immunity starting from a common naive stem cell

### Cells of the Adaptive Immune System
The cells of the adaptive immune system continuously circulate among lymphoid tissues and vascular systems, providing full-body immune surveillance. 

#### 1. T Lymphocytes
T Lymphocytes are bone marrow-derived cells that undergo maturation in the thymus. They constitute 75-80% of circulating blood lymphocytes and are the master regulators of the immune system. They recognize highly specific cell-bound antigens via the T-cell receptor (TCR). T cells are divided into several functional subsets:
*   **Helper T Lymphocytes (CD4+ T cells):** Recognize antigens presented by Class II MHC molecules. Upon activation, they secrete Cytokines that stimulate B cells to make antibodies and activate macrophages to destroy phagocytosed microbes. Subsets include TH1, TH2, and TH17 cells, each producing distinct cytokine profiles.
*   **Cytotoxic T Lymphocytes (CD8+ CTLs):** Recognize antigens presented by Class I MHC molecules. Their primary role is to directly kill infected cells or tumor cells by forming pores (perforin) and inducing apoptosis (granzymes).
*   **Regulatory T Lymphocytes (Tregs):** A specialized subset that suppresses immune reactions, maintaining Immunologic tolerance to self-antigens and preventing autoimmune diseases.

> **Mnemonic:** 
> *The Rule of 8* for T-cell receptor binding:
> **CD4** binds to **MHC II** (4 × 2 = 8)
> **CD8** binds to **MHC I** (8 × 1 = 8)

#### 2. B Lymphocytes
B Lymphocytes develop and mature in the bone marrow. They comprise 10-20% of circulating lymphocytes and are the sole cells capable of producing Antibodies. 
*   **Antigen Recognition:** Naive B cells recognize antigens via the B-cell receptor (BCR) complex, which typically contains membrane-bound [[IgM#Immunoglobulin M|Immunoglobulin M]] (IgM) and Immunoglobulin D (IgD).
*   **Effector Function:** Upon stimulation by an antigen and T-helper cell signals, B cells differentiate into antibody-secreting Plasma cells or long-lived Memory B cells. 

#### 3. [[Antigen Presenting Cells|Antigen-Presenting Cells]] (APCs)
For adaptive immunity to be triggered, antigens must be captured, processed, and displayed to lymphocytes.
*   **[[Dendritic Cells]]:** The most potent APCs. They capture antigens in epithelia and transport them to regional lymph nodes to present them to naive T cells, initiating the immune response.
*   **[[Macrophages]]:** Phagocytose microbes and present protein antigens to activated T cells during the effector phase of cell-mediated immunity.
*   **B Lymphocytes:** Can also act as APCs by presenting peptides to helper T cells to receive help for antibody production.

### The Major Histocompatibility Complex (MHC)
The Major Histocompatibility Complex (known as the Human Leukocyte Antigen or HLA system in humans) is a cluster of highly polymorphic genes on chromosome 6. It is the peptide display system of adaptive immunity.
*   **Class I MHC Molecules (HLA-A, HLA-B, HLA-C):** Expressed on almost all nucleated cells and platelets. They present peptides derived from *intracellular* proteins (e.g., viral or tumor antigens) to CD8+ Cytotoxic T Lymphocytes.
*   **Class II MHC Molecules (HLA-DP, HLA-DQ, HLA-DR):** Expressed exclusively on professional Antigen-Presenting Cells (dendritic cells, macrophages, B cells). They present peptides from *extracellular* microbes (internalized via endosomes) to CD4+ Helper T Lymphocytes.

### Lymphocyte Diversity and Activation
#### Generation of Diversity
The immense diversity of antigen receptors on T and B cells is generated during their maturation via *somatic recombination*. The RAG-1 and RAG-2 (recombination-activating genes) encode enzymes that shuffle gene segments, allowing the immune system to recognize millions of different environmental antigens.

#### Lymphocyte Activation (The "Two-Signal" Hypothesis)
To ensure that adaptive immunity is activated only by dangerous microbes and not harmless substances, lymphocytes require two signals:
1.  **Signal 1 (Antigen Recognition):** Binding of the specific antigen to the TCR or BCR.
2.  **Signal 2 (Costimulation):** Molecules expressed by APCs in response to innate immune triggers. For example, B7 proteins (CD80/CD86) on APCs must bind to the CD28 receptor on naive T cells for full activation.

#### Immunologic Memory
A hallmark of adaptive immunity is the generation of Memory cells. Following the clearance of an infection, most effector cells undergo apoptosis, but a small pool of antigen-specific memory T and B cells survives. These cells respond much faster and more robustly upon subsequent exposures to the same antigen, forming the biologic basis for vaccination.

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
