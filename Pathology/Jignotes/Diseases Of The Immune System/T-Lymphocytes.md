---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 142
---

# T-Lymphocytes 

### Origin, Maturation, and Lifespan
[[T lymphocytes]] (or T cells) originate from bone marrow stem cells and migrate to the [[thymus]] for maturation. They are the master regulators of the immune system and constitute 60-70% of circulating peripheral blood [[lymphocytes]]. Unlike small [[B cells]], the lifespan of small [[T cells]] ranges from several months to years. 

### Anatomical Location
Within the secondary lymphoid organs, T lymphocytes occupy specific topographic zones:
*   **Lymph nodes:** Concentrated in the paracortical region (deep cortex).
*   **Spleen:** Located in the periarteriolar lymphoid sheaths.
*   **Peyer's patches:** Concentrated in the perifollicular zones.

### The T-Cell Receptor (TCR) Complex
Each T cell is genetically programmed to recognize a specific cell-bound [[antigen]] by means of an antigen-specific T cell receptor (TCR). 
*   **$\alpha\beta$ TCRs:** In approximately 95% of T cells, the TCR consists of a disulfide linkage made up of $\alpha$ and $\beta$ polypeptide chains. These receptors specifically recognize peptide antigens presented by [[major histocompatibility complex]] (MHC) molecules.
*   **$\gamma\delta$ TCRs:** The remaining 5% of T cells possess $\gamma$ and $\delta$ polypeptide chains. These cells reside primarily on epithelial surfaces (such as the skin, mucosa, and gastrointestinal tract) and recognize peptides, lipids, and small molecules without the need for [[antigen presentation]] by MHC.

### Subpopulations of T-Lymphocytes

#### 1. Helper T Lymphocytes (CD4+)
These cells constitute about 60% of mature T cells. They function as cytokine-secreting helper cells that assist [[macrophages]] and [[B lymphocytes]] in combating infections. They recognize antigens bound to MHC class II molecules. Based on the cytokines they produce, CD4+ T cells are further subcategorized into:
*   **TH1 cells:** Induced by Interferon-gamma (IFN-$\gamma$) and [[Interleukins|IL-12]]. They produce IFN-$\gamma$, which is responsible for delayed hypersensitivity, classical macrophage activation, and defense against intracellular microbes.
*   **TH2 cells:** Produce IL-4, IL-5, and IL-13. They recruit and activate [[Neutrophil Structure and Function|eosinophils]], activate macrophages through the alternate pathway, and are primarily involved in defense against helminthic infestations and allergic reactions.
*   **TH17 cells:** Produce [[Psoriasis|IL-17]]. They recruit [[Leukocyte Classification#Neutrophils|neutrophils]] and [[monocytes]], destroying extracellular bacteria and fungi.

#### 2. Cytotoxic/Suppressor T Lymphocytes (CD8+)
These cells constitute about 30% of mature T cells. They recognize antigens presented by MHC class I molecules. 
*   **Function:** Act as cytotoxic T lymphocytes (CTLs) to directly destroy host cells harboring intracellular microbes, virus-infected cells, and tumour cells.
*   **Mechanism:** Cytotoxicity is mediated by pore formation (using perforins), release of granzymes, and Fas/FasL-dependent killing.

### Immunological Markers
Cell surface markers or clusters of differentiation (CD markers) help in identifying T cells and their maturation stages:
*   **Pan-T cell markers:** CD2, CD3, CD5, and CD7.
*   **Subset markers:** CD4 is expressed by Helper T cells, whereas CD8 is expressed by Cytotoxic/Suppressor T cells.
*   **Immature markers:** Precursor T cells or lymphoblasts uniquely express terminal deoxynucleotidyl transferase (TdT) and CD1a.

> **Mnemonic: The "Rule of 8" for MHC Binding**
> To remember which T-cell binds to which MHC class, multiply the CD number by the MHC class number. The product is always **8**!
> *   **CD4** $\times$ **MHC II** = 8
> *   **CD8** $\times$ **MHC I** = 8

### Comparison Between T and B Lymphocytes

| Feature | T Lymphocytes | B Lymphocytes |
| :--- | :--- | :--- |
| **Origin & Maturation** | Bone marrow $\rightarrow$ Thymus | Bone marrow $\rightarrow$ Mucosa-associated lymphoid tissue (MALT)/Bursa equivalent |
| **Lifespan** | Months to years | Less than 1 month |
| **Blood Circulation** | 75-80% | 10-15% |
| **Lymph Node Location** | Paracortical region | Germinal centres, medullary cords |
| **Spleen Location** | Periarteriolar lymphoid sheaths | Germinal centres, red pulp |
| **Antigen Receptors** | Present (T cell receptor) | Present (Surface Immunoglobulins) |
| **CD Markers** | CD2, CD3, CD4, CD5, CD7, CD8 | CD19, CD20, CD21, CD23 |
| **Primary Immunity Role** | Cell-mediated immunity, Delayed hypersensitivity | [[Humoral immunity]] (Antibody synthesis) |

> [!warning] Diagram Alert
> Flowchart demonstrating the maturation pathways of T-lymphocytes from pluripotent stem cells in the bone marrow, their migration to the thymus, and final differentiation into mature CD4+ and CD8+ subpopulations.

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
