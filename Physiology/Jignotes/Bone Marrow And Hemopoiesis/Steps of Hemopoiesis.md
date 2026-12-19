---
status: pending
tags: []
subject: Physiology
topic: Bone Marrow And Hemopoiesis
up: 412
---
# Steps of Hemopoiesis

Hemopoiesis (or hematopoiesis) is the continuous process of blood cell formation, development, and maturation in the bone marrow. The development of all blood cells occurs through four major cell-stage hierarchies: **Stem cells**, **Progenitor cells**, **Precursor cells**, and **Mature cells**. 

> [!warning] Diagram Alert
> Flowchart depicting the hierarchy of hemopoiesis from Pluripotent stem cells down to various mature blood cells

---

#### 1. Stem Cells
Stem cells are the foundational cells of the bone marrow (constituting about 0.5% of marrow cells). They possess two unique physiological properties:
*   **Self-renewal:** They have the capacity to multiply and renew themselves continuously. Thus, the bone marrow is never depleted of its stem cell pool.
*   **Differentiation:** They have the innate capacity to develop into highly specialized cell types.

**Categories of Stem Cells:**
*   **Pluripotent stem cells (PPSC):** Also known as hemocytoblasts, these are the mother stem cells capable of producing all lineages of blood cells.
*   **Committed stem cells:** Developed from PPSC, these cells are committed to a specific developmental path. They are broadly divided into two major types:
    1.  **Myeloid stem cells:** Pluripotent in nature, these form the erythroid series (for red blood cells), megakaryocytic series (for [[platelets]]), monocytic series (for [[monocytes]]), and granulocytic series (for granulocytes).
    2.  **Lymphoid stem cells:** These are unipotent stem cells (UPSC) that differentiate exclusively into [[lymphocytes]] ([[B cells]] and [[T cells]]).

#### 2. Progenitor Cells
Progenitor cells are the immediate descendants of committed stem cells. Unlike stem cells, they have limited or no capacity for self-renewal and are heavily committed to forming specific cell lines. 
*   They form functional clusters known as **colony-forming units (CFUs)** or **burst-forming units (BFUs)**. 
*   **Examples:** 
    *   **CFU-GEMM**: The progenitor for granulocytes, [[Red Cells|erythrocytes]], megakaryocytes, and monocytes.
    *   **BFU-E** and **CFU-E**: Specific progenitors for the erythroid series. BFU-E forms moderate to large colonies and matures into CFU-E, which in turn gives rise to erythroblasts.

#### 3. Precursor Cells
Precursor cells develop from progenitor cells and are the first morphologically identifiable cells in the bone marrow under a microscope. 
*   They are typically referred to as **blast cells** (e.g., proerythroblasts / normoblasts in [[erythropoiesis]], myeloblasts in leucopoiesis, and megakaryoblasts in thrombopoiesis).
*   During this stage, several distinct cellular changes take place to form the mature cell:
    1.  Progressive reduction in overall cell size.
    2.  Decrease in the size of the nucleus and number of nucleoli.
    3.  Condensation of chromatin material, often followed by the complete extrusion or disappearance of the nucleus (as seen in red blood cells and platelets).
    4.  Alteration in cytoplasmic staining (e.g., shifting from deep basophilic to acidophilic).

#### 4. Mature Cells
These are the fully differentiated, functional cells that are released from the bone marrow into the peripheral circulation to perform their physiological duties (e.g., erythrocytes, [[Leukocyte Classification#Neutrophils|neutrophils]], [[Neutrophil Structure and Function|eosinophils]], [[basophils]], monocytes, lymphocytes, and platelets).

---

### Summary Table: Stem Cells vs. Progenitor Cells vs. Precursor Cells

| Feature | Stem Cells | Progenitor Cells | Precursor Cells |
| :--- | :--- | :--- | :--- |
| **Self-Renewal** | Highly active | Very limited or absent | Absent |
| **Differentiation Potential** | Pluripotent or Multipotent | Oligopotent or Unipotent | Unipotent |
| **Morphological Identification** | Cannot be morphologically distinguished | Cannot be morphologically distinguished | First morphologically identifiable cells (blast cells) |
| **Examples** | Hemocytoblasts, Myeloid stem cells | CFU-GEMM, CFU-E, BFU-E | Proerythroblasts, Myeloblasts |

---
**Mnemonic to remember the hierarchy of Hemopoiesis:**
**S**ome **P**eople **P**refer **M**edicine
*   **S**tem Cells
*   **P**rogenitor Cells
*   **P**recursor Cells
*   **M**ature Cells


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
