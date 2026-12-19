---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 449
---

# Follicular Lymphoma

## Introduction
*   **Definition**: Follicular lymphoma is a type of indolent (slow-growing) [[non-Hodgkin lymphoma]] (NHL) derived from the germinal center B cells of lymphoid follicles.
*   **Epidemiology**: It is the most common form of indolent NHL in the United States and the second most common NHL overall (trailing only behind [[diffuse large B-cell lymphoma]]).
*   **Demographics**: It typically presents in middle age to late adulthood and affects males and females equally. It is less common in Europe and rare in Asian populations.

## Etiology and Pathogenesis
*   **Cell of Origin**: The neoplasm arises from the follicle center B cells, specifically comprising a mixture of centrocytes and centroblasts.
*   **Chromosomal Translocation**: The hallmark genetic abnormality is the **t(14;18) translocation**.
    *   This translocation juxtaposes the IGH locus (immunoglobulin heavy chain locus) on chromosome 14 with the BCL2 locus on chromosome 18.
    *   It is present in up to 90% of follicular lymphoma cases.
*   **Mechanism of Action**: The translocation leads to the overexpression of the BCL2 protein.
    *   BCL2 is a crucial anti-apoptotic protein. Its overexpression antagonizes [[apoptosis]] (programmed cell death), thereby promoting the survival and accumulation of the neoplastic B cells.
    *   *Note*: While normal germinal centers contain numerous B cells undergoing apoptosis, follicular lymphoma is characteristically devoid of apoptotic cells.
*   **Epigenetic Mutations**: Deep sequencing of tumour genomes has identified mutations in the KMT2D gene (which encodes a histone methyltransferase) in about 90% of cases, highlighting that epigenetic abnormalities, such as changes in histone marks, play an important role in its pathogenesis.

## Morphology
> [!warning] Diagram Alert
> Microscopic appearance of Follicular Lymphoma showing a nodular growth pattern with a mixture of small cleaved centrocytes and larger nucleolated centroblasts

### Gross Appearance
*   **Lymph Nodes**: The involved [[lymph nodes]] are enlarged, and the normal architecture is effaced. The tumours frequently infiltrate the surrounding perinodal tissue.
*   **Spleen**: Prominent nodules expand the white pulp follicles.
*   **Liver**: Involvement of the hepatic portal triads is frequently observed.

### Microscopic Features
*   **Growth Pattern**: The tumour cells exhibit a distinctly nodular (follicular) or a mixed nodular and diffuse growth pattern. The neoplastic follicles are generally poorly defined.
*   **Cellular Composition**: The neoplasm is composed of two principal types of B cells in varying proportions:
    1.  **Centrocytes (Small cleaved cells)**: These are small cells with irregular or cleaved nuclear contours (nuclear infoldings) and scant cytoplasm. They typically form the majority of the cellular infiltrate.
    2.  **Centroblasts (Large noncleaved cells)**: These are larger cells with open, vesicular nuclear chromatin, several prominent nucleoli, and moderate amounts of cytoplasm.
*   **Bone Marrow**: Involved in 85% of cases. It characteristically takes the form of **paratrabecular lymphoid aggregates**.
*   **Peripheral Blood**: Blood involvement is seen in about 10% of cases, usually sufficient to produce a modest lymphocytosis (typically <20,000 cells/mm³).

## Immunophenotype
The neoplastic cells closely resemble normal germinal center B cells.
*   **Positive Markers**: 
    *   Pan-B-cell markers: **CD19**, **CD20**.
    *   Germinal center markers: **CD10** (CALLA), **BCL6** (a transcription factor required for follicular center formation).
    *   Surface immunoglobulin (SmIg).
    *   **BCL2** (Expressed in >90% of cases, which is a key distinguishing feature from normal reactive follicular center B cells that are inherently BCL2-negative).
*   **Negative Markers**: 
    *   **CD5** (Helps distinguish it from [[chronic lymphocytic leukemia]]/small lymphocytic lymphoma and [[mantle cell lymphoma]]).
    *   **CD23**, **CD43**.

## Clinical Features
*   **Presentation**: Patients characteristically present in late adulthood with painless, generalized lymphadenopathy.
*   **Extranodal Involvement**: Involvement of extranodal sites (such as the gastrointestinal tract, central nervous system, or testis) is relatively uncommon compared to other NHLs.
*   **Course**: The disease is generally incurable but follows an indolent, waxing and waning course. The median survival is prolonged, typically 7 to 9 years.
*   **Treatment**: Aggressive therapy does not typically improve survival. Patients are often palliated with low-dose chemotherapy or immunotherapy when they become symptomatic. Effective targeted therapies include anti-CD20 antibodies ([[Rituximab]]), inhibitors of B-cell receptor signaling, and BCL2 inhibitors.

## Complications
*   **Transformation**: The most important complication is the progression or histological transformation into a **diffuse large B-cell lymphoma (DLBCL)**, which occurs in about 40% of patients.
*   Clinically, this transformation presents as a rapidly enlarging lymph node and signifies a transition to a highly aggressive clinical course.

## Differential Diagnosis: Follicular Lymphoma vs. Reactive Follicular Hyperplasia
It is crucial to distinguish neoplastic follicular lymphoma from benign reactive follicular hyperplasia (which occurs in response to infections or inflammation).

| Feature | Follicular Lymphoma | Reactive Follicular Hyperplasia |
| :--- | :--- | :--- |
| **Lymph Node Architecture** | Disrupted/effaced | Maintained |
| **Tingible Body Macrophages** | Absent (No apoptosis) | Present (Active apoptosis) |
| **BCL2 Expression in Follicles** | Positive (>90% of cases) | Negative |
| **Clonality** | Monoclonal | Polyclonal |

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
