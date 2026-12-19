---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 499
---


# Polycythemia (Erythrocytosis)

Polycythemia is defined as a neoplastic or reactive proliferation of blood elements resulting in an increase in the total red blood cell mass, which is usually reflected by an elevated hemoglobin concentration and packed cell volume (PCV/hematocrit) in the peripheral blood. 

> [!warning] Diagram Alert
> flowchart showing the classification of polycythemia into relative and absolute forms, further dividing absolute into primary (polycythemia vera) and secondary types

### Classification of Polycythemia

Polycythemia is broadly classified into relative and absolute forms based on the underlying pathophysiology. 

#### 1. Relative Polycythemia
In this condition, the absolute red cell mass remains completely normal, but there is a decrease in the plasma volume leading to hemoconcentration. 
*   **Causes:** This is characteristically seen in cases of severe dehydration (such as from inadequate fluid intake, severe vomiting, diarrhea, and excessive sweating) and extensive burns.
*   **Pathology:** The increase in hematocrit is an artifact of fluid loss rather than a true hematologic disorder.

#### 2. Absolute Polycythemia
This involves a true, measurable increase in the total red cell mass within the body. It is further divided into secondary and primary categories based on the levels of [[erythropoietin]] (EPO).

**A. Secondary Polycythemia**
This form is driven by an increased erythropoietin level, which stimulates the bone marrow to produce more erythrocytes. The marrow response is physiologically appropriate to the EPO stimulus.
*   **Hypoxia-driven (Appropriate):** Tissue hypoxia triggers renal EPO production. Seen in individuals living at high altitudes, chronic pulmonary diseases (like chronic obstructive pulmonary disease or COPD), cyanotic [[congenital heart disease]], and heavy smokers suffering from chronic [[carbon monoxide poisoning]]. 
*   **Pathologic EPO Production (Inappropriate):** Abnormal secretion of EPO or EPO-like substances by neoplasms or renal lesions. 

> **Mnemonic for EPO-Secreting Tumors:**
> **R**eally **H**uge **P**olycystic **C**ells **U**ndergo **H**yperplasia
> *   **R**enal cell carcinoma
> *   **H**epatocellular carcinoma
> *   **P**heochromocytoma
> *   **C**erebellar hemangioblastoma
> *   **U**terine leiomyoma
> *   **H**ydronephrosis / Polycystic kidney disease

**B. Primary Polycythemia ([[Polycythemia Vera]])**
Polycythemia vera (PV) is an acquired clonal myeloproliferative neoplasm originating from the malignant transformation of a pluripotent hematopoietic stem cell. 

*   **Molecular Pathogenesis:** The fundamental defect is a somatic mutation in the JAK2 gene (predominantly the JAK2 V617F mutation), which is present in over 90% of cases. Under normal conditions, the JAK2 tyrosine kinase requires the binding of erythropoietin to its receptor to activate downstream signaling. However, the mutated kinase becomes constitutively active, driving uninhibited cell proliferation even in the absence of growth factors. Because the red cell production is autonomous, feedback mechanisms strongly suppress endogenous EPO production, leading to low serum erythropoietin levels.
*   **Bone Marrow Pathology:** The disorder causes panmyelosis (trilineage hyperplasia), meaning there is a simultaneous uncontrolled production of red cells, granulocytes, and megakaryocytes. 

### Clinical Features of Polycythemia Vera
The clinical presentation is dominated by increased blood viscosity and hypermetabolism.
*   **Neurological symptoms:** Headache, dizziness, blurred vision, and tinnitus due to sluggish blood flow.
*   **Cutaneous findings:** Plethora (ruddy cyanosis of the face) and intense pruritus (itching), particularly after a hot bath, which is mediated by histamine release from the increased number of [[basophils]] and mast cells.
*   **Thrombosis and Hemorrhage:** Increased blood viscosity and abnormal platelet function predispose patients to severe vascular events, including [[Myocardial Infarction)|myocardial infarction]], stroke, and [[deep vein thrombosis]].
*   **Erythromelalgia:** A characteristic throbbing or burning sensation in the hands and feet caused by microvascular occlusions by platelets.
*   **Organomegaly:** Moderate to massive splenomegaly is extremely common due to congestion and progressive extramedullary hematopoiesis.

### Laboratory Diagnosis of Polycythemia Vera
A combination of hematological parameters, molecular testing, and bone marrow findings establishes the diagnosis.

*   **Peripheral Blood Smear:** 
    *   Markedly elevated hemoglobin concentration and hematocrit (e.g., >52% in males, >48% in females).
    *   [[Leukocytosis]] and thrombocytosis are frequent due to panmyelosis.
    *   Increased numbers of basophils and abnormally large platelets.
*   **Biochemical Findings:**
    *   Significantly decreased serum erythropoietin levels.
    *   Normal arterial oxygen saturation (pO2 of 75-100 mm Hg), which crucially helps to rule out secondary hypoxic polycythemia.
    *   Elevated leukocyte alkaline phosphatase (LAP) score, distinguishing PV from chronic myeloid leukemia (where LAP is low).
*   **Bone Marrow Examination:**
    *   **Aspiration:** Often hypercellular, demonstrating hyperplasia of the erythroid, myeloid, and megakaryocytic series. Iron stores are typically completely depleted due to massive consumption for red cell production.
    *   **Biopsy:** Shows varying degrees of reticulin fibrosis. In the late "spent phase" of the disease, the marrow becomes heavily fibrotic ([[myelofibrosis]]), leading to leukoerythroblastosis and the appearance of teardrop cells (dacryocytes) in the peripheral blood alongside massive splenomegaly.
*   **Molecular Testing:** Identification of the JAK2 mutation via PCR or [[fluorescence in situ hybridization]] (FISH) confirms the clonal nature of the disorder.

### Summary Table: Differential Diagnosis of Polycythemia

| Feature | Primary Polycythemia (PV) | Secondary Polycythemia | Relative Polycythemia |
| :--- | :--- | :--- | :--- |
| **Total Red Cell Mass** | Increased | Increased | Normal |
| **Plasma Volume** | Normal or slightly increased | Normal | Decreased |
| **Serum Erythropoietin** | Decreased | Increased | Normal |
| **Arterial O2 Saturation**| Normal | Often Decreased (if hypoxic) | Normal |
| **WBC & Platelet Counts**| Increased (Panmyelosis) | Normal | Normal |
| **Splenomegaly** | Present (Common) | Absent | Absent |
| **JAK2 Mutation** | Present (>95%) | Absent | Absent |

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
