---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 446
---

# Precursor B cell Neoplasms

### Precursor B-Cell Neoplasms

**Precursor B-cell neoplasms** are a group of malignancies composed of immature B cells, referred to as lymphoblasts. The most common and clinically significant entity in this category is **B-cell acute lymphoblastic leukaemia/lymphoma (B-ALL)**.

*   It accounts for about 85% of all cases of Acute Lymphoblastic Leukaemia (ALL).
*   It typically manifests as a childhood acute leukaemia, although it can occasionally present as a solid lymphomatous mass.

---

### Aetiopathogenesis and Genetics

The development of B-ALL is driven by genetic alterations that promote uncontrolled cell growth and block normal differentiation.

*   **Genetic Mutations:** Often involves loss-of-function mutations in genes encoding essential transcription factors for B-cell development, such as **PAX5**, **E2A**, and **RUNX1**.
*   **Chromosomal Abnormalities:** Approximately 90% of ALLs have numerical or structural chromosomal changes.
    *   **Numerical Changes:** **Hyperdiploidy** (>50 chromosomes) or **hypodiploidy**.
    *   **Structural Translocations:**
        *   **t(12;21) (ETV6-RUNX1):** Associated with a good prognosis; more commonly seen in children.
        *   **t(9;22) (BCR-ABL1):** Known as the **Philadelphia chromosome**; associated with a poor prognosis and more commonly seen in adults.
        *   **t(v;11q23.3) (KMT2A rearranged):** Associated with poor prognosis.

---

### Clinical Features

The clinical presentation is largely determined by the replacement of normal bone marrow by leukaemic blasts and the infiltration of extramedullary sites.

*   **Age of Onset:** Most commonly affects children (peak incidence around 3–4 years of age).
*   **Bone Marrow Failure:** Suppression of normal haematopoiesis leads to:
    *   **[[Definition and Classification of Anemia|Anaemia]]:** Causing fatigue, weakness, and pallor.
    *   **[[Neutropenia]]:** Leading to fever and increased susceptibility to infections.
    *   **Thrombocytopenia:** Resulting in bleeding tendencies, petechiae, and purpura.
*   **Extranodal Infiltration:**
    *   **Lymphadenopathy** (often generalized).
    *   **Hepatosplenomegaly**.
    *   **Central Nervous System (CNS) infiltration**: Can present with headache, vomiting, or nerve palsies.
    *   **Testicular enlargement**.
    *   *Note:* Unlike T-ALL, a mediastinal mass is typically absent in B-ALL.

---

### Laboratory Diagnosis

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic workup for acute lymphoblastic leukaemia, from complete blood count to bone marrow aspiration, cytochemistry, and immunophenotyping

#### 1. Peripheral Blood
*   **Total Leucocyte Count (TLC):** Highly variable, but often markedly raised.
*   **Differential Count:** Predominance of circulating **lymphoblasts**.
*   **Red Blood Cells:** Normocytic normochromic anaemia.
*   **Platelets:** Moderate to severe thrombocytopenia.

#### 2. Bone Marrow Examination
*   **Cellularity:** Markedly hypercellular.
*   **Blasts:** Replacement of normal marrow elements by >20% lymphoblasts (according to WHO criteria).

#### 3. Morphology of Lymphoblasts
Differentiating lymphoblasts from myeloblasts is a critical diagnostic step.
*   **Size:** Smaller (10–15 μm).
*   **Nucleus:** High Nuclear/Cytoplasmic (N/C) ratio, irregular or convoluted nuclear membrane.
*   **Chromatin:** Coarse, clumped, dark blue.
*   **Nucleoli:** Inconspicuous, small, usually 1–2 in number.
*   **Cytoplasm:** Scanty and agranular. **Auer rods** are strictly absent.

#### 4. Cytochemistry
*   **Myeloperoxidase (MPO):** Negative.
*   **Sudan Black B (SBB):** Negative.
*   **Periodic Acid-Schiff (PAS):** Positive, characteristically showing block-like or dot-like positivity in the cytoplasm.

#### 5. Immunophenotyping (Flow Cytometry)
Essential for confirming the B-cell lineage and the immature state of the cells.
*   **Immaturity Marker:** Positive for **Terminal deoxynucleotidyl transferase (TdT)**, a specialized DNA polymerase present in pre-B and pre-T cells.
*   **B-cell Specific Markers:** Positive for **CD19**, **CD20**, **CD22**, **CD79a**, and **PAX5**.
*   **Common ALL Antigen:** Positive for **CD10** (also known as **CALLA**).

---

### Prognostic Factors

B-ALL generally has a better prognosis than [[Acute Myeloid Leukemia|AML]], especially in the paediatric population. Chemotherapy is highly effective, though prophylaxis to sanctuary sites (CNS and scrotum) is required.

| Feature | Favourable Prognosis | Poor Prognosis |
| :--- | :--- | :--- |
| **Age** | 2 to 10 years | < 2 years or > 10 years (Adults) |
| **Sex** | Females | Males |
| **Race** | Whites | Blacks |
| **White Blood Cell Count** | Low | High |
| **Cytogenetics** | Hyperdiploidy, t(12;21) | Hypodiploidy, t(9;22), t(v;11q23) |
| **Organ Involvement** | Absent | Present (e.g., CNS, Testis) |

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
