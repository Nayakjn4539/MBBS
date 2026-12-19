---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 167
---

# Association of HLA with alleles with diseases

### Association of HLA Alleles with Diseases

The Human Leukocyte Antigen (HLA) complex, which represents the [[Major Histocompatibility Complex]] (MHC) in humans, exhibits extensive genetic polymorphism. While its primary physiological function is the presentation of peptide antigens to [[T lymphocytes]], the inheritance of specific HLA alleles is strongly associated with an increased susceptibility to various [[autoimmune diseases]], inflammatory disorders, and inherited errors of metabolism. 

#### Pathogenesis of HLA-Disease Associations
The exact mechanism explaining why specific HLA alleles predispose individuals to certain diseases is not fully understood, but it is largely attributed to the structural features of the peptide-binding cleft. 
*   **Autoantigen Presentation:** Specific MHC molecules may be exceptionally efficient at binding and presenting self-antigens to [[T cells]], thereby breaking [[Autoimmune Diseases#Immunologic Tolerance|immunologic tolerance]].
*   **Molecular Mimicry:** A foreign microbial peptide may structurally resemble a self-peptide. The specific HLA allele presents this foreign antigen, triggering an immune response that cross-reacts with host tissues.
*   **Faulty T-cell Selection:** Certain HLA molecules may be ineffective at promoting the deletion of self-reactive T lymphocytes during central tolerance maturation in the [[thymus]].

> [!warning] Diagram Alert
> Flowchart showing how specific HLA alleles present self-antigens or molecular mimics to CD4+ and CD8+ T-cells leading to loss of tolerance and subsequent autoimmune disease

#### Class I MHC Associations

Class I MHC molecules (encoded by HLA-A, HLA-B, and HLA-C loci) are expressed on all nucleated cells and present antigens to CD8+ T lymphocytes. 

| Disease | HLA Allele | Clinical/Pathological Notes & Odds Ratio (OR) |
| :--- | :--- | :--- |
| **[[Ankylosing Spondylitis]]** | **HLA-B27** (B*2705, B*2702) | Extremely high relative risk; OR is **100–200**. |
| **Postgonococcal Arthritis / [[Reactive Arthritis]]** | **HLA-B27** | Inflammatory arthropathy following infections. |
| **Acute Anterior Uveitis** | **HLA-B27** | Often presents alongside seronegative spondyloarthropathies. |
| **[[Behçet's Disease\|Behçet's Syndrome]]** | **HLA-B51** (or HLA-B5) | Characterized by oral/genital ulcers and uveitis. |
| **[[Congenital Adrenal Hyperplasia#21-Hydroxylase Deficiency\|21-hydroxylase deficiency]]** | **HLA-BW47** | An inherited error of metabolism causing [[congenital adrenal hyperplasia]]. |
| **Hereditary Hemochromatosis** | **HLA-A** | An inherited disorder of iron metabolism. |

> **Mnemonic for HLA-B27 Associations:**
> **"PAIR"** of B27s:
> **P**soriatic arthritis
> **A**nkylosing spondylitis
> **I**nflammatory bowel disease-associated arthritis
> **R**eactive arthritis

#### Class II MHC Associations

Class II MHC molecules (encoded by HLA-DP, HLA-DQ, and HLA-DR loci) are expressed exclusively on professional [[Antigen Presenting Cells|antigen-presenting cells]] (e.g., [[macrophages]], [[dendritic cells]], and [[B cells]]) and present antigens to CD4+ T lymphocytes. Most autoimmune diseases show a strong association with Class II alleles.

| Disease | HLA Allele | Clinical/Pathological Notes & Odds Ratio (OR) |
| :--- | :--- | :--- |
| **[[Type 1 Diabetes Mellitus]]** | **HLA-DR3**, **HLA-DR4**, **HLA-DQB1** | DRB1\*0301 haplotype (OR 4); DRB1\*0401 haplotype (OR 8). Heterozygotes with both have the highest risk (**OR 35**). |
| **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]** | **HLA-DR4** (DRB1 Shared Epitope) | Associated with anti-CCP antibody positive RA. 1 SE allele (OR 4); 2 SE alleles (OR 12). |
| **[[Celiac Disease]]** | **HLA-DQ2**, **HLA-DQ8** | DQA1\*0501-DQB1\*0201 haplotype (OR 7). Almost all patients have DQ2 or DQ8. |
| **[[Multiple Sclerosis]]** | **HLA-DR15** (DRB1*1501) | Autoimmune demyelination of the CNS (OR 3). |
| **[[Systemic Lupus Erythematosus]]** | **HLA-DR3**, **HLA-DR8**, **HLA-DR15** | DRB1\*0301 (OR 2); DRB1\*1501 (OR 1.3). |

> **Mnemonics for Class II Associations:**
> *   **Celiac Disease**: "I ate (**8**) too (**2**) much Dairy Queen (**DQ**)" $\rightarrow$ **DQ2, DQ8**
> *   **Type 1 Diabetes Mellitus**: "Type 1 DM has 4 minus 3" $\rightarrow$ **DR4, DR3** 
> *   **Rheumatoid Arthritis**: "There are 4 walls in a room (rheum)" $\rightarrow$ **DR4**
> *   **Multiple Sclerosis / Systemic Lupus Erythematosus**: "15 multiple lupus" $\rightarrow$ **DR15**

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
