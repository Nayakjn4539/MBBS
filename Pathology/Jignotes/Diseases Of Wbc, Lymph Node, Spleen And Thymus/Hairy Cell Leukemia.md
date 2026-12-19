---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 454
---


# Hairy Cell Leukemia (HCL)

**Hairy Cell Leukemia** is a rare, indolent, but highly distinctive mature B-cell neoplasm characterized by the accumulation of abnormal B lymphocytes with fine, hair-like cytoplasmic projections in the blood, bone marrow, and spleen.

### Epidemiology
*   **Incidence:** Constitutes approximately 2% of all leukemias.
*   **Age and Gender:** It is predominantly a disease of **middle-aged to elderly individuals** (median age of 55 years) and shows a strong male predominance, with a **male-to-female ratio of 5:1**.

### Etiology and Molecular Pathogenesis
*   **Genetic Mutation:** Over 90% of cases are strongly associated with an activating point mutation in the serine/threonine kinase BRAF gene, specifically the **[[Malignant Melanoma|BRAF V600E mutation]]**. This mutation drives the uncontrolled proliferation and survival of the neoplastic clone.

### Clinical Features
Patients typically present with an insidious onset of symptoms related to marrow failure and specific organ infiltration:
*   **Pancytopenia:** Patients manifest with fatigue and weakness (due to anemia), increased susceptibility to recurrent infections (due to neutropenia and monocytopenia), and bleeding tendencies (due to thrombocytopenia).
*   **Massive [[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]:** A hallmark clinical finding causing an abdominal dragging sensation, fullness, or early satiety. 
*   **Absence of Lymphadenopathy:** Classically, HCL is recognized as the *only leukemia without significant lymphadenopathy*.

### Pathological and Morphological Features

> [!warning] Diagram Alert
> Photomicrograph illustrating a Hairy cell with its characteristic fine, thread-like cytoplasmic projections on a peripheral blood smear, alongside a bone marrow biopsy showing the "fried egg" or honeycomb appearance.

#### 1. Peripheral Blood
*   **Hairy cells:** The abnormal mononuclear cells exhibit round, oblong, or reniform (kidney-shaped) nuclei with condensed chromatin and moderate amounts of pale blue, agranular cytoplasm.
*   The cytoplasm features distinct **thread-like or bleb-like extensions (hair-like projections)**, which are best appreciated under a phase-contrast microscope or electron microscopy.

#### 2. Bone Marrow
*   **Bone Marrow Aspiration:** Classically yields a **"dry tap"** (failure to obtain marrow fluid). This occurs because the leukemic cells induce reactive myelofibrosis, becoming enmeshed in an extracellular matrix composed of a dense network of reticulin fibrils.
*   **Bone Marrow Biopsy:** Shows a diffuse interstitial infiltrate of leukemic cells. The cells possess abundant clear cytoplasm that widely separates the nuclei from one another, producing a characteristic **"fried egg appearance"** or **honeycomb appearance**.

#### 3. Spleen and Liver
*   **Spleen:** The neoplastic cells selectively infiltrate the splenic red pulp, leading to the obliteration of the white pulp. Grossly, this imparts a beefy red appearance to the spleen and causes massive organ enlargement.
*   **Liver:** Leukemic infiltration frequently involves the hepatic portal triads and sinusoids.

### Laboratory Diagnosis and Markers

Accurate diagnosis relies on a combination of morphology, cytochemistry, and flow cytometry.

**Cytochemistry**
*   **TRAP stain:** The leukemic cells show characteristic strong positivity for **Tartrate-Resistant Acid Phosphatase** (TRAP) in their cytoplasm.

**Immunophenotype**
The neoplastic cells express surface immunoglobulins (usually IgG) along with a specific profile of cluster of differentiation markers:

| Marker Category | Specific Markers |
| :--- | :--- |
| **Pan-B-cell markers** | CD19, CD20, CD22 |
| **Specific HCL markers** | **CD11c**, **CD25**, **CD103**, **Annexin A1** |
| **Negative markers** | CD5, CD10, CD23 |

*(Note: Annexin A1 is considered one of the most specific markers for distinguishing Hairy Cell Leukemia from other B-cell lymphomas).*

### Mnemonic for Hairy Cell Leukemia

To easily recall the core concepts of Hairy Cell Leukemia, use the mnemonic **"TRAP"**:
*   **T** - **T**RAP positive (Tartrate-Resistant Acid Phosphatase)
*   **R** - **R**eticulin fibrosis in bone marrow (causes dry tap) / **R**eniform nuclei
*   **A** - **A**nnexin A1 positive / **A**ged males (predominantly middle-aged men)
*   **P** - **P**ancytopenia / **P**rojections (hair-like) / **P**rognosis is excellent

### Course and Prognosis
*   HCL follows an **indolent course** and the overall prognosis is excellent.
*   It is highly responsive to mild chemotherapy regimens (e.g., purine analogs like cladribine).
*   Targeted therapy utilizing BRAF inhibitors is also highly effective due to the ubiquitous presence of the BRAF V600E mutation.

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
