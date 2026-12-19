---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 373
---

# T cell development

### T Cell Development and Maturation

**Site of Maturation**
Unlike [[B cells]], which mature in the bone marrow, the major events of T cell maturation take place in the [[thymus]]. Precursor cells known as hematopoietic precursors or progenitor T cells migrate from the bone marrow via the bloodstream into the thymus. The thymus confers immunological competence on these cells during their stay.

> [!warning] Diagram Alert
> flowchart showing the stages of T cell development in the thymus from bone marrow precursor to double negative, double positive, positive/negative selection processes, and finally single positive CD4 and CD8 T cells

**Stages of T Cell Development in the Thymus**

**1. Double Negative (DN) Stage**
*   **Location:** This stage occurs in the thymus cortex.
*   **Characteristics:** The early thymocytes are called double negative T cells because they completely lack the expression of both CD4 and CD8 co-receptors (CD4- CD8-).
*   **Progression:** The cells progress sequentially through four sub-stages: **DN1, DN2, DN3, and DN4**.
*   **Receptor Expression:** During the **DN3** stage, there is an expression of the pre-TCR (T cell receptor). Subsequently, rearrangement of the genes for the TCR alpha chain and TCR beta chain occurs to form the functional T cell receptor.

**2. Double Positive (DP) Stage**
*   Following the DN stage, the cells progress to express *both* CD4 and CD8 surface markers simultaneously, becoming double positive T cells (CD4+ CD8+).
*   These cells possess mature $\alpha$/$\beta$ type T cell receptors and must now undergo a rigorous two-step selection process to survive.

**The Selection Process of [[T Cells]]**
The thymus acts as a strict filtering system. The vast majority of proliferative lymphocytes die in the thymus, and only about 1% to 5% survive to migrate to the [[Primary and Secondary Lymphoid Organs#Secondary Lymphoid Organs|secondary lymphoid organs]].

*   **Positive Selection (Ensuring MHC Restriction):**
    *   Only about 5% of double positive T cells whose T cell receptors are capable of recognizing and binding to the host's MHC molecules are positively selected.
    *   This critical step ensures **[[Antigen Presentation#MHC Restriction|MHC restriction]]**, meaning the T cells will only recognize antigenic peptides when presented on self-MHC.
*   **Death by Neglect:**
    *   The overwhelming majority (approx. 95%) of double positive T cells fail to specifically recognize their host's MHC molecules and are eliminated through death by neglect.
*   **Negative Selection (Ensuring Self-Tolerance):**
    *   The surviving 5% of cells are then tested for their affinity to host self-antigens in the thymus medulla.
    *   A portion of these cells (2-5%) react strongly to self-antigens and are selected to be killed via [[apoptosis]] (programmed cell death).
    *   This step is crucial for establishing central tolerance and preventing [[autoimmune diseases]].

> **Mnemonic for Thymic Selection:**
> *   **P**ositive Selection = **P**icks cells that recognize **P**ersonal MHC.
> *   **N**egative Selection = **N**ixes (destroys) cells that are **N**aughty (attack self-antigens).

**Final Maturation to Single Positive Stage**
*   The surviving double positive T cells that successfully pass both selection hurdles selectively shut off the expression of either CD4 or CD8 molecules.
*   They differentiate into mature **single positive T cells**:
    *   **[[Cell Mediated Immunity|CD4 T cells]]** (Helper T cells)
    *   **CD8 T cells** (Cytotoxic T cells)
*   These mature, naive T cells then exit the thymus and enter the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]] and tissue to populate [[peripheral lymphoid organs]].

### Summary of Thymic Selection

| Selection Type | Target Characteristic | Result | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **Positive Selection** | Recognizes host MHC molecules | Survival | Ensures **MHC restriction** |
| **Death by Neglect** | Cannot recognize MHC molecules | Death | Eliminates useless T cells |
| **Negative Selection** | High affinity for self-antigens | Apoptosis | Prevents **[[autoimmunity]]** |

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
