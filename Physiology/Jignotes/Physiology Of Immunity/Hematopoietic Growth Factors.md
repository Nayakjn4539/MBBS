---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 518
---
# Hematopoietic Growth Factors

### **Classification and Overview of Hematopoietic Growth Factors**

Hematopoietic Growth Factors (HGFs) are a specialized group of [[glycoproteins]] and [[Cytokines|cytokines]] that regulate the proliferation, differentiation, and survival of Pluripotent Hematopoietic Stem Cells and their committed progenitor cells in the bone marrow. They play a critical role in hemopoiesis (blood cell formation) and the coordination of the immune system in response to infections and [[inflammation]].

### **Major Categories of Hematopoietic Growth Factors**

**1. Stem Cell Factor (SCF)**
*   **Function:** Vital for the overall proliferation and self-renewal of early Hematopoietic Stem Cells (HSCs). 
*   **Target:** Acts on uncommitted [[Haematopoetic Stem cell transplantation|stem cells]] before they differentiate into specific lineages.

**2. Colony-Stimulating Factors (CSFs)**
These factors stimulate progenitor cells to grow and form colonies of specific [[Functions of Blood\|leukocytes]] or [[Red Cells|erythrocytes]]. 
*   **Granulocyte-Macrophage Colony-Stimulating Factor (GM-CSF):** Influences multiple cell lines, promoting the growth and differentiation of erythrocytes, granulocytes, and megakaryocytes.
*   **Granulocyte Colony-Stimulating Factor (G-CSF):** Specifically stimulates the production and maturation of [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Macrophage Colony-Stimulating Factor (M-CSF or CSF-1):** Drives the differentiation of progenitor cells exclusively into [[monocytes]] and [[macrophages]].

**3. [[Interleukins]] (ILs)**
Multiple interleukins participate in a sequential cascade to convert uncommitted stem cells into committed progenitor cells.
*   **Interleukin-1 (IL-1) and Interleukin-6 (IL-6):** Act early in the hematopoietic cascade to prime stem cells.
*   **Interleukin-3 (IL-3):** Also known as **multi-CSF**, it influences a wide array of cell lines including erythroid cells, megakaryocytes, [[basophils]], and mast cells.
*   **Interleukin-5 (IL-5):** A highly specific growth factor dedicated to the development and activation of [[Neutrophil Structure and Function|eosinophils]].
*   **Interleukin-4 (IL-4) and Interleukin-7 (IL-7):** Essential for the development and maturation of [[B lymphocytes]].

**4. Lineage-Specific Hormones**
*   **[[Erythropoietin]] (EPO):** A glycoprotein hormone primarily produced by the peritubular capillary cells of the [[kidney]] (85%) and perivenous hepatocytes of the liver (15%). It prevents [[apoptosis]] of erythroid progenitor cells and stimulates [[erythropoiesis]]. Secretion is triggered by [[hypoxia]] and [[alkalosis]].
*   **Thrombopoietin (TPO):** Produced mainly by the liver and kidney. It specifically regulates the development of megakaryocytes and the subsequent release of [[platelets]] (thrombopoiesis).

---

### **Target Cells and Sources of Key Hematopoietic Growth Factors**

| Cell Lineage Target | Cytokines / Hematopoietic Growth Factors | Major Cellular Sources |
| :--- | :--- | :--- |
| **Erythroid-BFU** | Erythropoietin, IL-3, [[Interleukins\|IL-4]], GM-CSF | Kidney, Liver, [[T lymphocytes]], Fibroblasts |
| **Erythroid-CFU** | Erythropoietin | Kidney (peritubular cells), Liver |
| **Neutrophil / Macrophage** | GM-CSF | Endothelial cells, fibroblasts, monocytes, T lymphocytes |
| **Neutrophil** | G-CSF | Endothelial cells, fibroblasts, monocytes |
| **Macrophage** | M-CSF (CSF-1), [[Cytokines\|IL-1]], IL-8 | Endothelial cells, fibroblasts, monocytes |
| **Eosinophil** | IL-5, IL-3 | Activated T helper cells, mast cells |
| **Basophil / Mast cell** | IL-3, GM-CSF | T lymphocytes, bone marrow stroma |
| **Megakaryocyte** | Thrombopoietin, IL-3, IL-1, IL-6, IL-4, GM-CSF | Liver, kidney, endothelial cells |
| **B lymphocytes** | IL-7, IL-4, IL-5 | Bone marrow stromal cells, T lymphocytes |
| **T lymphocytes** | IL-2, Erythropoietin, GM-CSF | Activated [[T cells]] |

---

> [!warning] Diagram Alert
> Flowchart illustrating the stages of hemopoiesis starting from Pluripotent Hematopoietic Stem Cells (PHSC) down to mature blood cells, highlighting the specific Hematopoietic Growth Factors (e.g., SCF, IL-3, EPO, TPO, G-CSF) acting at each critical differentiation branch.

---

### **Clinical Pharmacology and Applied Aspects**

Recombinant DNA technology has allowed the synthesis of several Hematopoietic Growth Factors for clinical use, particularly in managing bone marrow failure, [[aplastic anemia]], and treatment-induced [[leukopenia]].

*   **[[Filgrastim]]**: Recombinant G-CSF. Used extensively to treat [[neutropenia]] associated with cytotoxic chemotherapy, accelerating the recovery of neutrophils.
*   **[[Sargramostim]]**: Recombinant GM-CSF. Used to stimulate the production of multiple myeloid cells (including macrophages and granulocytes) following [[Bone Marrow Examination and Biopsy|bone marrow transplantation]].
*   **Epoetin alfa and Darbepoetin alfa**: Recombinant forms of Erythropoietin. Administered to treat [[Definition and Classification of Anemia|anemia]] associated with [[chronic renal failure]] or secondary to [[Chemotherapy of Multi-bacillary Leprosy\|chemotherapy]].

> **Mnemonic for Key Interleukin Functions in Hematopoiesis and Immunity:**
> Remember **"Hot T-Bone stEAK"**
> *   **IL-1:** Causes fever (**Hot**)
> *   **IL-2:** Stimulates **T** cells
> *   **IL-3:** Stimulates **Bone** marrow (multi-CSF)
> *   **IL-4:** Stimulates Ig**E** production
> *   **IL-5:** Stimulates Ig**A** and **Eosinophils**
> *   **IL-6:** Stimulates a**K**ute (acute) phase protein production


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
