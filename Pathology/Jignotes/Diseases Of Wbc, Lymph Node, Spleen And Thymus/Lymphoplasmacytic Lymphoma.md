---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 464
---


# Lymphoplasmacytic Lymphoma (Waldenström Macroglobulinemia)

### Overview and Definition
Lymphoplasmacytic lymphoma (LPL) is a low-grade, indolent B-cell neoplasm (classified under mature peripheral B-cell neoplasms). It is characterized by a neoplastic proliferation of small B lymphocytes, plasmacytoid lymphocytes, and plasma cells. 

When this neoplasm is associated with the secretion of a monoclonal IgM paraprotein in the blood, the clinical condition is specifically termed [[Plasma Cell Neoplasms#Waldenström Macroglobulinemia|Waldenström macroglobulinemia]]. 

### Aetiology and Pathogenesis
*   **Genetic Mutation**: The disease is strongly associated with an acquired mutation in the MYD88 gene.
*   **Cell of Origin**: The neoplastic cells arise from a post-germinal center B cell that differentiates into a plasma cell. 

### Morphology
The diagnosis of lymphoplasmacytic lymphoma heavily relies on histological examination, typically from a bone marrow biopsy. 

> [!warning] Diagram Alert
> microscopic view of bone marrow aspirate showing a mixed infiltrate of small lymphocytes, plasmacytoid lymphocytes, plasma cells, and mast cells alongside Russell and Dutcher bodies

*   **Bone Marrow**: Involved by a diffuse or interstitial infiltrate consisting of a heterogeneous mixture of [[lymphocytes]], plasma cells, and intermediate plasmacytoid lymphocytes.
*   **Mast Cells**: Prominent mast cell hyperplasia is frequently observed in the background.
*   **Intracellular Inclusions**: The neoplastic cells produce excessive immunoglobulins that accumulate as distinctive **PAS-positive** (Periodic acid-Schiff) inclusions:
    *   **Russell bodies**: Intracytoplasmic globular inclusions of immunoglobulin.
    *   **Dutcher bodies**: Intranuclear pseudoinclusions of immunoglobulin.
*   **Extramedullary Spread**: At the time of diagnosis, the tumor has often disseminated to the [[lymph nodes]], [[spleen]], and liver. 

### Clinical Features
The disease typically manifests in older adults (6th to 7th decade of life) with an indolent course. 
*   **Constitutional Symptoms**: Weakness, fatigue, and weight loss.
*   **Organomegaly**: Patients often present with generalized lymphadenopathy and [[Chronic Liver Disease|hepatosplenomegaly]].
*   **Absence of Bone Lesions**: Unlike [[Multiple Myeloma]], there is an absence of osteolytic bone lesions (NO punched-out defects, NO bone pain).

#### Hyperviscosity Syndrome
A hallmark of Waldenström macroglobulinemia is the presence of hyperviscosity syndrome. Because [[IgM]] is a large, heavy pentameric molecule, high serum levels drastically increase blood viscosity, leading to sluggish blood flow in microcirculation.
*   **Visual Deficits**: Causes marked venous engorgement, leading to retinal hemorrhages and visual impairment.
*   **Neurologic Deficits**: Sluggish cerebral blood flow leads to headaches, dizziness, confusion, and sometimes [[Stroke and Rheumatic Heart Disease|stroke]].
*   **Bleeding Diathesis**: The massive IgM pentamers coat and bind to [[platelets]], interfering with normal platelet aggregation and coagulation, manifesting as spontaneous mucosal bleeding and purpura.

> **Mnemonic for Waldenström Macroglobulinemia**
> **W**aldenström's **M**acroglobulinemia: 
> **W**e **M**ake **M**acroglobulins = **IgM** (the largest immunoglobulin).
> **W**e **M**iss **M**yeloma bone lesions = NO lytic bone lesions!

### Laboratory Findings
*   **Serum Protein Electrophoresis (SPEP)**: Reveals a sharp M spike (monoclonal spike) in the gamma region.
*   **Immunofixation**: Confirms the M protein is exclusively comprised of IgM (typically > 3 g/dL).
*   **Bone Marrow Aspiration/Biopsy**: Shows >10% clonal bone marrow plasma cells and plasmacytoid lymphocytes.
*   **Peripheral Blood**: May show rouleaux formation of red blood cells due to the high protein content in the plasma.

### Differential Diagnosis: LPL vs. Multiple Myeloma
It is critical to distinguish lymphoplasmacytic lymphoma from multiple myeloma, as both are plasma cell dyscrasias presenting with monoclonal proteins.

| Feature | Lymphoplasmacytic Lymphoma (Waldenström) | Multiple Myeloma |
| :--- | :--- | :--- |
| **Monoclonal Protein** | IgM | Usually [[IgG]] or [[IgA]] |
| **Bone Lesions** | Absent | Present (lytic/punched-out lesions) |
| **CRAB Symptoms** (Hypercalcemia, Renal failure, Anemia, Bone lesions) | Absent (NO CRAB lesions) | Present |
| **Lymphadenopathy / Organomegaly** | Common | Rare |
| **Major Complication** | Hyperviscosity syndrome | Renal insufficiency, pathological fractures |

### Treatment Overview
Due to its indolent nature, asymptomatic patients are often closely monitored without immediate therapy. For symptomatic patients, particularly those presenting with acute hyperviscosity syndrome, **plasmapheresis** is the treatment of choice. This physically filters the large IgM complexes out of the blood, rapidly reversing the neurologic and visual symptoms.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
