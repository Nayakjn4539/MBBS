---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 729
---

# Renal Papillary Adenoma

*Please note: While the provided texts define a renal adenoma as a benign epithelial neoplasm arising from renal tubular cells, detailed specific morphological and clinical features of Renal Papillary Adenoma are supplemented here with independent medical knowledge to provide a comprehensive and exam-ready response. You may want to independently verify this outside information.*

#### Definition and Overview
*   A **Renal Papillary Adenoma** is a common, small, and asymptomatic benign epithelial neoplasm that arises from the renal tubular cells.
*   It is the most common benign tumor of the kidney and is frequently found incidentally during autopsies or abdominal imaging for unrelated reasons.
*   By definition, these tumors form tightly clustered glands or intricate papillary structures.

#### Etiology and Pathogenesis
*   **Cell of Origin:** Arises from the epithelium of the renal tubules, specifically the [[distal convoluted tubule]] or cortical collecting ducts.
*   **Genetics:** Often shares genetic abnormalities with Papillary Renal Cell Carcinoma (Papillary RCC). The most common shared mutations are **trisomy 7** and **trisomy 17**, as well as the loss of the Y chromosome in males. This genetic overlap strongly suggests that Renal Papillary Adenoma serves as a precursor lesion to Papillary RCC.

#### Clinical Features
*   **Asymptomatic Nature:** Overwhelmingly discovered incidentally. 
*   Unlike malignant tumors, it does not cause [[hematuria]], flank pain, or a palpable abdominal mass.
*   **Prognosis:** Excellent. These are entirely benign and do not possess the capacity to metastasize.

#### Morphology
**Gross Features:**
*   **Size:** Historically and practically defined by size. They are classically **less than 0.5 cm** in diameter (Note: some modern classifications have adjusted this size cut-off to 1.5 cm, but the classic 0.5 cm distinction remains highly tested in exams).
*   **Location:** Unvaryingly located within the renal cortex.
*   **Appearance:** Small, well-circumscribed, pale yellow-to-grey discrete nodules. 

**Microscopic Features:**
*   **Architecture:** Characterized by complex, branching papillary structures or tightly clustered tubular structures.
*   **Cytology:** The papillae are lined by a single layer of bland cuboidal or low columnar cells.
*   **Nuclei:** Small, regular, and central, completely lacking prominent nucleoli.
*   **Cytoplasm:** Scant, usually pale or slightly eosinophilic.
*   **Absence of Malignancy:** True adenomas display no nuclear atypia, lack frequent mitoses, have no areas of necrosis, and do not invade surrounding renal parenchyma or [[blood vessels]].
*   **Psammoma bodies** (calcified concentric concretions) are frequently present within the papillae.

> [!warning] Diagram Alert
> flowchart showing the size-based diagnostic algorithm distinguishing between a benign Renal Papillary Adenoma and Papillary Renal Cell Carcinoma

#### Differential Diagnosis
The most critical diagnostic challenge is differentiating a benign adenoma from **Papillary Renal Cell Carcinoma**. Because the cytology and genetics of a Renal Papillary Adenoma can be essentially identical to a low-grade Papillary RCC, the distinction relies fundamentally on **tumor size**.

| Feature | Renal Papillary Adenoma | Papillary Renal Cell Carcinoma |
| :--- | :--- | :--- |
| **Size Cut-off** | Less than 0.5 cm (or < 1.5 cm per newer criteria) | Greater than 0.5 cm (or > 1.5 cm) |
| **Behavior** | Benign neoplasm | Malignant neoplasm |
| **Nuclear Atypia** | Strictly absent | Variable (often present in higher grades) |
| **Clinical Presentation**| Incidental finding | May be symptomatic (e.g., gross hematuria) |

#### Mnemonic for Renal Papillary Adenoma
To easily remember the defining features, use the mnemonic **PAD**:
*   **P**apillary architecture & Pale yellow nodules
*   **A**symptomatic & Atypia is absent
*   **D**istal tubule origin & Dimensions are extremely small (< 0.5 cm)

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
