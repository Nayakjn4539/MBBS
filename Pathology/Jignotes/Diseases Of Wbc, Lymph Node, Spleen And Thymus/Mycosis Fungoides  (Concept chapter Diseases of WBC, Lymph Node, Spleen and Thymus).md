---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 458
---

# Mycosis Fungoides  (Concept chapter Diseases of WBC, Lymph Node, Spleen and Thymus)


[[Mycosis fungoides]] is the most common form of cutaneous T-cell lymphoma (CTCL). It is a mature T-cell neoplasm characterized by the primary neoplastic proliferation of mature CD4+ T cells that have a specific predilection to home to the skin. Despite its name, it is not a fungal infection but a malignant lymphoproliferative disorder. 

### Epidemiology and Target Population
*   **Age:** Primarily affects adults and the elderly (most commonly in the 5th to 7th decades of life).
*   **Origin:** The tumor cells are derived from peripheral post-thymic T cells (specifically T-helper cells).

---

### Clinical Progression and Stages
The disease characteristically remains limited to the skin for prolonged periods before eventually progressing to systemic involvement. It typically evolves through three distinct clinical and pathological stages:

| Stage | Alternate Name | Clinical Presentation |
| :--- | :--- | :--- |
| **Stage 1** | **Patch stage (Premycotic stage)** | Presents as erythematous, red-brown, scaly, and highly pruritic macules or patches. Clinically, these lesions frequently mimic benign inflammatory dermatoses like [[Acute Eczematous Dermatitis\|eczema]] or [[psoriasis]]. |
| **Stage 2** | **Plaque stage (Infiltrative stage)** | Develops into slightly elevated, firm, bluish-red plaques as the dermal infiltration of neoplastic cells becomes more dense. |
| **Stage 3** | **Tumor stage (Fungoid stage)** | Characterized by the formation of large, irregular, red-brown nodules or tumor masses. These masses frequently undergo ulceration. In advanced disease, cells may disseminate to [[lymph nodes]] and visceral organs. |

---

### Microscopic and Histopathological Features
The diagnosis of Mycosis fungoides relies heavily on identifying specific cellular morphology and infiltration patterns in a skin biopsy.

*   **Epidermotropism:** There is a marked tendency for the neoplastic T cells to infiltrate the [[epidermis]] and upper dermis.
*   **Cellular Morphology:** The neoplastic lymphocytes are characterized by markedly irregular nuclear outlines. They possess a distinctive **cerebriform nucleus**, which displays deep, complex infoldings of the nuclear membrane (resembling the surface of the brain). 
*   **Pautrier microabscesses:** A highly characteristic, pathognomonic feature where small, localized clusters or aggregates of the neoplastic T cells form within the epidermis. 

> [!warning] Diagram Alert
> Microscopic section of skin showing epidermotropism of lymphocytes with cerebriform nuclei forming Pautrier microabscesses in the epidermis

---

### Immunophenotype
The neoplastic cells of Mycosis fungoides exhibit a mature T-helper cell profile. Flow cytometry and immunohistochemistry will typically demonstrate:
*   **Positive Markers:** 
    *   Pan-T-cell markers: **CD2**, **CD3**, and **CD5**
    *   T-helper cell marker: **CD4**
*   **Negative Markers:** Lacks expression of CD8 (usually) and lacks B-cell markers (e.g., CD19, CD20).
*   **Terminal deoxynucleotidyl transferase (TdT):** Negative (confirming these are mature, not precursor, T cells).

---

### Sézary Syndrome (Leukemic Phase)
[[Sézary syndrome]] is the aggressive, leukemic variant or systemic dissemination phase of Mycosis fungoides. 

*   **Pathogenesis:** It occurs when the neoplastic CD4+ T cells spread from the skin to involve the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]].
*   **Clinical Presentation:** Patients present with a generalized, intensely pruritic, exfoliative skin rash known as **[[erythroderma]]**, along with generalized lymphadenopathy.
*   **Peripheral Blood Smear:** Examination reveals characteristic **Sézary cells**. These are atypical mononuclear cells/lymphocytes featuring the same prominent cerebriform nuclei seen in the tissue lesions of Mycosis fungoides.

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
