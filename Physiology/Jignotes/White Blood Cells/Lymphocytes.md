---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 485
---

# Lymphocytes

### Structure and Characteristics of Lymphocytes
Lymphocytes are small, mononuclear, and typically agranular white blood cells that are central to the body's immune system.

*   **Size**: Normally 10–15 μm in diameter.
*   **Nucleus**: Homogenous and compact with dense nuclear chromatins. The nucleus is usually oval or kidney-shaped and eccentrically placed.
*   **Cytoplasm**: Abundant and navy blue in color. While mostly agranular, about 3% of large lymphocytes contain coarse pink granules (5 to 15 granules per cell), which are typically [[Natural Killer cells]] (NK cells) or specific [[T cells]].

**Normal Count:**
*   **Percentage:** 20–40% of total leucocytes.
*   **Absolute count:** 500–8000 per cubic millimeter (cu mm) of blood.

> [!warning] Diagram Alert
> Schematic drawing showing the morphology of a mature lymphocyte, indicating its large oval nucleus and scant navy blue cytoplasm

### Development (Lymphopoiesis)
Lymphocytes originate from pluripotent stem cells in the bone marrow. These stem cells give rise to lymphoid stem cells, which completely diverge from the myeloid stem cells that form other leucocytes. 

### Functional Classification of Lymphocytes
Functionally, lymphocytes are divided into three major categories: [[B cells]], T cells, and NK cells. 

**Mnemonic:** To remember the three main lymphocyte types, think of **"B**ody's **T**iny **N**injas**"** (**B** cells, **T** cells, **N**K cells).

#### 1. B Cells (B Lymphocytes)
*   **Role**: Mediate [[humoral immunity]] (also known as antibody-mediated immunity).
*   **Mechanism**: Upon immunologic stimulation, B cells convert into immunoblasts and then transform into plasma cells. 
*   **Action**: Plasma cells secrete large quantities of [[antibodies]] that neutralize or kill specific antigens. A small subset of B cells converts into memory B cells, which provide a rapid response upon subsequent exposure to the same antigen.

#### 2. T Cells (T Lymphocytes)
*   **Role**: Mediate [[cellular immunity]] (also known as [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]]).
*   **Types**: Include [[Helper T cells]] (CD4+), Cytotoxic T cells (CD8+), and Suppressor T cells.
*   **Mechanism**: Highly effective against intracellular organisms (like viruses), [[Molecualr Basis of Cancer|cancer cells]], and transplanted tissues. They require [[Antigen Presenting Cells|antigen-presenting cells]] (APCs) to recognize the antigen before they can proliferate and destroy the invading pathogen.

#### 3. NK Cells (Natural Killer Cells)
*   **Role**: Mediate natural immunity and nonspecific immunity.
*   **Characteristics**: Often manifest as the large lymphocytes containing coarse pink granules.

### Distribution of T and B Cells
The distribution of T cells and B cells varies significantly across different lymphoid tissues. 

| Tissue Location | T cell (%) | [[B Lymphocytes\|B cell]] (%) |
| :--- | :--- | :--- |
| [[Thymus]] | 100 | 0 |
| [[Blood]] | 80 | 20 |
| [[Lymph node]] | 60 | 40 |
| [[Spleen]] | 45 | 55 |
| Bone marrow | 10 | 90 |

### Clinical and Applied Physiology

#### Alterations in Count
*   **Lymphocytosis**: An abnormal increase in the lymphocyte count.
    *   *Primary Lymphocytosis* is typically neoplastic and includes conditions such as acute lymphocytic leukemia, [[chronic lymphocytic leukemia]], adult T-cell leukemia, NK-cell leukemia, and monoclonal B-cell lymphocytosis.
*   **Lymphocytopenia**: An abnormal decrease in the lymphocyte count.

#### Lymphoid Malignancies (Leukemias)
[[Leukemia]] is a malignancy of the leucocyte precursor cells. Lymphocytic leukemias are categorized by their progression and target age group:
*   **[[Acute lymphoblastic leukemia]] (ALL)**: Primarily a disease of children and young adults, accounting for 80% of childhood acute leukemias. Peripheral blood smears demonstrate a massive presence of lymphoblasts.
*   **Chronic lymphocytic leukemia (CLL)**: Typically affects the elderly. Characterized by an overwhelming presence of small, mature-looking lymphocytes in the blood film.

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
