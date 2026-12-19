---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 498
---

# Myelophthisic Anemia

### Definition and Pathogenesis
**Myelophthisic anemia** (or **myelophthisis**) occurs when normal bone marrow is replaced by abnormal or space-occupying tissue. This abnormal infiltration disrupts normal hematopoiesis, leading to the premature release of immature blood cells into the circulation and a progressive reduction in normal blood cell production. 

### Etiology
The displacement of hematopoietic tissue can be caused by various space-occupying lesions, including:
*   **Metastatic cancer** (frequently carcinomas of the lung, breast, or prostate that metastasize to the marrow).
*   **Hematological malignancies** such as [[leukemia]], [[lymphoma]], and [[multiple myeloma]].
*   **Granulomatous diseases**, such as disseminated [[tuberculosis]].
*   **[[Myelofibrosis]]** (fibrotic replacement of the marrow).

### Laboratory Findings
The diagnosis is largely suggested by characteristic changes in the [[Myelophthisic Anemia#Peripheral Blood Smear|peripheral blood smear]] and confirmed by bone marrow examination.

#### Complete Blood Count (CBC)
*   **[[Definition and Classification of Anemia|Anemia]]**: Typically normocytic normochromic anemia.
*   **Platelets**: Thrombocytopenia is usually present. 
*   **White Blood Cells**: The leukocyte count may be increased with a slight **shift-to-left** of myeloid cells, though overall pancytopenia can also be observed depending on the extent of marrow replacement.

#### Peripheral Blood Smear
*   **Leukoerythroblastic reaction**: This is the hallmark feature, characterized by the simultaneous presence of immature myeloid cells (e.g., myelocytes, metamyelocytes) and nucleated red blood cells (normoblasts) in the peripheral blood.
*   **Red Cell Morphology**: 
    *   **Teardrop cells** (also known as **dacryocytes**) are characteristically seen.
    *   Presence of **fragmented red cells**.
    *   **Basophilic stippling**.

> [!warning] Diagram Alert
> peripheral blood smear showing tear drop cells, nucleated red blood cells, and immature myeloid cells characteristic of a leukoerythroblastic reaction

#### Bone Marrow Examination
*   **Bone marrow aspiration**: Frequently results in a **dry tap** (failure to aspirate marrow fluid) due to the packing of the marrow space by abnormal cells or fibrosis.
*   **Bone marrow biopsy**: The procedure of choice (investigation of choice) to definitively diagnose the underlying cause, as it allows for the histological evaluation of the marrow architecture and identification of the infiltrating cells (e.g., metastatic tumor cells, granulomas, or fibrosis).

### Treatment
The management of myelophthisic anemia is not primarily hematological; instead, treatment consists of identifying and reversing or managing the underlying pathologic process (e.g., initiating [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] for metastatic cancer or anti-tubercular therapy for tuberculosis).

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
