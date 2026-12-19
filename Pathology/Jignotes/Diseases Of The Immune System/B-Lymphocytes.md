---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 143
---

# B-Lymphocytes

### B-Lymphocytes in the Immune System

#### 1. Overview and Origin
B-Lymphocytes (or [[B cells]]) are a fundamental component of the adaptive immune system and the primary effector cells of [[humoral immunity]]. 
*   **Origin:** They develop from pluripotent hematopoietic stem cells in the bone marrow. 
*   **Name Derivation:** The "B" stands for Bursa of Fabricius (the site of maturation in birds) and bone marrow in humans.
*   **Lifespan:** Naive small B cells live for less than 1 month, whereas memory B cells can survive for years.

#### 2. Anatomic Distribution
While they circulate in the bloodstream, a vast majority reside in specialized compartments within peripheral lymphoid tissues.
*   **Peripheral Blood:** Comprise **10–20%** of circulating [[lymphocytes]].
*   **Lymph Nodes:** Localized in the germinal centers, mantle zone, and medullary cords.
*   **Spleen:** Concentrated in the germinal centers of the white pulp and the red pulp.
*   **MALT (Mucosa-Associated Lymphoid Tissue):** Present in the central follicles of the gastrointestinal and respiratory tracts, such as Peyer's patches.

> [!warning] Diagram Alert
> schematic representation of a lymph node highlighting the b-cell zones in the outer cortex and germinal centers

#### 3. Surface Markers and Morphology
Identifying B-Lymphocytes relies heavily on their surface molecules, which are crucial for diagnostic immunophenotyping and flow cytometry.

*   **Antigen Receptor:** Recognize antigens via the B-cell receptor (BCR) complex, which primarily consists of membrane-bound [[immunoglobulins]] (usually [[IgM]] and [[IgD]] on mature, naive cells).
*   **CD Markers:** CD19, CD20, CD21, CD22, and CD23.
*   **Other Receptors:** Possess the Fc receptor and complement receptor (e.g., for C3b).
*   **Electron Microscopy:** The cell surface exhibits numerous [[microvilli]] (unlike the smooth surface of [[T lymphocytes]]).

> **Mnemonic for B-cell CD Markers:**
> To remember the cluster of differentiation markers for B-cells, think: **"B-cells are in their prime from 19 to 22!"** (They express CD19, CD20, CD21, and CD22).

#### 4. Cellular Function and Activation
The primary role of B cells is to produce [[antibodies]] to neutralize and eliminate extracellular microbes and toxins.
1.  **Antigen Recognition:** The BCR binds to specific extracellular antigens.
2.  **Costimulation:** Full activation usually requires a second signal, often provided by CD4+ T helper cells via the interaction of the CD40 receptor on the B cell and CD40 ligand (CD40L) on the T cell.
3.  **Differentiation:** Upon activation, B cells differentiate into:
    *   **Plasma cells:** Protein-producing factories that secrete hundreds to thousands of immunoglobulins per second. They possess an eccentric nucleus with a cart-wheel chromatin pattern and abundant rough endoplasmic reticulum.
    *   **Memory B cells:** Long-lived cells that remain in a state of heightened awareness to mount a rapid response upon re-exposure to the same [[antigen]].
4.  **Class Switching:** With the help of [[Cytokines|cytokines]] from T-cells, B cells switch from producing IgM/IgD to [[IgG]], [[IgA]], or [[IgE]].

> [!warning] Diagram Alert
> flowchart showing activation of a naive b-cell by a t-helper cell leading to differentiation into plasma cells and memory cells

#### 5. Key Characteristics of B-Lymphocytes
| Feature | Characteristic |
| :--- | :--- |
| **Primary Immunity Type** | Humoral immunity |
| **Secretory Product** | Immunoglobulins (Antibodies) |
| **Surface Antigen Receptor** | Surface immunoglobulin |
| **Key CD Markers** | CD19, CD20, CD21, CD22 |
| **Rosette Formation** | EAC-rosettes (Mouse erythrocytes) |
| **Blood Distribution** | 10–20% of circulating [[Functions of Blood\|white blood cells]] |
| **Effector Cell** | Plasma cell |

#### 6. Pathological Associations (B-Cell Disorders)
Derangements in B-cell development, regulation, or function lead to severe immunopathological conditions:

*   **Immunodeficiency Diseases:**
    *   **[[X-Linked Agammaglobulinemia]] (Bruton's):** Due to a mutation in the BTK gene (Bruton Tyrosine Kinase), leading to a failure of pre-B cells to mature. Patients lack mature B cells and antibodies, presenting with recurrent bacterial infections.
    *   **[[Hyper-IgM Syndrome]]:** Due to a mutated CD40 receptor on B cells (or CD40L on T cells). B cells cannot receive the second signal to undergo class switching, leading to high IgM but low IgG, IgA, and IgE.
    *   **[[Common Variable Immunodeficiency]] (CVID):** Defect in B-cell differentiation to plasma cells, leading to hypogammaglobulinemia.
*   **Neoplastic Proliferations (Malignancies):**
    *   **[[Plasma Cell Neoplasms]]:** Such as [[Multiple Myeloma]], characterized by the monoclonal proliferation of plasma cells secreting excessive monoclonal immunoglobulins (M-protein) and Bence Jones proteins.
    *   **Non-Hodgkin Lymphomas (NHL):** Most NHLs (approx. 85%) are of B-cell origin, including [[Follicular lymphoma]] (from germinal center centrocytes/centroblasts), [[Burkitt lymphoma]] (associated with [[Epstein-Barr Virus]] and t(8;14) MYC translocation), and [[Diffuse Large B-cell Lymphoma]].
    *   **[[Chronic Lymphocytic Leukemia]] (CLL):** Neoplastic proliferation of mature, immunologically incompetent [[B lymphocytes]] forming characteristic smudge cells on a peripheral blood smear.
*   **Autoimmune Diseases:**
    *   Abnormal B-cell tolerance allows the persistence of self-reactive lymphocytes, leading to the production of autoantibodies (e.g., Antinuclear antibodies in [[Systemic Lupus Erythematosus]]).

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
