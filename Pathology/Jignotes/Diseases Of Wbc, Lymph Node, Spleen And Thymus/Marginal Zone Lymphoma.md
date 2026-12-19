---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 453
---

# Marginal Zone Lymphoma

Marginal zone lymphoma encompasses a heterogeneous group of B-cell tumors that arise within [[lymph nodes]], the [[spleen]], or extranodal tissues. These lymphomas constitute approximately 8% of all non-Hodgkin lymphomas (NHLs). The neoplastic cells originate from memory B-cells, as evidenced by the presence of somatic hypermutation. 

### Classification

According to the World Health Organization, marginal zone lymphomas are classified into three main subtypes based on their primary anatomical location:
1. Extranodal marginal zone lymphoma (also known as mucosa-associated lymphoid tissue lymphoma or MALToma)
2. Splenic marginal zone lymphoma
3. Nodal marginal zone lymphoma

### Extranodal Marginal Zone Lymphoma (MALToma)

The extranodal subtype is initially recognized at mucosal sites and is the most prominent variant. It is intimately associated with chronic inflammatory disorders that have either an autoimmune or infectious etiology.

**Common Sites and Associations**

| Organ/Site | Associated Condition | Underlying Etiology |
| :--- | :--- | :--- |
| **Stomach** | [[Gastritis]] | *Helicobacter pylori infection* |
| **Salivary Gland** | [[Sjögren syndrome]] | Autoimmune |
| **Thyroid Gland** | [[Hashimoto thyroiditis]] | Autoimmune |

Other less common sites for this subtype include the small and large bowel, lungs, orbit, breast, and the [[central nervous system]]. It is primarily a disease of older adults, with a median age of presentation around 60 years.

> **Mnemonic for MALToma Associations:**
> **H A S H**
> *   **H**elicobacter pylori (Gastric)
> *   **A**utoimmune conditions
> *   **S**jögren syndrome (Salivary gland)
> *   **H**ashimoto thyroiditis (Thyroid gland)

### Pathogenesis and Molecular Genetics

The development of extranodal marginal zone lymphoma is unique because it lies on a biological continuum between reactive lymphoid hyperplasia and a full-blown malignant lymphoma. The progression occurs in distinct, sequential stages:

*   **Stage 1: Polyclonal Immune Reaction:** The disease begins as a normal, non-neoplastic immune response to chronic antigenic stimulation (e.g., from *H. pylori* or autoantigens).
*   **Stage 2: Antigen-Dependent Monoclonal Growth:** Following the acquisition of unknown initiating mutations, a monoclonal B-cell clone emerges. At this stage, the tumor's growth and survival remain strictly dependent on signals from antigen-stimulated T-helper cells. Consequently, eradicating the inciting antigen—such as treating the *H. pylori* infection with antibiotics—often leads to complete tumor involution and regression.
*   **Stage 3: Antigen-Independent Growth:** Over time, the tumor cells may acquire specific genetic translocations that render their growth autonomous and independent of the original antigen. The characteristic chromosomal translocations include `t(11;18)`, `t(14;18)`, and `t(1;14)`. The `t(11;18)` mutation is particularly notable, occurring in approximately half of all gastric MALT lymphomas. These translocations cause the up-regulation of BCL10 or MALT1 proteins. This ultimately activates the NF-κB pathway, a signaling complex that strongly promotes the survival and proliferation of B-cells.
*   **Stage 4: High-Grade Transformation:** With further clonal evolution, the indolent marginal zone lymphoma may spread systemically and transform into a much more aggressive [[diffuse large B-cell lymphoma]] (DLBCL).

> [!warning] Diagram Alert
> flowchart illustrating the stepwise evolution of marginal zone lymphoma from chronic inflammation and antigen dependence to antigen-independent growth and high-grade transformation

### Clinical Features and Prognosis

*   **Disease Spread:** These tumors characteristically remain localized to the organ of origin for prolonged periods. They typically spread to surrounding lymph nodes or systemically only late in their course.
*   **Bone Marrow Involvement:** Infiltration of the bone marrow is relatively uncommon, occurring in only about 15% of cases.
*   **Metastasis:** Despite its localized nature early on, distant metastasis is entirely possible as the disease progresses.
*   **Prognosis:** The overall prognosis is highly favorable for most patients, with a 5-year survival rate of approximately 75%.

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
