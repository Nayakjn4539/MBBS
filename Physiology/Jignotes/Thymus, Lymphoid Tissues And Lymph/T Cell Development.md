---
status: pending
tags: []
subject: Physiology
topic: Thymus, Lymphoid Tissues And Lymph
up: 460
---

# T Cell Development

### Overview of T Cell Development
T cell development is a complex, multi-stage process that primarily takes place within the [[thymus]]. It involves the migration of progenitor cells from the bone marrow, followed by extensive proliferation, genetic rearrangement, and strict selection processes to produce mature, immunocompetent, and self-tolerant [[T lymphocytes]].

> [!warning] Diagram Alert
> Flowchart showing the migration of lymphoid progenitor cells from the bone marrow to the thymus, their maturation stages in the thymic cortex and medulla, and final exit as mature CD4+ and CD8+ T cells

### Stages of T Cell Development

#### 1. Origin and Migration
*   **Source:** Pluripotent hemopoietic stem cells in the bone marrow give rise to committed lymphoid stem cells.
*   **Migration:** These pre-thymic progenitor cells exit the bone marrow and migrate via the bloodstream to the thymus, which serves as the primary lymphoid organ for T cell maturation.

#### 2. Proliferation in the Thymus
*   **Cortical Entry:** Stem cells reach the superficial part of the thymic cortex and divide repeatedly to form smaller lymphocytes known as thymocytes.
*   **Hormonal Influence:** The development and maturation of these cells are highly dependent on [[thymosin]], a local hormone secreted by the reticular epithelial cells of the thymus. 

#### 3. Genetic Rearrangement and Receptor Formation
*   **Random Mutations:** During early mitotic divisions, the DNA of the [[lymphocytes]] undergoes numerous random mutations and rearrangements. 
*   **Antigen Recognition:** This genetic shuffling endows different [[T cells]] with unique T cell receptors (TCRs), giving them the ability to recognize a nearly infinite variety of foreign antigens.
*   **TCR Types:** 
    *   **$\alpha\beta$ T cells:** Make up about 90% of circulating T cells. They express a receptor formed by alpha and beta polypeptide chains.
    *   **$\gamma\delta$ T cells:** Make up about 10% of circulating T cells, prominently residing in the mucosa of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. They form a link between [[innate immunity]] and [[acquired immunity]].

#### 4. Selection and Immune Tolerance
To prevent [[autoimmunity]], the thymus acts as a strict quality-control center.
*   **Thymic Nurse Cells:** Cortical epitheliocytes (Type 4 and Type 5 cells) form a network that intimately interacts with developing thymocytes.
*   **Negative Selection:** The [[Simple diffusion|epithelial cells]] present self-antigens to the developing T cells. Lymphocytes that strongly react against these self-antigens are actively destroyed via [[apoptosis]]. This mechanism establishes immune tolerance (clonal deletion). 
*   **Hassall's Corpuscles:** Located in the thymic medulla, these structures consist of degenerating epithelial cells and [[macrophages]], participating in the final stages of cell maturation and debris clearance.

### Differentiation into T Cell Subsets
As thymocytes mature, they differentiate into specific functional subsets based on the expression of surface cluster of differentiation (CD) markers.

| T Cell Subset | Surface Marker | Target MHC Restriction | Primary Function |
| :--- | :--- | :--- | :--- |
| **[[Helper T cells]]** | CD4+ | MHC class II | Secrete [[Cytokines\|cytokines]] (e.g., IL-2, IL-4, IFN-$\gamma$) to stimulate [[B cells]], macrophages, and other T cells. Subtypes include Th1, Th2, Th17, and Treg cells. |
| **Cytotoxic T cells** | CD8+ | MHC class I | Directly destroy virally infected cells, tumor cells, and transplanted tissue by secreting perforins and cytotoxic enzymes. |

*Mnemonic to remember MHC Restriction:* **The Rule of 8**
*   CD**4** binds to MHC **II** (4 $\times$ 2 = 8)
*   CD**8** binds to MHC **I** (8 $\times$ 1 = 8)

### Post-Thymic Migration
Once maturation and selection are complete, the immunocompetent but naive T lymphocytes leave the thymic medulla and enter the systemic circulation. They eventually seed [[Primary and Secondary Lymphoid Organs#Secondary Lymphoid Organs|secondary lymphoid organs]], including:
1.  **[[Lymph nodes]]** (primarily in the paracortical T cell areas)
2.  **[[Spleen]]** (comprising about 45% of the lymphocytes here)
3.  **Mucosa-associated lymphoid tissue** (MALT)

### Clinical and Applied Physiology
*   **Thymectomy effects:** Removal of the thymus in young individuals leads to severe lymphocytopenia, increased susceptibility to infections, failure to reject transplanted organs, and severe [[Acquired Immunodeficiency Syndrome|immunodeficiency]] due to the depletion of mature T cells.
*   **[[Autoimmune Diseases]]:** Failure of the negative selection process in the thymus allows self-reactive T cells to escape into circulation, resulting in conditions such as [[type 1 diabetes mellitus]] or [[multiple sclerosis]].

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
