---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 382
---

# Helper T cells

### Helper T cells ($T_H$ cells)

Helper T cells are a highly specialized and central subset of [[T lymphocytes]] that function as the master regulators of the immune system. They do not kill infected cells or clear pathogens directly; instead, they dictate and orchestrate both the humoral immune response and the cell-mediated immune response by secreting highly specific [[Cytokines|cytokines]].

#### Key Surface Markers and Antigen Recognition
*   **Surface Receptors:** Mature $T_H$ cells express CD4 molecules as their primary defining surface receptors alongside the T cell receptors (TCR).
*   **Antigen Presentation:** Unlike [[B cells]], $T_H$ cells cannot recognize native or free antigens. They only recognize exogenous antigens that have been internalized, processed via the endocytic pathway, and presented on the surface of [[Antigen Presenting Cells|Antigen-presenting cells]] (APCs) such as [[macrophages]], [[dendritic cells]], and [[B lymphocytes]].
*   **MHC Restriction:** The TCR of a Helper T cell specifically interacts with the antigen peptide complexed with MHC class II molecules on the APC. 

> **Mnemonic:** 
> *The **Rule of 8**!* 
> *   CD4 molecules bind to MHC class II molecules (4 $\times$ 2 = 8).
> *   CD8 molecules bind to MHC class I molecules (8 $\times$ 1 = 8).

#### Activation of Helper T cells
The activation of naive Helper T cells is a highly coordinated process that requires three distinct and sequential signals between the $T_H$ cell and the Antigen-presenting cells. 

1.  **Signal 1 (Antigen-Specific Signal):** Initiated by the binding of the TCR-CD3 complex on the $T_H$ cell to the antigenic peptide bound to MHC class II molecules on the APC.
2.  **Signal 2 (Co-stimulatory Signal):** A secondary confirmation signal provided by the interaction of the CD28 molecule on the naive $T_H$ cell with B7 molecules on the APC. *Note: If Signal 1 occurs without Signal 2, the T cell enters a state of unresponsiveness known as anergy.*
3.  **Signal 3 (Cytokine Signal):** The APC secretes cytokines, such as Interleukin-1 ($IL-1$), which bind to specific receptors on the $T_H$ cell, driving its proliferation and differentiation.

> [!warning] Diagram Alert
> schematic representation of helper t cell activation showing the interaction between tcr and mhc class ii cd28 and b7 and cytokine release

#### Differentiation and Subsets of Helper T cells
Following activation and signal transduction, naive $T_H$ cells differentiate into specific functional effector subsets depending on the specific cytokine stimulus they receive. 

| **T Cell Subset** | **Primary Secreted Cytokines** | **Major Immunological Functions** |
| :--- | :--- | :--- |
| **$T_H1$ cells** | Interferon gamma ($IFN-\gamma$), Interleukin-2 ($IL-2$) | Promotes [[Cell Mediated Immunity]] (CMI) against intracellular pathogens. Activates resting macrophages into highly competent microbicidal cells and stimulates cytotoxic T cells. |
| **$T_H2$ cells** | [[Interleukins\|Interleukin-4]], Interleukin-5, Interleukin-6, Interleukin-10 | Promotes antibody-mediated immunity (AMI). Interacts with B cells to facilitate their maturation into plasma cells for antibody production. |
| **$T_H17$ cells** | Interleukin-17, Interleukin-22 | Primarily recruits [[Leukocyte Classification#Neutrophils\|neutrophils]] to destroy extracellular microbes and induces tissue inflammation. |
| **$T_{reg}$ cells** | Inhibitory cytokines | Regulatory cells expressing CD4 molecules, CD25 molecules, and Foxp3 receptors. They maintain [[Immunological tolerance#Peripheral Tolerance\|peripheral tolerance]] to self-antigens and prevent [[autoimmune diseases]]. |

#### Clinical Significance
*   **Target of HIV:** The [[Human immunodeficiency virus]] (HIV) exhibits a profound tropism for Helper T cells. The viral gp120 envelope glycoprotein specifically binds to the CD4 receptor and a chemokine co-receptor (like CCR5 or CXCR4) to gain entry into the cell. The continuous replication of HIV causes massive CD4 cell death, drastically lowering the CD4+ count and leading to [[Acquired Immunodeficiency Syndrome]] (AIDS) and severe [[AIDS#Opportunistic Infections|opportunistic infections]].
*   **Role in Autoimmunity:** 
    *   An overactive $T_H17$ response significantly contributes to the pathogenesis of severe autoimmune inflammatory diseases such as [[psoriasis]], [[inflammatory bowel disease]], and [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]].
    *   Deficiency or dysfunction of $T_{reg}$ cells (e.g., deficiency of Foxp3 receptors) leads to a breakdown of immune tolerance, causing severe conditions like IPEX syndrome (Immune dysregulation, Polyendocrinopathy, Enteropathy X-linked).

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
