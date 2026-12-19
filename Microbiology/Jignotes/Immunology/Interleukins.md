---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 380
---

# Interleukins

Interleukins (ILs) are a highly specialized group of [[Cytokines|cytokines]] primarily produced by [[macrophages]], [[monocytes]], and various subsets of [[T lymphocytes]]. They act as chemical messengers that regulate the development, differentiation, and activation of the immune system, bridging both [[innate immunity]] and [[acquired immunity]].

> [!warning] Diagram Alert
> Flowchart illustrating the network of interleukins released by antigen-presenting cells (APCs) activating naive T cells, and the subsequent cytokine cascade targeting B cells, Macrophages, and Eosinophils

---

#### 1. Major Interleukins, Sources, and Functions

The table below summarizes the key interleukins involved in the immune response, detailing their primary cellular sources and effector functions.

| Interleukin | Major Secretory Cells | Primary Functions |
| :--- | :--- | :--- |
| **[[Cytokines\|IL-1]]** | Macrophages, Monocytes, all nucleated cells | Stimulates [[T cells]] to produce IL-2; promotes B cell proliferation; induces neutrophil chemotaxis; acts as an endogenous pyrogen (causes fever). |
| **IL-2** | T cells | Major activator of T cells and [[B cells]]; enhances cytotoxicity of T cells and [[Natural killer cells]]; assists in the destruction of tumor cells. |
| **IL-3** | T cells | Acts as a growth factor for bone marrow stem cells; stimulates hematopoiesis. |
| **[[Interleukins\|IL-4]]** | T helper cells (Th2) | Promotes B cell proliferation and [[Antibody]] production (specifically isotype switching to IgE). |
| **IL-5** | T helper cells (Th2) | Drives eosinophil activation and chemotaxis. |
| **IL-6** | T cells, B cells, Macrophages, Fibroblasts | Stimulates B cell proliferation; acts as an endogenous pyrogen (fever). |
| **IL-7** | [[Spleen]], Bone marrow stromal cells | Mediates stem cell differentiation and maturation of B and T cell precursors. |
| **IL-8** | Macrophages | Potent mediator of neutrophil chemotaxis (attracts neutrophils to the site of infection). |
| **IL-9** | T cells | Promotes mast cell activation. |
| **IL-10** | T cells, B cells, Macrophages | **Immunosuppressive:** Inhibits Th1 cell differentiation and suppresses macrophage function. |
| **IL-11** | Bone marrow stromal cells | Drives megakaryocyte differentiation. |
| **IL-12** | Macrophages, B cells | Activates Natural killer cells; stimulates CD4+ T cell differentiation into Th1 cells. |
| **IL-13** | T cells | Promotes [[B Lymphocytes\|B cell]] growth and differentiation. |
| **IL-14** | T cells | Promotes B cell proliferation. |
| **IL-15** | T cells | Activates Natural killer cells. |
| **IL-16** | Monocytes | Acts as a chemoattractant specifically for CD4+ T cells. |
| **[[Psoriasis\|IL-17]]** | CD4+ T cells (Th17) | Induces cytokine production; highly involved in recruiting [[Leukocyte Classification#Neutrophils\|neutrophils]] and driving inflammatory [[autoimmune diseases]] (e.g., [[psoriasis]], [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]). |
| **IL-18** | Macrophages | Induces Interferon-gamma (IFN-γ) production. |
| **IL-22** | Th17 cells | Works synergistically with IL-17 to recruit neutrophils and induce tissue inflammation. |

---

#### 2. T-Helper Cell Subsets and Interleukin Profiles

Upon antigenic stimulation, naive T helper cells (CD4+) differentiate into distinct subsets, each defined by the specific interleukins they secrete.

*   **T helper 1 cells (Th1):** 
    *   *Secretions:* IL-2, Interferon-gamma (IFN-γ).
    *   *Role:* Modulates [[Cell Mediated Immunity]]; activates resting macrophages to kill intracellular microbes (e.g., *[[Mycobacterium tuberculosis]]*, *[[Leishmaniasis|Leishmania]]*).
*   **T helper 2 cells (Th2):** 
    *   *Secretions:* IL-4, IL-5, IL-6, IL-10.
    *   *Role:* Modulates [[humoral immunity]]; activates B cells to differentiate into plasma cells for antibody production; defends against extracellular parasites (e.g., helminths).
*   **T helper 17 cells (Th17):** 
    *   *Secretions:* IL-17, IL-22.
    *   *Role:* Primarily involved in recruiting neutrophils and mediating intense inflammatory responses; linked to the pathogenesis of multiple autoimmune diseases.
*   **Regulatory T cells (Treg / Th0):**
    *   *Surface Markers:* CD4, CD25, and Foxp3.
    *   *Role:* Secrete anti-inflammatory cytokines to provide peripheral tolerance to self-antigens and prevent autoimmune diseases.

---

#### 3. High-Yield Mnemonics for Interleukins

**"HOT T-BONE stEAK"**
Use this classic mnemonic to remember the primary functions of interleukins 1 through 6:
*   **HOT:** **IL-1** causes fever (endogenous pyrogen).
*   **T:** **IL-2** stimulates **T** cells (and B cells).
*   **BONE:** **IL-3** stimulates **BONE** marrow stem cell growth.
*   **E:** **IL-4** stimulates Ig**E** production (and B cell proliferation).
*   **A:** **IL-5** stimulates Ig**A** production and eosinophil **A**ctivation.
*   **K:** **IL-6** stimulates a**K**ute (acute) phase proteins and fever.

**"Clean up on Aisle 8"**
*   **IL-8** recruits Neutrophils to clean up bacterial infections (neutrophil chemotaxis).

**"IL-10 STOPS the Men"**
*   **IL-10** attenuates the immune response (immunosuppressive), stopping Th1 cells and suppressing Macrophages.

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
