---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 374
---

# B Lymphocytes

B lymphocytes (or [[B cells]]) are a vital subset of cells in the immune system representing the primary mediators of [[humoral immunity]] (antibody-mediated immunity). They account for approximately 10-15% of the total peripheral blood lymphocytes.

#### Origin and Distribution
*   **Origin:** The name "B cell" originates from the bursa of Fabricius, which is the site of their maturation in birds. In humans and other mammals, they originate and mature in the bone marrow.
*   **Distribution:** 
    *   Bone marrow: Constitutes 80-90% of the local lymphocyte population.
    *   [[Lymph nodes]]: Predominantly populate the cortex and medulla, localizing in the primary follicles and secondary follicles (also known as germinal centers).
    *   [[Spleen]]: Found abundantly in the white pulp, particularly within the marginal zone and lymphoid follicles.

#### Development and Maturation
The development of B cells occurs in two distinct phases: an antigen-independent phase in the bone marrow and an antigen-dependent phase in the [[peripheral lymphoid organs]]. 

1.  **Pro-B cell**: The earliest committed precursor originating from the lymphoid stem cell.
2.  **Pre-B cell**: Characterized by the synthesis of cytoplasmic µ heavy chains and a surrogate light chain.
3.  **Immature B cell**: Expresses membrane-bound [[IgM]] as its specific B cell receptor (BCR). At this stage, self-reactive cells undergo negative selection via [[apoptosis]] to maintain [[immunological tolerance]].
4.  **Mature B cell**: Co-expresses membrane IgM and [[IgD]] and migrates to peripheral tissues.

> [!warning] Diagram Alert
> flowchart showing the sequential development of B lymphocytes from lymphoid stem cells to mature B cells in the bone marrow

#### Surface Markers and Receptors
*   **B cell receptor (BCR):** Consists of membrane-bound [[immunoglobulins]] (IgM and IgD on naive cells) that specifically recognize and bind to a target [[antigen]].
*   **CD Markers:** Important surface proteins used for identification. 
    *   *Mnemonic:* **"B-cells are in their late teens and early twenties!"** -> They express CD19, CD20, CD21, and CD22.
    *   CD21 specifically acts as the complement receptor 2 (CR2) which binds to the complement fragment C3d.
*   **MHC class II molecules:** Expressed constitutively, allowing B cells to act as highly efficient [[Antigen Presenting Cells|antigen-presenting cells]] (APCs).

#### Subpopulations of B Cells
*   **Conventional B cells (B-2 cells):** The standard cells that participate in systemic humoral immunity.
*   **B-1 cells:** A rare subset found predominantly in the peritoneal cavity and mucosal tissues that share features of both innate and acquired immunity.
*   **Marginal-zone B cells:** Located at the edges of lymphoid follicles in the spleen. They are primarily responsible for producing rapid responses against bacterial polysaccharide antigens.

#### Activation and Immune Response
Activation of B lymphocytes transforms them from dormant cells into active effector cells. This requires an antigenic stimulus and can occur via two pathways depending on the nature of the antigen:

*   **T-dependent (TD) Antigens:** 
    *   B cells recognize the antigen via their BCR, internalize it via [[receptor-mediated endocytosis]], and process it via the endocytic pathway.
    *   The processed antigenic peptides are presented on the surface alongside MHC class II molecules to activated [[Helper T cells]] (specifically the Th2 cells).
    *   The Th2 cells secrete [[Cytokines\|cytokines]] (like [[Interleukins|IL-4]], IL-5, and [[Cytokines|IL-6]]) which stimulate the B cell to undergo heavy clonal proliferation and isotype switching (class switching).
*   **T-independent (TI) Antigens:** 
    *   Antigens like bacterial capsular polysaccharides can directly cross-link multiple BCRs and activate B cells without T cell help.
    *   This predominantly generates a low-affinity IgM response and generally does not result in the formation of memory cells.

> [!warning] Diagram Alert
> schematic representation showing B cell activation pathways comparing T-dependent and T-independent antigen responses

#### Effector Differentiation: Plasma Cells vs. Memory B Cells
Following activation, B cells differentiate into two distinct functional cell types to combat the infection.

| Feature | Plasma Cells | Memory B Cells |
| :--- | :--- | :--- |
| **Primary Function** | Act as large antibody-secreting factories. | Provide long-term immunological memory for subsequent exposures. |
| **Lifespan** | Generally short-lived. | Long-lived (can survive for years). |
| **Surface Immunoglobulins** | Absent (do not synthesize membrane Ig). | Present (bear high-affinity membrane Ig of switched classes). |
| **MHC class II molecules** | Absent. | Present. |
| **Class Switching** | Do not undergo further class switch. | Capable of rapid class-switched responses. |
| **Morphology** | Large cells with eccentric nucleus and abundant rough endoplasmic reticulum. | Morphologically resemble small, resting [[lymphocytes]]. |

#### Functions in the Immune System
1.  **Humoral Immunity:** Synthesis and secretion of [[Antibody]] that neutralize extracellular pathogens and toxins.
2.  **Antigen Presentation:** Capturing foreign antigens, processing them, and presenting them to [[Cell Mediated Immunity|CD4 T cells]] to initiate and regulate the broader immune response.
3.  **Immunological Memory:** Rapidly mounting an exaggerated and highly specific antibody response upon re-exposure to a previously encountered pathogen.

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
