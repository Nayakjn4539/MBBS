---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 497
---

# Pure Red cell Aplasia

### Definition and Hematological Profile

Pure red cell aplasia (PRCA) is a rare bone marrow failure syndrome characterized by a selective and severe reduction in red blood cell precursors in the bone marrow, leading to an isolated deficiency of circulating red blood cells. 

Because the defect is restricted to the erythroid lineage, other hematological cell lines remain unaffected. It is classically associated with the following [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]] findings:

| Hematological Parameter | Laboratory Finding |
| :--- | :--- |
| **[[Hemoglobin]] (Hb)** | Decreased (Anemia) |
| **Reticulocyte count** | Decreased (indicating failure of RBC production) |
| **Platelet count** | Normal |
| **White blood cell count** | Normal |
| **Mean corpuscular volume (MCV)** | Can present as a non-megaloblastic macrocytic anemia |

> [!warning] Diagram Alert
> Flowchart depicting the classification of Pure Red Cell Aplasia into inherited and acquired causes with corresponding laboratory findings

### Etiological Classification

The causes of pure red cell aplasia are broadly categorized into inherited (congenital) and acquired types.

#### 1. Inherited (Congenital) Causes
*   **Diamond-Blackfan syndrome** (Diamond-Blackfan anemia): A rare congenital disorder characterized by a primary defect in [[erythropoiesis]] and associated with physical anomalies.

#### 2. Acquired Causes
Acquired PRCA is more commonly encountered in clinical practice and is frequently secondary to viral infections, autoimmune conditions, or underlying hematological malignancies. The primary acquired causes include:
*   **Viral Infections:** Parvovirus B19 infection (this virus directly targets and destroys erythroid progenitor cells in the marrow).
*   **[[Thymoma]]:** A neoplasm of the thymus gland strongly associated with autoimmune-mediated destruction of erythroid precursors.
*   **Lymphoproliferative disorders:** 
    *   **[[Chronic lymphocytic leukemia]] (CLL)**.
    *   **[[Large granular lymphocytic leukemia]] (LGL)**.

*Mnemonic to remember the common acquired causes of PRCA:*
Remember that PRCA patients need a **"PT CL"** (Physical Therapy Clinic) to recover:
*   **P** - **Parvovirus B19 infection**
*   **T** - **Thymoma**
*   **C** - **Chronic lymphocytic leukemia**
*   **L** - **Large granular lymphocytic leukemia**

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
