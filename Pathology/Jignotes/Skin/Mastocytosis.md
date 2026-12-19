---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 922
---

# Mastocytosis

**Mastocytosis** is a rare neoplastic disorder characterized by the abnormal accumulation and proliferation of **mast cells** within various organs and tissues. In the context of dermatopathology, it is classified under **cellular migrant tumours** of the **skin**, grouped alongside other conditions that migrate to the skin such as **[[mycosis fungoides]]** and **[[Langerhans cell histiocytosis]]**.

#### Etiology and Molecular Pathology
The pathogenesis of this disease, particularly its systemic form, is heavily driven by specific genetic alterations:
*   **KIT Mutations**: Greater than 90% of cases of **systemic mastocytosis** are strongly associated with mutations in the **KIT tyrosine kinase gene**.
*   **Mechanism of Action**: This mutation leads to the constitutive activation of **KIT kinase**, which promotes the unchecked proliferation and survival of the neoplastic **mast cells**.

#### Clinical and Pathological Features
While it can primarily affect the **skin** (cutaneous mastocytosis), it frequently involves internal organs and the **bone marrow** (**systemic mastocytosis**). 
*   **Bone Marrow Involvement**: In **systemic mastocytosis**, the condition can be associated with secondary **[[myelofibrosis]]** (reactive fibrosis of the marrow space). 
*   **Immunohistochemistry**: The use of **[[immunohistochemistry]]** (IHC) is exceptionally helpful in diagnosing **systemic mastocytosis**, especially in cases where the **bone marrow lesions** are focal or isolated.

#### Histopathology and Special Stains
Standard Hematoxylin and Eosin (H&E) staining might not always perfectly highlight the granular nature of the cells, necessitating the use of specialized staining techniques.
*   **Toluidine Blue Stain**: This is the highly specific and preferred special stain for the demonstration and enumeration of **mast cells**.
*   Under **toluidine blue** staining, the granules of the **mast cells** are readily highlighted, making them easily identifiable in tissue sections like **skin biopsies** or **bone marrow biopsies**.

> [!warning] Diagram Alert
> Microscopic view of skin and bone marrow biopsy demonstrating metachromatic staining of mast cell granules using Toluidine blue stain

#### Table: Key Features of Mastocytosis

| Feature | Description |
| :--- | :--- |
| **Cell of Origin** | **Mast cells** |
| **Skin Classification** | **Cellular migrant tumour** |
| **Key Genetic Defect** | **KIT tyrosine kinase mutation** (>90% of cases) |
| **Diagnostic Special Stain** | **Toluidine blue stain** |
| **Associated Complications** | **Myelofibrosis** |

#### Mnemonic to Remember Mastocytosis Key Points
**"A MASTer keeps his KIT in a BLUE box"**
*   **MASTer** = **Mastocytosis**
*   **KIT** = **KIT mutation** (**Tyrosine kinase activation**)
*   **BLUE** = **Toluidine Blue stain** (used for highlighting **mast cells**)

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
