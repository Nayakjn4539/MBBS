---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 370
---

# Peripheral Lymphoid Organs

Peripheral lymphoid organs (or [[Primary and Secondary Lymphoid Organs#Secondary Lymphoid Organs|secondary lymphoid organs]]) are the anatomical structures where immunologically competent [[lymphocytes]] migrate after developing in the [[central lymphoid organs]] (such as the [[thymus]] and bone marrow). These organs provide the optimal microenvironment for lymphocytes to encounter microbial antigens, proliferate, and mount a specific immune response (both [[Cell Mediated Immunity]] and antibody-mediated immunity).

#### 1. [[Lymph Node]]
[[Lymph nodes]] are small, bean-shaped organs occurring in clusters or chains along the course of lymphatic vessels. They act as physiological barriers and filters to trap antigens from the regional [[lymph]] fluid. 

**Anatomical Zones:**
*   **Cortex (Outer Region):** This is the primary **B cell area**. It contains primary lymphoid follicles (accumulations of resting [[B-lymphocytes]]). Upon antigenic stimulation, these develop into secondary follicles which contain a central, dividing germinal center surrounded by a mantle layer. The cortex also houses dendritic macrophages that capture and process antigens.
*   **Paracortex (Middle Region):** This is the primary **T cell area** located between the cortex and the medulla. It is densely populated with naive T cells, [[macrophages]], and interdigitating dendritic cells which trap antigens and present them to [[T cells]].
*   **Medulla (Inner Region):** The innermost area is predominantly a **B cell area**. It contains medullary cords—elongated branching bands rich in B-lymphocytes and antibody-secreting plasma cells, alongside macrophages.

*Mnemonic to remember Lymph Node Zones:* 
**C**ats **B**ite, **Para**troopers **T**hrow, **P**igs **M**ud
*   **C**ortex = **B** cells
*   **Para**cortex = **T** cells
*   **P**lasma cells = **M**edulla

> [!warning] Diagram Alert
> Cross-section of a lymph node demonstrating the outer cortex with lymphoid follicles, the paracortical T-cell zone, and the inner medulla with medullary cords, afferent and efferent lymphatic vessels

#### 2. [[Spleen]]
The spleen is the largest secondary lymphoid organ. Unlike lymph nodes which filter lymph, the spleen functions as a systemic filter trapping blood-borne foreign particles and microorganisms. It also serves as the graveyard for old or defective red blood cells ([[Red Cells|RBCs]]).

**Anatomical Zones:**
*   **White Pulp:** The primary immunological region containing densely packed [[T-lymphocytes]] and B-lymphocytes. 
    *   **Periarteriolar lymphoid sheath (PALS):** The **T cell area** immediately surrounding the central arteriole.
    *   **Marginal zone / Perifollicular region:** The **B cell area** located peripheral to the PALS. It contains primary follicles and secondary follicles (also known as Malpighian corpuscles) populated with [[B cells]] and macrophages.
*   **Red Pulp:** This area surrounds the vascular sinusoids and is filled with RBCs. It is the site where defective erythrocytes are destroyed by [[tissue macrophages]].

**Clinical Defect of the Spleen:**
Structural abnormalities of the spleen or surgical removal ([[splenectomy]]) lead to a drastically increased susceptibility to severe bacterial sepsis. 
*Mnemonic for organisms causing post-splenectomy sepsis:* **SHiN** (these are all encapsulated bacteria normally cleared by the spleen)
*   **S** - *Streptococcus pneumoniae*
*   **H** - *[[Haemophilus influenzae]]*
*   **N** - *[[Neisseria meningitidis]]*

> [!warning] Diagram Alert
> Cross-section of the spleen showing the red pulp areas filled with RBCs and the white pulp areas organized around central arterioles, illustrating the periarteriolar lymphoid sheath (PALS)

#### 3. Mucosa-Associated Lymphoid Tissue (MALT)
The mucous membranes lining the intestinal tract, respiratory tract, and urogenital tract have a massive surface area and are major portals of entry for pathogens. MALT refers to the subepithelial accumulations of lymphoid tissue that defend these mucosal surfaces. 

**Structural Arrangements:**
*   **Loose Clusters:** Frequently found in the lamina propria of intestinal villi.
*   **Organized Structures:** Includes the pharyngeal tonsils, appendix, and Peyer's patches.

**Layers of Intestinal MALT (GALT):**
*   **Submucosa**: Contains **Peyer's patches**, which are large nodules consisting of 30-40 primary follicles and secondary follicles similar to those in lymph nodes.
*   **Lamina propria**: Contains diffuse clusters of B cells, plasma cells, T helper cells, and macrophages.
*   **Epithelial layer**: 
    *   Contains specialized **intraepithelial lymphocytes (IELs)**, which are predominantly $\gamma\delta$ T cells that respond to lipid antigens.
    *   Contains modified epithelial cells called **M cells** (Microfold cells). They lack microvilli and specialize in transcytosis—transporting antigens from the gut lumen directly to the underlying [[lymphoid cells]].

**Cutaneous-Associated Lymphoid Tissue (CALT):**
Skin also participates in peripheral defense, possessing loose lymphocytes and specialized [[antigen presenting cells]] in the [[epidermis]] called **[[Langerhans Cell Histiocytosis|Langerhans cells]]**.

### Summary of Lymphocyte Segregation

| Lymphoid Organ | T cell area | B cell area |
| :--- | :--- | :--- |
| **Lymph Node** | Paracortex | Cortex (Follicles) & Medulla (Cords) |
| **Spleen** | Periarteriolar lymphoid sheath (PALS) | Marginal zone & Malpighian corpuscles |
| **MALT** | Interfollicular regions & Epithelial layer (IELs) | Peyer's patches & Lamina propria |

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
