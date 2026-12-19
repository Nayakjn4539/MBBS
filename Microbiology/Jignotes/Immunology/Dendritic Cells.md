---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 377
---

# Dendritic Cells

Dendritic cells (DCs) are highly specialized [[Antigen Presenting Cells|antigen-presenting cells]] (APCs) of the immune system. They are uniquely equipped to capture, process, and present antigenic peptides to [[T lymphocytes]], acting as the critical messengers that link [[innate immunity]] with [[adaptive immunity]].

#### Origin and Morphology
*   **Origin:** They originate from the bone marrow, developing either as a separate lineage from [[Haematopoetic Stem cell transplantation|stem cells]] or differentiating from the macrophage lineage. 
*   **Morphology:** They are named for their long, membranous, branch-like cytoplasmic extensions that closely resemble the dendrites of neurons.
*   **Nature:** Unlike [[macrophages]], classical dendritic cells are considered non-phagocytic in nature. They acquire antigens primarily through receptor-mediated endocytosis and pinocytosis.

> [!warning] Diagram Alert
> Structure of a dendritic cell showing star-shaped morphology with long membranous cytoplasmic extensions presenting an antigen to a T cell receptor

#### Key Surface Markers
To function as the most efficient antigen-presenting cells, they constitutively express high levels of essential surface proteins:
1.  **MHC class II molecules:** Used to display processed exogenous antigens.
2.  **B7 molecules (e.g., CD80/CD86):** Crucial co-stimulatory molecules required to deliver the second activation signal to [[helper T cells]].

#### Core Immunological Functions
*   **Antigen Presentation:** They capture microbial antigens at sites of entry (e.g., skin, mucosal membranes), process them into smaller peptides, and present them on their surface using the endocytic pathway.
*   **Transportation:** They serve as delivery vehicles, migrating from peripheral tissues through the lymphatic system to the regional [[lymph nodes]] to encounter naive T cells.
*   **Cytokine Production:** In response to microbes, they produce numerous [[Cytokines|cytokines]] that initiate [[inflammation]] and direct the differentiation of [[T cells]] (e.g., polarizing them into Th1 or Th2 subsets).
*   **Bridging Immunity:** By recognizing pathogen patterns (innate) and activating specific T cells (adaptive), they serve as the ultimate bridge between the [[Natural Killer Cells|innate immune system]] and adaptive immune system.

---

### Classification and Distribution of Dendritic Cells

Dendritic cells are widely distributed throughout the body to ensure maximum surveillance against invading pathogens.

| Types of Dendritic Cells | Anatomical Site | Primary Function / Characteristics |
| :--- | :--- | :--- |
| **[[Langerhans Cell Histiocytosis\|Langerhans cells]]** | Skin (epidermis) and mucosa | High expression of MHC class II and B7 molecules; specialized for early antigen capture. |
| **Interstitial dendritic cells** | Connective tissues of major organs ([[Anantomical development of lungs\|lungs]], liver, [[spleen]]) | Surveillance and antigen capture in solid organs. |
| **Interdigitating dendritic cells** | [[Thymus]] and paracortical (T cell area) of lymph nodes | Antigen presentation to T cells; critical for T cell activation and thymic selection. |
| **Circulating dendritic cells** | [[Blood]] and [[lymph]] | Transporting captured antigens to secondary lymphoid organs. |
| **Follicular dendritic cells** | Lymphoid follicles of lymph nodes and spleen | Specialized cells for B cell maturation and differentiation (see special features below). |

> **Mnemonic to remember the types of Dendritic Cells:**
> **"FLIIC"** (Think: DCs *flick* antigens to the T cells!)
> *   **F**ollicular dendritic cells
> *   **L**angerhans cells
> *   **I**nterstitial dendritic cells
> *   **I**nterdigitating dendritic cells
> *   **C**irculating dendritic cells

---

### Special Focus: Follicular Dendritic Cells (FDCs)

Follicular dendritic cells possess significantly different functional and structural characteristics compared to other conventional DCs. They reside exclusively in the B cell zones (germinal centers) of lymphoid organs.

**Key Differences from Conventional DCs:**
*   **Target Recognition:** They recognize and trap intact antigen-antibody complexes rather than processing free antigen.
*   **Lack of Processing:** They **do not** act as standard antigen-presenting cells (APCs) for T cells.
*   **Surface Markers:** They **do not** express MHC class II molecules or B7 molecules.
*   **Target Cell:** They interact exclusively with [[B lymphocytes]], playing an essential role in B cell maturation, differentiation, and the generation of memory B cells during the humoral immune response.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
