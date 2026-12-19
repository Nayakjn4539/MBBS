---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 452
---


# Mantle Cell Lymphoma (MCL)

### Overview and Epidemiology
Mantle cell lymphoma is a distinct subtype of mature peripheral B-cell neoplasms that accounts for approximately 4% to 8% of all cases of [[non-Hodgkin lymphoma]] (NHL). It originates from a naive [[B Lymphocytes|B lymphocyte]] that resembles the cells normally found in the mantle zone of normal lymphoid follicles.

*   **Age and Gender:** Typically presents in older adults (median age in the 6th to 7th decades).
*   **Sex Predilection:** Shows a strong male predominance.

### Pathogenesis and Genetics
The defining molecular hallmark of Mantle cell lymphoma is a specific chromosomal translocation that drives uncontrolled cell cycle progression.

*   **Characteristic Translocation:** t(11;14)(q13;q32)
*   **Molecular Mechanism:** This translocation results in the fusion of the Cyclin D1 gene (*CCND1* or *BCL-1*) on chromosome 11 with the IgH locus (Immunoglobulin Heavy chain enhancer) on chromosome 14.
*   **Pathologic Result:** The juxtaposition leads to the dysregulation and severe overexpression of the Cyclin D1 protein. Cyclin D1 promotes the transition of cells from the G1 phase to the S phase of the cell cycle, providing a massive growth and survival advantage to the neoplastic [[B cells]].
*   **Somatic Mutations:** The IgH genes typically lack somatic hypermutation, which supports their origin from a pre-germinal center, naive B cell. 
*   **Secondary Mutations:** Accumulation of additional mutations, such as TP53 mutations, can occur and are strongly associated with highly aggressive disease and poor prognosis.

> **Mnemonic for MCL:** 
> Remember the **"11 to 14"** rule with the word **M-A-N-T-L-E**:
> **M** - **M**ales (older)
> **A** - **A**ggressive clinical course
> **N** - **N**odular/diffuse pattern 
> **T** - **T**ranslocation **t(11;14)**
> **L** - **L**ymphomatoid polyposis (gut involvement)
> **E** - **E**xtra Cyclin D1 (Promotes cell cycle)

### Clinical Features
Patients generally present with widespread, advanced-stage disease at the time of diagnosis.

*   **Lymphadenopathy:** Painless, generalized enlargement of [[lymph nodes]].
*   **Extranodal Involvement:** Extremely common. Frequently involves the bone marrow, [[spleen]] (present in ~50% of cases), and liver.
*   **Gastrointestinal Tract:** A classic and unique presentation in the bowel is the formation of multifocal, polyp-like submucosal nodules. This specific manifestation is clinically termed lymphomatoid polyposis.
*   **Peripheral Blood:** Peripheral blood involvement is seen in 20% to 40% of patients, occasionally producing a leukemic picture.

### Morphology
Accurate diagnosis requires histopathological examination of an excised [[lymph node]] or tissue biopsy.

*   **Gross Appearance:** Lymph nodes are enlarged, firm, and homogenous. The cut surface typically appears grey-white and "fish-flesh" like.
*   **Microscopic Features:**
    *   **Architecture:** The normal lymph node architecture is effaced by a diffuse or vaguely nodular pattern. The neoplastic cells may characteristically surround small, atrophic reactive germinal centers, producing the classic "mantle zone" pattern of growth.
    *   **Cytology:** The tumor consists of a monotonous, homogeneous population of small to medium-sized lymphocytes.
    *   **Nuclear Features:** The nuclei are irregular with cleaved contours (nuclear infoldings), condensed chromatin, and inconspicuous nucleoli.
    *   **Cytoplasm:** Scanty.
    *   **Absence of specific cells:** Crucially, there is a distinct *lack* of larger cells like prolymphocytes (seen in CLL) and centroblasts (seen in follicular lymphoma).

> [!warning] Diagram Alert
> Microscopic view showing an atrophic germinal center surrounded by a markedly expanded mantle zone consisting of small, cleaved, monotonous neoplastic B-cells

### Immunophenotype (Flow Cytometry & IHC)
Immunophenotyping is critical to differentiate Mantle cell lymphoma from other small [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]], particularly [[Chronic lymphocytic leukemia]] (CLL) / Small lymphocytic lymphoma (SLL).

| Marker Type | Status in MCL | Diagnostic Significance |
| :--- | :--- | :--- |
| **Pan B-cell markers** | **Positive** | Expresses CD19, CD20, and CD22. Confirms B-cell lineage. |
| **Surface Immunoglobulins** | **Positive** | Moderately high levels of [[IgM]] and [[IgD]] (with kappa or lambda light chain restriction). |
| **Cyclin D1** | **Positive** | The most definitive marker, directly reflecting the underlying genetic translocation. |
| **CD5** | **Positive** | Expressed aberrantly on these B cells (shared with CLL/SLL). |
| **CD23** | **Negative** | **Crucial** for distinguishing MCL from CLL/SLL (which is CD23 positive). |
| **CD10 & BCL6** | **Negative** | Distinguishes from follicular center origin lymphomas. |

### Prognosis and Clinical Course
*   **Behavior:** Mantle cell lymphoma follows a moderately aggressive clinical course and is generally considered incurable with standard therapies.
*   **Survival:** Median survival typically ranges from 8 to 10 years, though this can vary.
*   **Histologic Variants:** The **blastoid variant** of MCL (characterized by cells resembling lymphoblasts with high mitotic rates) indicates a much more aggressive clinical course.
*   **Poor Prognostic Indicators:** Presence of the blastoid variant, a high proliferative index (Ki-67), and TP53 mutations are strongly associated with shorter survival and chemoresistance.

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
