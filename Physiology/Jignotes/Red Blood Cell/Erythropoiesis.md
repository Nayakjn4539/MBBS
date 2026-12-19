---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 421
---

# Erythropoiesis

**Erythropoiesis** is the specific physiological process of the formation, development, and maturation of red blood cells ([[Red Cells|erythrocytes]]). It is a critical component of overall hemopoiesis designed to maintain the body's oxygen-carrying capacity.

> [!warning] Diagram Alert
> graph showing the sites of hemopoiesis during intrauterine and postnatal life

#### **Sites and Stages of Erythropoiesis (Developmental)**
The location of erythropoiesis shifts depending on the developmental stage of the organism. During fetal development, it occurs in three distinct stages:

| **Stage** | **Timeframe** | **Primary Site of Erythropoiesis** |
| :--- | :--- | :--- |
| **Mesoblastic Stage** | Early embryonic life | Mesoderm of the yolk sac |
| **Hepatic Stage** | Second trimester (peaks at 5th month) | Liver (primary) and [[spleen]] |
| **Medullary Stage** | Late third trimester and throughout postnatal life | Red bone marrow |

*Note: After birth, extramedullary erythropoiesis (outside the bone marrow) is completely abnormal and indicates a pathological state.*

#### **General Cellular Changes During Erythropoiesis**
As a cell matures from a stem cell into a mature [[Hemoglobin|erythrocyte]], several defining morphological changes occur:
*   **Cell Size:** Progressively reduces.
*   **Nucleus:** The size of the nucleus and the number of nucleoli decrease. The chromatin material condenses, becomes pyknotic, and the nucleus is ultimately extruded.
*   **Cytoplasm and Staining:** The staining reaction of the cytoplasm shifts from deep basophilic $\rightarrow$ polychromatophilic (mixed) $\rightarrow$ acidophilic. This shift correlates with the accumulation of hemoglobin and the loss of RNA/organelles.

---

#### **Cellular Stages of Erythropoiesis**

The development of mature red blood cells follows a specific lineage from stem cells down to mature cells.

> [!warning] Diagram Alert
> flowchart showing the sequence of cellular stages in erythropoiesis from stem cell to mature erythrocyte

**1. Pluripotent Hemopoietic Stem Cell (PHSC)**
The ultimate source of all blood cells, residing in the bone marrow.

**2. Progenitor cells (Committed Stem Cells)**
*   **BFU-E (Burst-forming unit-erythrocyte)**: The earliest committed progenitor cell.
*   **CFU-E (Colony-forming unit-erythrocyte)**: Develops from BFU-E and has the highest concentration of [[erythropoietin]] receptors.

**3. Precursor cells and Maturation Stages**
*   **Proerythroblast**: The first morphologically identifiable red cell precursor. Hemoglobin synthesis begins here. 
*   **Basophilic erythroblast (Early normoblast)**: The cytoplasm stains deeply basophilic due to high RNA content and polyribosomes.
*   **Polychromatophilic erythroblast (Intermediate normoblast)**: Hemoglobin first visibly appears, causing the cytoplasm to take on a mixed basic and acidic (polychromatophilic) stain. 
*   **Orthochromatic erythroblast (Late normoblast)**: Hemoglobin accumulation is completed. The nucleus becomes dense (pyknotic) and is finally extruded from the cell.
*   **Reticulocyte**: An immature, non-nucleated red blood cell. It still contains basophilic remnants of RNA, Golgi, and mitochondria (giving a reticular appearance on supravital stain). It passes from the bone marrow into the blood capillaries by squeezing through pores, a process called **diapedesis**.
*   **Erythrocyte**: The mature, anuclear, biconcave cell packed with hemoglobin. The endoplasmic reticulum and all residual organelles are completely reabsorbed.

> **ðŸ’¡ Mnemonic to remember the precursor stages:**
> "**P**lease **B**ring **P**ancake **O**rders **R**ight **E**veryday!"
> **P**roerythroblast $\rightarrow$ **B**asophilic erythroblast $\rightarrow$ **P**olychromatophilic erythroblast $\rightarrow$ **O**rthochromatic erythroblast $\rightarrow$ **R**eticulocyte $\rightarrow$ **E**rythrocyte.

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
