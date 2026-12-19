---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 486
---
# Leukemia

### Definition and General Concept
Leukemia is defined as a malignant neoplasia of hemopoietic cells characterized by the abnormal proliferation of leucocytes and their precursors. 

**Key Pathophysiological Features:**
*   **Appearance of Abnormal Cells:** Immature and abnormal cells spill over into the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]].
*   **Tissue Infiltration:** There is increased infiltration of the bone marrow and other peripheral tissues by proliferating leukemic cells.
*   **Extreme Leucocytosis:** The total leucocyte count (TLC) is typically very high. 
    *   *Exception:* In the **subleukemic leukemia** or **aleukemic leukemia** forms, the total leucocyte count may not be significantly elevated.
*   **Lineage Involvement:** The proliferation primarily involves the leucocytic series, but occasionally erythroid precursors or megakaryocytes may also be involved.

---

### Classification of Leukemia
Leukemias are broadly classified into two main categories based on the cell lineage affected, which are further subclassified based on the disease course (acute vs. chronic) and the predominant age group affected.

| Leukemia Type | Full Name | Primary Age Group | Key Characteristic Cells |
| :--- | :--- | :--- | :--- |
| **ALL** | [[Acute Lymphoblastic Leukemia]] | Children | Lymphoblasts |
| **AML** | Acute Myeloblastic Leukemia | Young Adults | Myeloblasts |
| **CML** | [[Chronic Myeloid Leukemia]] | Adults | Myelocytes & Metamyelocytes |
| **CLL** | [[Chronic Lymphocytic Leukemia]] | Elderly | Small [[Lymphocytes]] |

> **Mnemonic for Age Progression of Leukemias:**
> **ALL** **A**ging **M**akes **C**ells **C**ease
> * **ALL** = Children
> * **A**ML = Young Adults
> * **M**akes (**C**ML) = Adults
> * **C**ease (**C**LL) = Elderly

---

### Detailed Clinical & Hematological Profiles

#### 1. Acute Lymphoblastic Leukemia (ALL)
*   **Demographics:** Primarily a disease of children (constituting 80% of childhood acute leukemias) and young adults. It rarely occurs in older adults.
*   **Clinical Presentation:** 
    *   Symptoms of [[Definition and Classification of Anemia|anemia]] and hemorrhage.
    *   Infective lesions of the mouth and pharynx.
    *   Systemic symptoms: Fever, prostration, headache, and malaise.
*   **Physical Signs:** Generalized lymphadenopathy, splenomegaly, and [[Chronic Liver Disease|hepatomegaly]] (caused by the heavy infiltration of organs by leukemic cells).
*   **Blood Picture:** 
    *   Marked anemia and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
    *   Moderate to marked increase in white blood cells.
    *   The vast majority of these white cells are lymphoblasts.
    *   > [!warning] Diagram Alert
> Peripheral blood film picture of Acute Lymphoblastic Leukemia showing numerous lymphoblasts

#### 2. Acute Myeloblastic Leukemia (AML)
*   **Demographics:** Primarily affects young adults.
*   **Blood Picture:** Dominated by the presence of many myeloblasts in the peripheral smear.
    *   > [!warning] Diagram Alert
> Peripheral blood film picture of Acute Myeloblastic Leukemia highlighting the presence of myeloblasts

#### 3. Chronic Myeloid Leukemia (CML)
*   **Demographics:** Primarily a disease of adults.
*   **Clinical Presentation & Physical Signs:**
    *   **Splenomegaly** is the absolute outstanding physical sign.
    *   Hepatomegaly may be present.
    *   *Note:* Unlike ALL, [[lymph node]] enlargement is rare in CML.
*   **Blood Picture:** 
    *   Markedly elevated total leucocyte count, usually exceeding 100,000 cells/mm³ (one lakh cells per cubic mm) of blood.
    *   Smear shows a spectrum of myeloid cells, prominently featuring myelocytes and metamyelocytes.
    *   > [!warning] Diagram Alert
> Peripheral blood film picture of Chronic Myeloid Leukemia displaying numerous myelocytes and metamyelocytes

#### 4. Chronic Lymphocytic Leukemia (CLL)
*   **Demographics:** Primarily affects the elderly population.
*   **Blood Picture:** Characterized by the overwhelming presence of many small, mature-appearing lymphocytes in the peripheral blood film.
    *   > [!warning] Diagram Alert
> Peripheral blood film picture of Chronic Lymphocytic Leukemia illustrating an abundance of small lymphocytes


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
