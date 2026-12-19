---
status: pending
tags: []
subject: Physiology
topic: Bone Marrow And Hemopoiesis
up: 414
---

# Hemopoietic Growth Factors

### Hemopoietic Growth Factors (HGFs)

Hemopoietic Growth Factors are specialized [[Cytokines|cytokines]] and [[glycoproteins]] that regulate the proliferation, differentiation, survival, and functional activation of hematopoietic stem cells and committed progenitor cells in the bone marrow. These factors ensure a steady and responsive supply of circulating blood cells during both normal conditions and times of increased demand, such as hemorrhage or [[Hospital Infection Control\|infection]]. 

#### Sources of Hemopoietic Growth Factors
HGFs are synthesized and secreted by multiple tissues and cells within the hematopoietic microenvironment and peripheral organs. Major sources include:
*   **[[T lymphocytes]]** and **[[B lymphocytes]]**
*   **[[Monocytes]]** and **[[Macrophages]]**
*   **Fibroblasts**
*   **Endothelial cells**
*   **Liver** and **Kidneys** (Major sources of specific factors like [[Erythropoietin]] and Thrombopoietin)

#### Classification and Key Types of HGFs
Hemopoietic Growth Factors are broadly classified into colony-stimulating factors, interleukins, and specialized lineage-specific hormones. Many are highly specific, while others act on multiple cell lines (pleiotropic).

**1. Erythropoietin (EPO)**
*   **Target:** Stimulates [[Erythropoiesis]] by acting on Erythroid-CFU and Erythroid-BFU.
*   **Source:** Produced primarily by the peritubular capillary cells of the [[kidney]] (85%) and perivenous hepatocytes of the liver (15%).
*   **Action:** It regulates the production of [[Red Cells|Red blood cells]] by inhibiting [[apoptosis]] of progenitor cells, largely driven by [[hypoxia]].

**2. Colony-Stimulating Factors (CSFs)**
These factors stimulate pluripotent stem cells and progenitor cells to grow as colonies in the bone marrow.
*   **Granulocyte Colony-Stimulating Factor (G-CSF):** Promotes the production and maturation of [[Leukocyte Classification#Neutrophils|Neutrophils]].
*   **Macrophage Colony-Stimulating Factor (M-CSF / CSF-1):** Promotes the growth of Monocytes and Macrophages.
*   **Granulocyte-Macrophage Colony-Stimulating Factor (GM-CSF):** A multi-lineage factor that stimulates the production of Neutrophils, Macrophages, [[Eosinophil Structure and Function|Eosinophils]], and Megakaryocytes. 

**3. [[Interleukins]] (ILs)**
A large group of cytokines that act sequentially to convert uncommitted stem cells to committed progenitor cells.
*   **IL-1 & IL-6:** Act early alongside IL-3 to trigger pluripotential stem cells.
*   **IL-3 (Multi-CSF):** Stimulates multiple lineages including Erythroid-BFU, Eosinophils, [[Basophils]], Mast cells, and Megakaryocytes.
*   **IL-5:** Highly specific for the growth and differentiation of Eosinophils.
*   **IL-7:** Promotes the survival and differentiation of B lymphocytes.
*   **IL-2:** Promotes growth and differentiation of T lymphocytes.

**4. Thrombopoietin (TPO)**
*   **Target:** Stimulates Thrombopoiesis by acting on Megakaryocytes.
*   **Source:** Synthesized predominantly by the liver and kidneys.
*   **Action:** Regulates the production of [[Platelets]] through a feedback mechanism involving platelet binding.

**5. Stem Cell Factor (SCF)**
*   **Target/Action:** Essential for the overall proliferation and self-renewal of early hematopoietic stem cells (HSCs) and acts as a primary growth factor for Mast cells.

> [!warning] Diagram Alert
> Flowchart of hemopoiesis stages showing pluripotent stem cells, specific progenitor cells, and the specific hemopoietic growth factors acting at each stage of differentiation

---

#### Target Cells and their Hemopoietic Growth Factors

| Cell Lineage | Key Cytokines / Hemopoietic Growth Factors |
| :--- | :--- |
| **Erythroid-BFU** | Erythropoietin, IL-3, IL-4, GM-CSF |
| **Erythroid-CFU** | Erythropoietin |
| **Neutrophil-Macrophage** | GM-CSF |
| **Macrophage** | CSF-1 (M-CSF), IL-1, IL-8 |
| **Neutrophil** | G-CSF |
| **Eosinophil** | IL-5, IL-3 |
| **Basophil / Mast cell** | IL-3, GM-CSF (Basophil); SCF (Mast cell) |
| **Megakaryocyte** | IL-3, IL-1, IL-6, IL-4, GM-CSF, LIF, Thrombopoietin |
| **B lymphocytes** | IL-7, IL-4, IL-5, SCDC |
| **T lymphocyte** | IL-2, Erythropoietin, GM-CSF |

#### Clinical Pharmacology and Applied Physiology
*   **Recombinant HGFs:** Many HGFs are synthesized artificially and used to boost immunity and cell counts in patients. 
    *   **Filgrastim:** Recombinant form of G-CSF given to stimulate Neutrophils in patients with [[agranulocytosis]] or undergoing chemotherapy.
    *   **Sargramostim:** Recombinant form of GM-CSF given to stimulate Neutrophils and Macrophages.
    *   **Epoetin alfa / Darbepoetin alfa:** Recombinant forms of Erythropoietin used for patients with [[chronic renal failure]] facing [[Definition and Classification of Anemia|anemia]] due to the loss of renal mass.

> **Mnemonic for Key Interleukins and their Targets:**
> *   "**Base** **Mast** **3**": **Baso**phils and **Mast** cells rely on IL-**3**.
> *   "**Eosino-FIVE**": **Eosino**phils specifically depend on IL-**5**.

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
