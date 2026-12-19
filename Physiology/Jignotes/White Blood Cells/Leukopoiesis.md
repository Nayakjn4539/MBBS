---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 478
---
# Leukopoiesis

**Leukopoiesis** is the process of development, formation, and maturation of white blood cells (leukocytes) in the body. 

#### **Overview of Leukocyte Development**
All blood cells originate from the **pluripotent hematopoietic stem cell (PHSC)** in the bone marrow. The PHSC differentiates into committed stem cells, which branch into two primary lineages:
1. **Myeloid stem cells**: Give rise to the trilineage stem cells, which include the **Colony Forming Unit-GM (CFU-GM)**. The CFU-GM is specifically responsible for generating granulocytes and [[monocytes]].
2. **Lymphoid stem cells**: Give rise to the different types of [[lymphocytes]].

*Development Timeline:* 
* The marrow phase (development within the bone marrow) takes approximately **6 to 10 days**.
* Mature cells then enter the peripheral blood circulation, where they spend **6 to 8 hours** before migrating into tissues to perform their defensive functions.

> [!warning] Diagram Alert
> Flowchart showing the lineages and stages of Leukopoiesis from the Pluripotent Hematopoietic Stem Cell down to mature leukocytes

---

#### **Stages of Granulopoiesis**
The development of granulocytes (neutrophils, eosinophils, and basophils) follows a distinct maturation pathway from the CFU-GM progenitor. 

*Mnemonic to remember the stages of Granulopoiesis:* 
***My** **Pro**fessor **My**stified **Meta** and **Band** **Mature**ly*
(*Myeloblast → Promyelocyte → Myelocyte → Metamyelocyte → Band form → Mature cell*)

1. **Myeloblast**: The earliest recognizable precursor in the granulocyte series.
2. **Promyelocyte**: The cell grows in size, and primary (azurophilic) granules begin to appear.
3. **Myelocyte**: At this stage, specific/secondary granules appear, allowing the cell to be identified as a future neutrophil, eosinophil, or basophil. This is the last stage capable of mitotic division.
4. **Metamyelocyte**: The cells are now nondividing (no mitosis). They have a diameter of 12–18 μm and contain mixed granule populations.
5. **Band form** (Juvenile): The nucleus becomes indented or horseshoe-shaped. This is typically recognized as a **juvenile neutrophil**.
6. **Mature Granulocyte**: The nucleus segments into distinct lobes, forming a mature **segmented neutrophil**, **eosinophil**, or **basophil**.

---

#### **Stages of Monopoiesis**
Monocytes also derive from the CFU-GM progenitor but follow a separate maturation branch:
1. **Monoblast**
2. **Promonocyte**
3. **Monocyte**: Mature monocytes circulate in the blood and eventually enter tissues, where they differentiate into highly phagocytic **[[tissue macrophages]]** (part of the [[mononuclear phagocyte system]]).

---

#### **Stages of Lymphopoiesis**
Lymphocytes develop from the lymphoid stem cell lineage:
1. **Lymphoblast**
2. **Lymphocyte**: Mature cells differentiate into functionally distinct subsets (B cells, T cells, and NK cells) involved in adaptive and innate immunity.

---

#### **Regulation of Leukopoiesis**
The production of leukocytes is tightly controlled by a variety of [[Cytokines|cytokines]], primarily **colony-stimulating factors (CSFs)**, **[[interleukins]] (ILs)**, and **tumor necrosis factors (TNFs)**. 

These [[hemopoietic growth factors]] (HGFs) are secreted by various sources, including [[T lymphocytes]], monocytes, [[Scleroderma|fibroblasts]], [[Mechanisms maintining Fluidity of Blood|endothelial cells]], the liver, and the kidney.

**Table: Key Regulators of Leukopoiesis**

| Growth Factor / Cytokine | Function & Target Cell | Clinical / Drug Form |
| :--- | :--- | :--- |
| **Granulocyte colony-stimulating factor (G-CSF)** | Stimulates the development of [[Leukocyte Classification#Neutrophils\|neutrophils]]. | **[[Filgrastim]]** |
| **Granulocyte-macrophage colony-stimulating factor (GM-CSF)** | Stimulates the development of both granulocytes and monocytes. | **[[Sargramostim]]** |
| **Interleukin-5 (IL-5)** | Essential for the development of [[Neutrophil Structure and Function\|eosinophils]]. | - |
| **Interleukin-3 (IL-3)** & **[[Interleukins\|Interleukin-4]] (IL-4)** | Essential for the development of [[basophils]]. | - |

---

#### **Applied Physiology**
* **[[Leukemia]]**: A malignant neoplasia of hemopoietic cells characterized by the abnormal and uncontrolled proliferation of leukocyte precursors (e.g., myeloblasts or lymphoblasts). It results in the release of large numbers of immature, non-functional [[Functions of Blood|leukocytes]] into the peripheral blood, heavily infiltrating the bone marrow and suppressing normal hematopoiesis.
* **Clinical use of Cytokines**: Recombinant growth factors like **Filgrastim** and **Sargramostim** are utilized in medical practice to boost white blood cell production in patients experiencing profound [[leukopenia]] or [[agranulocytosis]] (e.g., following chemotherapy or bone marrow transplantation).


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
