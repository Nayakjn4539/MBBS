---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 371
---

# Lymphoid cells

### Lymphocytes

Lymphocytes are the major components of the immune system, constituting 20-40% of the total [[Functions of Blood|white blood cells]] in the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]] and 99% of the cells in the [[lymph]]. They originate from pluripotent hematopoietic stem cells in the bone marrow and mediate specific immune responses.

Based on function and cell membrane structure, lymphocytes are classified into three major types:
1. **[[T-lymphocytes]] (T cells)**
2. **[[B-lymphocytes]] (B cells)**
3. **[[Natural Killer cells]] (NK cells)**

---

### Classification Based on Antigenic Exposure

Before detailing the main cell types, lymphocytes can also be categorized by their activation status:

*   **Naive Lymphocytes**: Resting cells that have not yet interacted with any [[antigen]]. They are small (6 µm), possess a large nucleus with dense chromatin, and are short-lived.
*   **Effector Lymphocytes**: Activated cells that mount an active immune response after [[antigen presentation]]. Examples include plasma cells (from B cells) and cytotoxic T cells.
*   **Memory Lymphocytes**: Long-lived cells that survive for years. They respond rapidly and vigorously to subsequent exposures to the same antigen (secondary immune response). 

---

### T-lymphocytes (T cells)

T-lymphocytes are the chief mediators of **[[Cell Mediated Immunity]] (CMI)**. 

#### Development and Maturation
*   They originate in the bone marrow but migrate to the [[Thymus]] to undergo maturation and "education".
*   During maturation, they acquire specific surface markers (e.g., CD2, CD3, CD4, or CD8) and T cell receptors (TCRs).
*   **Positive selection** and **Negative selection** in the Thymus eliminate self-reactive T cells, inducing [[immunological tolerance]].

#### Subsets of T-lymphocytes
T cells are divided based on their functions and surface Cluster of differentiation (CD) markers:

1. **T helper cells (Th cells / CD4+ T cells)**
   *   Recognize antigens presented by **MHC Class II molecules** on [[Antigen Presenting Cells|antigen-presenting cells]] (APCs).
   *   **Th1 cells**: Secrete Interferon-gamma (IFN-γ) and Interleukin-2 (IL-2). They activate [[macrophages]] and cytotoxic T cells to promote Cell Mediated Immunity.
   *   **Th2 cells**: Secrete [[Interleukins|Interleukin-4]] (IL-4), IL-5, and IL-6. They stimulate B-lymphocytes to differentiate into plasma cells for [[Antibody]] production (promoting [[Humoral immunity]]).
   *   **Th17 cells**: Secrete IL-17; recruit [[Leukocyte Classification#Neutrophils|neutrophils]] and mediate tissue inflammation (often implicated in [[autoimmune diseases]]).

2. **Cytotoxic T cells (Tc cells / CD8+ T cells)**
   *   Recognize antigens presented by **MHC Class I molecules** (found on all nucleated cells).
   *   Function to destroy virus-infected cells and tumor cells.
   *   They release perforins (create pores in target cells) and granzymes (induce apoptosis).

3. **Regulatory T cells / Suppressor T cells (Treg cells)**
   *   Possess CD4, CD25, and Foxp3 markers.
   *   Suppress excessive immune responses and maintain [[Immunological tolerance#Peripheral Tolerance|peripheral tolerance]] to self-antigens, preventing [[autoimmunity]].

4. **Delayed-type hypersensitivity T cells (Td cells)**
   *   Mediate [[Type IV hypersensitivity]] reactions.

> **Mnemonic:** **"The Rule of 8"** for MHC restriction:
> *   **CD4** cells bind **MHC II** (4 × 2 = 8)
> *   **CD8** cells bind **MHC I** (8 × 1 = 8)

> [!warning] Diagram Alert
> Schematic showing T-cell differentiation in the thymus into CD4+ helper cells and CD8+ cytotoxic cells, and their respective interactions with MHC II and MHC I molecules

---

### B-lymphocytes (B cells)

B-lymphocytes are the principal mediators of **Humoral immunity** (Antibody-Mediated Immunity).

#### Development and Maturation
*   They originate and mature entirely within the bone marrow in mammals (named after the Bursa of Fabricius in birds).
*   Mature B cells migrate to [[peripheral lymphoid organs]] (e.g., [[lymph nodes]], [[spleen]]).

#### Function and Differentiation
*   They carry **surface immunoglobulins** (primarily [[IgM]] and [[IgD]]) that act as B cell receptors (BCRs) for antigen recognition.
*   Surface markers include CD19, CD20, and CD21 (the receptor for [[Epstein-Barr virus]]).
*   Upon antigenic stimulation (usually with help from Th2 cells), B cells differentiate into:
    1.  **Plasma cells**: Large, short-lived cells that secrete vast amounts of specific Antibody (e.g., [[IgG]], [[IgA]], [[IgE]]). They do not have surface immunoglobulins.
    2.  **Memory B cells**: Long-lived cells that retain BCRs and provide rapid Antibody surges upon re-infection.

---

### Natural Killer cells (NK Cells) / Null Cells

*   Represent 10-15% of peripheral blood lymphocytes.
*   Also known as **Large granular lymphocytes** (LGLs).
*   They lack the characteristic surface markers of T cells (TCR/CD3) and B cells (surface Ig).
*   **Role**: Key players in **[[Innate immunity]]**. They provide the first line of defense against tumor cells and viral infections without requiring prior sensitization or [[Antigen Presentation#MHC Restriction|MHC restriction]].
*   **Mechanism**: 
    *   They destroy target cells by releasing cytotoxic granules (perforins and granzymes).
    *   They participate in **Antibody-dependent cell-mediated cytotoxicity (ADCC)** by binding to the Fc region of IgG antibodies coated on target cells.

---

### Table: Differences between T cells and B cells

| Feature | T-lymphocytes | B-lymphocytes |
| :--- | :--- | :--- |
| **Site of Maturation** | Thymus | Bone marrow |
| **Type of Immunity** | Cell Mediated Immunity (CMI) | Humoral immunity (AMI) |
| **Distribution in Blood** | 70-80% | 10-15% |
| **Location in [[Lymph node]]** | Paracortical area | Cortex (Germinal centers) and Medullary cords |
| **Antigen Receptor** | T cell receptor (TCR) | Surface [[Immunoglobulins]] (IgM, IgD) |
| **Surface Markers** | CD2, CD3, CD4, CD8 | CD19, CD20, CD21 |
| **Secretory Products** | [[Cytokines]] / Lymphokines | Antibody (via Plasma cells) |
| **Rosette Formation** | Form **E-rosettes** with sheep erythrocytes | Form **EAC-rosettes** (Erythrocyte-Antibody-Complement) |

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
