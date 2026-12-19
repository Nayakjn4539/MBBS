---
status: pending
tags: []
subject: Physiology
topic: Bone Marrow And Hemopoiesis
up: 411
---

# Sites and Stages of Hemopoiesis

### Definition and Overview of Hemopoiesis
*   Hemopoiesis (or hematopoiesis) is the process of formation, development, multiplication, and maturation of blood cells.
*   The hematopoietic microenvironment changes depending on the stage of life, shifting from embryonic structures to the liver and ultimately settling in the bone marrow. 
*   In the adult, all continuous replacement of destroyed blood cells is an essential part of the [[Functional Organization Of The Human Body And Control Of Internal Environment\|homeostasis]] of [[Blood Volume Measurement|blood volume]] and composition.

### Stages of Hemopoiesis
> [!warning] Diagram Alert
> timeline showing the overlap of mesoblastic hepatic and medullary stages of hemopoiesis across gestation and birth

#### 1. Mesoblastic Stage
*   **Timeframe:** Begins in the embryonic stage of intrauterine life (around the 3rd week of gestation).
*   **Site:** Primarily occurs in the mesoderm of the yolk sac and non-yolk sac regions.
*   **Characteristics:** This is the initial stage of blood cell formation required to support the rapid early growth of the embryo.

#### 2. Hepatic Stage
*   **Timeframe:** Starts as early as the 5th week of gestation, reaches its peak during the 5th month, and ceases at birth.
*   **Sites:** The liver is the primary organ, with the [[spleen]] playing a secondary, minor role.
*   **Characteristics:**
    *   During the second trimester, hemopoiesis predominantly takes place in the liver and spleen.
    *   The degree of hemopoiesis in the spleen is significantly less than that in the liver.

#### 3. Medullary Stage
*   **Timeframe:** Marrow cavities appear in the bones around the 5th month of fetal life; hemopoiesis becomes highly effective towards the end of the third trimester and continues exclusively here throughout postnatal life.
*   **Site:** Red bone marrow.
*   **Characteristics:**
    *   Formation of blood cells within the bone marrow is termed medullary hemopoiesis.
    *   In the initial transition phase, the bone marrow is exclusively responsible for granulocytic proliferation and megakaryocytic proliferation, while [[erythropoiesis]] still temporarily continues in the liver.
    *   After birth, hemopoiesis stops completely in the liver and spleen and becomes strictly confined to the bone marrow.

### Sites of Hemopoiesis Across the Lifespan

| Stage of Life | Primary Sites of Hemopoiesis |
| :--- | :--- |
| **Early Embryo (0-2 months)** | Yolk sac (Mesoblastic stage) |
| **Fetus (2-7 months)** | Liver (major) and Spleen (minor) (Hepatic stage) |
| **Late Fetus (5-9 months)** | Bone marrow begins functioning |
| **Infants and Children** | Red bone marrow of practically all bones (both long and flat) |
| **Adults (20-30 years & beyond)** | Red bone marrow restricted to membranous bones / flat bones (e.g., sternum, ribs, vertebrae, skull, pelvic bones, and ends of humerus and femur) |

*Mnemonic to remember the chronological sites of hemopoiesis:*
**Y**oung **L**ivers **S**ynthesize **B**lood
*   **Y**olk sac
*   **L**iver
*   **S**pleen
*   **B**one marrow

### Extramedullary Hemopoiesis vs. Medullary Hemopoiesis
*   **Medullary Hemopoiesis:** Normal blood cell production occurring inside the marrow cavity of bones. After birth, all physiological hemopoiesis is medullary.
*   **Extramedullary Hemopoiesis:** Production of blood cells outside the bone marrow (e.g., in the liver or spleen).
    *   *Physiological:* Normal during the hepatic stage of fetal development.
    *   *Pathological:* Extramedullary hemopoiesis occurring *after birth* is always considered abnormal. It typically occurs when the bone marrow is destroyed, fibrosed (e.g., [[myelofibrosis]]), or failing to meet excessive body demands for blood cells (e.g., severe hemolytic anemia).

### Changes in Bone Marrow with Age
*   **Red Marrow:** Active, highly cellular hematopoietic tissue. It is red in color due to rich blood supply and is present in almost all bones at birth.
*   **Yellow Marrow:** Inactive tissue. With advancing age, red marrow is progressively replaced by adipocytes (fat cells) and becomes yellow.
*   **Clinical Maturation:** By the third decade of life (20-30 years), the active marrow in the shafts of long bones ceases blood cell production. Active hemopoiesis remains limited only to the axial skeleton and the proximal ends of the humerus and femur.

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
