---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 148
---


# Major Histocompatibility Complex (MHC)

The Major Histocompatibility Complex (MHC) in humans is commonly referred to as the Human Leukocyte Antigen (HLA) system because these antigens were initially detected on leukocytes. It represents a highly polymorphic peptide display system that plays a fundamental role in antigen recognition by T cells, determining tissue compatibility in organ transplantation, and regulating immune responses. 

The genes encoding the HLA molecules are clustered on a small segment of the short arm of chromosome 6 (6p21). The HLA system is extremely polymorphic, meaning it contains thousands of distinct alleles across the human population. 

### Classification of MHC Molecules

The MHC is divided into three major classes based on structural and functional characteristics:

#### 1. Class I MHC Molecules
*   **Genetic Loci:** Encoded by three closely linked loci designated **HLA-A**, **HLA-B**, and **HLA-C**.
*   **Cellular Distribution:** Expressed on the surface of almost all nucleated cells and [[platelets]]. They are notably absent on erythrocytes and trophoblasts.
*   **Target Interaction:** They present peptide antigens to **CD8+ T lymphocytes** (cytotoxic T cells).
*   **Antigen Source:** Display peptide fragments derived from endogenous/intracellular proteins (such as viral antigens or tumor-specific antigens synthesized within the cytoplasm) that have been degraded in [[Waste Disposal)#Proteasomes|proteasomes]].
*   **Structure:** Composed of a heavy alpha chain (with α1, α2, and α3 domains) non-covalently linked to a smaller protein called **β2-microglobulin**. The peptide-binding cleft is formed between the α1 and α2 domains.

#### 2. Class II MHC Molecules
*   **Genetic Loci:** Encoded by the **HLA-DP**, **HLA-DQ**, and **HLA-DR** loci.
*   **Cellular Distribution:** Expression is restricted primarily to specialized **[[Antigen Presenting Cells|antigen-presenting cells]]** (APCs), which include [[macrophages]], [[dendritic cells]], and [[B lymphocytes]].
*   **Target Interaction:** They present antigenic peptides to **CD4+ T lymphocytes** (helper T cells).
*   **Antigen Source:** Present peptides derived from exogenous/extracellular proteins that have been internalized into endosomes/vesicles and degraded.
*   **Structure:** Consist of two distinct chains, an alpha chain (α1, α2 domains) and a beta chain (β1, β2 domains). The peptide-binding cleft is formed between the α1 and β1 domains.

#### 3. Class III MHC Molecules
*   **Function:** Unlike Class I and II, Class III molecules do not act as peptide display molecules. Instead, they encode several other important immune and inflammatory components.
*   **Encoded Products:** Include components of the [[complement system]] (such as C2, C4, and properdin), tumor necrosis factor (TNF), lymphotoxin, and heat shock proteins.

> [!warning] Diagram Alert
> Diagram illustrating the structures of Class I and Class II MHC molecules, highlighting the distinct domains, the peptide-binding clefts, and the location of β2-microglobulin in Class I.

### Comparison of Class I and Class II MHC

| Features | MHC Class I | MHC Class II |
| :--- | :--- | :--- |
| **Loci (Encoded by)** | HLA-A, HLA-B, HLA-C | HLA-DP, HLA-DQ, HLA-DR |
| **Location** | Present on all nucleated cells and platelets | Found selectively on antigen-presenting cells (APCs) |
| **Structure Components** | Alpha chain (α1, α2, α3) and β2-microglobulin | Alpha chains (α1, α2) and Beta chains (β1, β2) |
| **Antigen Binding Cleft** | Formed between α1 and α2 domains | Formed between α1 and β1 domains |
| **Recognized By** | CD8+ T lymphocytes | CD4+ T lymphocytes |
| **Antigen Source** | Intracellular/endogenous proteins | Extracellular/exogenous proteins |
| **Main Functions** | Lysis of virus-infected cells and tumor cells; graft rejection | Initiation of the immune response, helper T cell activation |

> **💡 Mnemonic to remember MHC-T cell pairings:**
> **The Rule of 8!**
> *   MHC Class **I** × **CD8** = 8
> *   MHC Class **II** × **CD4** = 8

### Role in Transplantation
The HLA system constitutes a formidable barrier in organ transplantation. An individual's MHC haplotype is inherited as a block in a codominant Mendelian manner, meaning each person expresses both maternal and paternal alleles. 
*   **Sibling matching:** Because there are two sets of genes from each parent, siblings have a 1 in 4 (25%) chance of inheriting identical HLA haplotypes.
*   **Rejection:** If donor and recipient have mismatched HLA alleles, the recipient's T cells will recognize the donor's MHC molecules as foreign, mounting a strong immune response resulting in [[Keratoplasty#Graft Rejection|graft rejection]]. 
*   Matching of HLA loci (A, B, C, DP, DQ, DR) is crucial prior to transplantation to prevent hyperacute and acute rejections or [[Hematopoetic Stem cell Transplantation|Graft-versus-host disease]] (GVHD).

### HLA and Disease Associations
Certain HLA alleles are strongly linked to an increased risk of developing specific [[autoimmune diseases]] and inflammatory disorders. 

#### Significant HLA-Disease Associations
| HLA Allele | Associated Disease |
| :--- | :--- |
| **HLA-B27** (Class I) | [[Ankylosing spondylitis]] |
| **HLA-B51** (Class I) | Behcet's syndrome |
| **HLA-DR3, DR4, DQB1** (Class II) | [[Type 1 Diabetes Mellitus]] |
| **HLA-DR15** (Class II) | [[Multiple sclerosis]] |
| **HLA-DR3, DR8** (Class II) | [[Systemic lupus erythematosus]] (SLE) |
| **HLA-DQ2, DQ8** (Class II) | [[Celiac disease]] |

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
