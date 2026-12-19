---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 498
---

# T Lymphocytes

### Overview of T Lymphocytes

T Lymphocytes (or **T cells**) are a primary type of agranular leukocyte essential for [[cellular immunity]] (cell-mediated immunity). They are responsible for defending the body against intracellular organisms like viruses, fungi, and some bacteria (e.g., tubercle bacillus), as well as playing a major role in the destruction of cancer cells, tumor cells, and transplanted foreign tissues. They also mediate delayed allergic reactions.

**Distribution of T cells in Lymphatic Tissues:**
*   **Thymus:** 100%
*   **Peripheral Blood:** 80%
*   **Lymph Nodes:** 60%
*   **Spleen:** 45%
*   **Bone Marrow:** 10%

---

### Development and Maturation

The life history of T Lymphocytes involves sequential stages of development, migration, and maturation:
1.  **Origin:** Like all blood cells, they originate from pluripotent hematopoietic stem cells in the bone marrow, which differentiate into lymphoid stem cells.
2.  **Migration and Processing:** Precursor cells migrate via the bloodstream to the thymus gland.
3.  **Maturation in Thymus:** Within the thymus, these cells divide rapidly and acquire specific surface receptors (T-cell receptors or TCRs). Here, they are exposed to self-antigens. Lymphocytes that react against the body's own normal tissues are destroyed (negative selection/clonal deletion) to ensure [[Autoimmune Diseases#Immunologic Tolerance|immunologic tolerance]]. 
4.  **Peripheral Distribution:** Processed and mature (immunocompetent) T Lymphocytes exit the thymus and populate secondary lymphoid organs such as the [[spleen]], [[lymph nodes]], and mucosa-associated lymphoid tissue (MALT).

> [!warning] Diagram Alert
> flowchart showing the development and migration of t lymphocytes from bone marrow to the thymus and then to peripheral lymphoid organs

---

### T Cell Receptors (TCRs)

For an immune response to occur, antigens must be recognized by the T cell receptor (TCR).
*   **Structure:** Most TCRs are heterodimers made of two polypeptide units (α and β chains).
*   **αβ T cells:** Comprise 95% of circulating T cells.
*   **γδ T cells:** Comprise 5% of circulating T cells. They possess γ and δ chains instead of α and β. They are prominent in the gastrointestinal mucosa and form a crucial link between innate and acquired immune systems.

---

### Types of T Lymphocytes

Based on surface markers and functional roles, T cells are classified into major subsets:

#### 1. Helper T Cells (CD4+ T Cells)
Also known as **T4 cells**, they express the CD4 protein on their surface and recognize antigens presented by MHC class II molecules. They form the majority of T cells and act as the master regulators of the immune system by secreting [[Cytokines|cytokines]] (lymphokines) that direct other immune cells. 

**Subtypes of Helper T Cells:**
| Subtype | Induced By | Key Cytokines Secreted | Primary Immune Function, |
| :--- | :--- | :--- | :--- |
| **TH1 cells** | IL-12, IFN-γ | IL-2, IFN-γ, TNF-α | Stimulate cellular immunity, activate [[macrophages]], promote IgG production. |
| **TH2 cells** | IL-4 | IL-4, IL-5, IL-6, IL-10, IL-13 | Stimulate [[humoral immunity]] (B cells), IgE production, activate mast cells and [[Neutrophil Structure and Function\|eosinophils]]. |
| **TH17 cells** | TGF-β, IL-6, IL-23 | IL-17, IL-22 | Recruit [[Leukocyte Classification#Neutrophils\|neutrophils]] and [[monocytes]] against bacterial infections; implicated in [[autoimmune diseases]]. |
| **Treg cells** | Various | IL-10 | Dampen T cell-driven responses (immunosuppression) and maintain immune tolerance. |

#### 2. Cytotoxic T Cells (CD8+ T Cells)
Also known as **T8 cells** or **killer T cells**, they express the CD8 protein and recognize antigens presented by MHC class I molecules. 
*   **Mechanism of Action:** They directly attack and destroy virally infected cells or tumor cells. They secrete hole-forming proteins called perforins that punch round holes in the target [[cell membrane]], allowing fluid to rapidly enter the cell, causing it to swell and dissolve (initiation of [[apoptosis]]).

#### 3. Memory T Cells
A small subset of activated T cells remains in the tissue and circulation as memory T cells. They possess a very long lifespan (months to years). Upon subsequent exposure to the same antigen, they bypass the need for traditional antigen presentation and instantly proliferate to mount a rapid and powerful immune response.

> **Mnemonic for CD4/CD8 and MHC Recognition:**
> *The Rule of 8*
> *   **CD4** binds **MHC II** -> 4 x 2 = **8**
> *   **CD8** binds **MHC I** -> 8 x 1 = **8**

---

### Mechanism of T Cell Activation

Unlike B cells, which can bind free antigens, T cells require antigens to be processed and presented to them.

1.  **Antigen Presentation:** An [[Antigen Presenting Cells|antigen-presenting cell]] (APC), such as a macrophage or dendritic cell, ingests the foreign pathogen, partially digests it, and displays the peptide fragments on its surface bound to an MHC molecule. 
2.  **Formation of the Immunologic Synapse:** The T cell approaches the APC. The junction formed between the T cell and the APC is known as the immunologic synapse.
3.  **The Two-Signal Hypothesis:** Complete activation requires two signals:
    *   *Signal 1:* Binding of the digested antigen-MHC complex to the T cell receptor (TCR).
    *   *Signal 2 (Costimulation):* The joining of surrounding complementary adhesion proteins at the synapse. If Signal 1 occurs without Signal 2, the T cell becomes unresponsive (anergic).
4.  **Clonal Expansion:** Upon successful activation, the T cell secretes interleukin-2 (IL-2), which acts in an autocrine fashion to stimulate the T cell to multiply, forming a massive clone of antigen-specific effector cells.

> [!warning] Diagram Alert
> mechanism of t cell activation detailing antigen presentation, the two-signal hypothesis, and clonal expansion

---

### Applied Physiology

*   **HIV/AIDS:** The [[Human Immunodeficiency Virus]] (HIV) specifically targets, infects, and destroys [[helper T cells]] (CD4+ cells). Because helper T cells are the primary directors of the immune response, their severe depletion paralyzes the entire immune system, leading to [[Acquired Immunodeficiency Syndrome]] (AIDS) and rendering the patient highly susceptible to opportunistic infections.
*   **Autoimmune Diseases:** Failure of the thymus gland to properly delete self-reactive T lymphocytes (failure of negative selection) can lead to T cell-mediated autoimmune conditions, such as [[Type 1 Diabetes Mellitus]] and [[Multiple Sclerosis]] (where T cells attack myelin basic protein). 
*   **Transplant Rejection:** Cytotoxic T cells are the primary agents responsible for the rejection of transplanted foreign tissues, recognizing the foreign MHC antigens on the graft as non-self.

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
