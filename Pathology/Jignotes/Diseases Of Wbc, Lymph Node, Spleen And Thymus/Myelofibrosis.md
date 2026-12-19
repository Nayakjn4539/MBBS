---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 468
---

# Myelofibrosis

### Primary Myelofibrosis (PMF)

[[Primary myelofibrosis]] is a chronic myeloproliferative neoplasm characterized by the predominant proliferation of megakaryocytes and granulocytic cells in the bone marrow, accompanied by reactive bone marrow fibrosis. This progressive fibrosis ultimately replaces normal hematopoietic cells, leading to cytopenias and forcing blood cell production to shift outside the marrow, a process known as extramedullary hematopoiesis. 

#### Etiopathogenesis and Genetics
The exact etiology originates from a clonal genetic alteration in a multipotent hematopoietic stem cell. 
*   **Genetic Mutations:** Activating mutations in tyrosine kinases and related pathways are the primary drivers. 
    *   **JAK2 mutation** (specifically JAK2V617F) is observed in 50% to 60% of patients.
    *   **CALR mutation** (Calreticulin) is seen in 25% to 35% of cases.
    *   **MPL mutation** is present in 5% to 10% of cases.
*   **Mechanism of Fibrosis:** The marrow fibrosis is not inherently neoplastic; it is a *reactive* process. Dysplastic megakaryocytes produce fibrogenic cytokines, most notably **platelet-derived growth factor (PDGF)** and transforming growth factor-beta (TGF-beta). These factors stimulate non-neoplastic [[Scleroderma|fibroblasts]] to secrete large amounts of collagen and reticulin, leading to marrow fibrosis.

#### Clinical Features
*   **Age and Presentation:** It primarily affects the elderly, usually presenting in patients above 60 years of age. Approximately 25% of cases are asymptomatic at the time of diagnosis.
*   **Symptoms of [[Definition and Classification of Anemia|Anemia]]:** Patients commonly develop progressive anemia, resulting in fatigue, weakness, and pallor.
*   **Organomegaly:** Extensive extramedullary hematopoiesis leads to massive **splenomegaly**, which can cause a dragging sensation or acute pain in the left upper quadrant (due to splenic infarction). **Hepatomegaly** is also frequently observed.

#### Laboratory Investigations
**1. Peripheral Blood Smear**
> [!warning] Diagram Alert
> Peripheral blood smear showing tear drop cells (dacryocytes) and a leukoerythroblastic picture characteristic of myelofibrosis
*   **Red Blood Cells (RBCs):** Moderate to severe [[normochromic normocytic anemia]] is typically seen. The hallmark finding is the presence of **tear drop red cells** (**dacryocytes**), which occur as RBCs are physically damaged and squeezed while exiting the fibrotic marrow. 
*   **Leukoerythroblastosis:** The smear classically shows a leukoerythroblastic picture, meaning both immature granulocytic cells and nucleated red blood cells are circulating in the peripheral blood.
*   **White Blood Cells & Platelets:** The total leukocyte count and platelet count can be variable—often normal or elevated in the early stages, but progressively decreasing ([[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]]) as the disease advances.
*   **Cytochemistry:** The leukocyte alkaline phosphatase (LAP) score is characteristically increased, which helps differentiate it from Chronic Myeloid Leukemia (CML).

**2. Bone Marrow Examination**
*   **Bone Marrow Aspiration:** Frequently results in a **"dry tap"** (failure to aspirate marrow fluid) due to the dense network of reticulin fibers and collagen fibers.
*   **Bone Marrow Trephine Biopsy:** This is the definitive diagnostic test. The biopsy findings depend on the disease stage:

| Disease Stage | Key Bone Marrow Biopsy Findings |
| :--- | :--- |
| **Prefibrotic Stage** | Hypercellular marrow with minimal to no reticulin fibrosis; atypical megakaryocytic hyperplasia with large, dysplastic megakaryocytes in clusters. |
| **Fibrotic Stage** | Hypocellular marrow heavily distorted by reticulin fibrosis and collagen fibrosis; marked reduction in normal hematopoietic precursors. |

*Note: A reticulin stain (a silver impregnation technique) is routinely used on the biopsy to visualize and grade the extent of the reticulin fiber network.*

#### Diagnostic Criteria (WHO)
To diagnose primary myelofibrosis, specific criteria must be met:
**Major Criteria:**
1. Atypical megakaryocytic hyperplasia accompanied by reticulin fibrosis or collagen fibrosis.
2. Exclusion of other myeloproliferative neoplasms (like CML, Polycythemia Vera, Essential Thrombocythemia).
3. Presence of a clonal marker (e.g., JAK2 mutation, CALR mutation, or MPL mutation).

**Minor Criteria:**
1. Leukoerythroblastosis.
2. Elevated serum [[lactate dehydrogenase]] (LDH).
3. Anemia.
4. Palpable splenomegaly.

#### Mnemonic for Primary Myelofibrosis
Remember the word **TEAR** to recall the classic features:
*   **T** - **Tear drop red cells** (dacryocytes) seen on peripheral smear.
*   **E** - **Extramedullary hematopoiesis** leading to massive splenomegaly.
*   **A** - **Anemia** (progressive and severe).
*   **R** - **Reticulin fibrosis** in the bone marrow (causing a dry tap).

#### Course, Prognosis, and Treatment
*   **Prognosis:** The disease has a variable course but generally carries a poor prognosis, with a median survival of 3 to 5 years.
*   **Complications:** Patients often succumb to intercurrent infections, thrombotic episodes, or bleeding complications. There is a high risk (5% to 20%) of transformation into highly aggressive **[[acute myeloid leukemia]]** (AML). 
*   **Treatment:** 
    *   **JAK2 inhibitors** (e.g., Ruxolitinib) are approved and effective for reducing splenomegaly and relieving constitutional symptoms.
    *   **[[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]]** (HSCT) remains the only potential curative option, primarily reserved for younger, medically fit patients.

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
