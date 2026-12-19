---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 471
---

# Essential Thrombocytosis

### Essential Thrombocytosis (Primary Thrombocythaemia)

**Essential thrombocytosis** (also known as **essential thrombocythaemia** or **primary thrombocythaemia**) is a clonal **myeloproliferative neoplasm** characterized by the marked proliferation of **megakaryocytes** in the **bone marrow**. This leads to a persistently elevated **platelet count** in the peripheral blood in the absence of any recognizable reactive stimulus. 

#### Pathophysiology and Genetics
*   **Clonal Disorder:** It arises from a multipotent **haematopoietic stem cell** leading to the overproduction of the megakaryocytic lineage.
*   **Genetic Mutations:** Approximately 50% of patients exhibit a mutation in the **JAK2 gene** (specifically the **JAK2 V617F mutation**). 

#### Clinical Features
*   **Age of Onset:** Most commonly occurs in the elderly population.
*   **Vascular Complications:** Patients typically manifest with a paradoxical combination of **bleeding tendencies** and/or **thromboses** (intravascular clotting).
*   **Organomegaly:** Mild to moderate **splenomegaly** is a characteristic clinical finding.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of essential thrombocytosis from jak2 mutation to megakaryocyte proliferation and resulting clinical features of thrombosis and haemorrhage

#### WHO Diagnostic Criteria
To formally diagnose **essential thrombocytosis**, all four of the following major criteria must generally be met:

| Criteria Number | Diagnostic Requirement |
| :--- | :--- |
| **Criterion 1** | **Platelet count** ≥ 450,000/mm³ (≥4.5 lac/µL). |
| **Criterion 2** | Presence of **JAK2 V617F mutation** or another clonal marker, OR no evidence of **reactive thrombocytosis**. |
| **Criterion 3** | Does not meet WHO criteria for other **myeloproliferative neoplasms** (such as Polycythaemia Vera, Primary Myelofibrosis, or Chronic Myeloid Leukaemia). |
| **Criterion 4** | **Bone marrow biopsy** showing marked **megakaryocyte proliferation** with large and mature morphology. |

#### Laboratory Findings
A comprehensive workup involving peripheral blood and bone marrow evaluates the extent of the disease.

*   **Peripheral Blood Smear:**
    *   **Platelets:** **Thrombocytosis** initially, though advanced cases may eventually show **[[Drug Induced Thrombocytopenia|thrombocytopenia]]**. **Giant platelet forms** are frequently observed.
    *   **Red Blood Cells (RBCs):** Mild **[[Definition and Classification of Anemia|anaemia]]** is usual (unless coexisting with features of Polycythaemia Vera). The smear often shows bizarre red cell shapes, **tear drop poikilocytes**, **nucleated red cells**, and **basophilic stippling**. 
    *   **White Blood Cells (WBCs):** **Leucocytosis** at presentation, but later there may be **leucopenia**. **Basophilia** and the presence of immature leucocytes (a **leucoerythroblastic reaction**) can be seen.
*   **Bone Marrow Examination:**
    *   **Aspiration:** Often unsuccessful, yielding a **dry tap** due to fibrosis.
    *   **Trephine Biopsy:** Shows focal areas of hypercellularity with an increased **reticulin network** and variable amounts of collagen. Notably, clusters of well-preserved **megakaryocytes** are seen.
*   **Tissue Biopsy:** **Extramedullary haematopoiesis** can sometimes be documented via a **[[liver biopsy]]** or **splenic aspiration**.

> [!warning] Diagram Alert
> microscopic drawing of peripheral blood smear showing thrombocytosis with giant platelets and tear drop cells next to a bone marrow trephine biopsy showing clustered megakaryocytes and increased reticulin

#### Differential Diagnosis: Primary vs. Secondary (Reactive) Thrombocytosis
It is crucial to differentiate primary essential thrombocythaemia from **secondary thrombocytosis** (reactive).

| Feature | Essential Thrombocytosis (Primary) | Reactive Thrombocytosis (Secondary) |
| :--- | :--- | :--- |
| **Aetiology** | Clonal stem cell disorder | Response to a known external stimulus |
| **Splenomegaly** | Commonly present | Usually absent |
| **Platelet Morphology** | Abnormal, including **giant platelet forms** | Usually normal |
| **JAK2 Mutation** | Positive in ~50% of cases | Negative |
| **Bone Marrow** | Hypercellular, clustered megakaryocytes, increased reticulin | Normal or reactive changes, no significant fibrosis |

*Mnemonic to remember causes of **Reactive Thrombocytosis**:* **CHIMPS**
*   **C** - **Chronic infection**
*   **H** - **[[Haemorrhage]]**
*   **I** - **Iron deficiency** (chronic)
*   **M** - **Malignancy**
*   **P** - **Post-splenectomy**
*   **S** - **Surgery** (Postoperative state)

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
