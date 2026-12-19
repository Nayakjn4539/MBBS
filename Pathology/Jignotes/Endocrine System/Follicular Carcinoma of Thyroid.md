---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 872
---

# Follicular Carcinoma of Thyroid

### Definition and Epidemiology
**[[Follicular carcinoma]]** is a malignant epithelial tumor of the [[thyroid gland]] characterized by the neoplastic proliferation of thyroid follicles that invade through a surrounding fibrous capsule or into blood vessels. 
*   **Incidence:** It is the second most common thyroid malignancy, accounting for 10-20% of all thyroid cancers.
*   **Age and Gender:** It predominantly affects patients in middle to old age and is more common in females.
*   **Geographic Distribution:** There is a notably higher incidence in regions with dietary iodine deficiency and a high prevalence of [[Goiter|endemic goiter]].

### Etiopathogenesis and Genetics
The pathogenesis of follicular carcinoma is distinct from other thyroid cancers and involves specific genetic alterations and environmental factors:
*   **Environmental Factors:** A history of long-standing [[multinodular goiter]] secondary to iodine deficiency strongly predisposes individuals to this malignancy.
*   **Genetic Mutations:** 
    *   **RAS mutation:** Point mutations in the *RAS* family of [[oncogenes]] (*HRAS*, *NRAS*, and *KRAS*) are observed in approximately 50% of cases.
    *   **PAX8-PPARG translocation:** This chromosomal rearrangement is highly characteristic of follicular carcinomas.
    *   **PI3K/AKT pathway:** Mutations in this signaling pathway, including alterations in the *PTEN* tumor suppressor gene, are also implicated.

### Clinical Features
*   **Presentation:** Patients typically present with a painless, slowly enlarging, solitary cold nodule on radioactive iodine uptake scans.
*   **Metastasis:** Unlike papillary carcinoma, follicular carcinoma has a pronounced tendency for hematogenous spread.
    *   *Common metastatic sites:* Bone marrow, [[Anantomical development of lungs|lungs]], and liver. 
    *   *Lymph node involvement:* Regional lymphatic metastasis is remarkably rare.
*   **Prognosis:** The 10-year survival rate is approximately 50-70%, which is significantly lower than that of papillary carcinoma. Prognosis heavily depends on the degree of invasion. 

### Morphology
#### Gross Appearance
*   The tumor forms a solitary, grey-tan-pink nodule that may appear either well-circumscribed or frankly infiltrative.
*   The cut surface often appears translucent due to the presence of large colloid-filled thyroid follicles.
*   Degenerative changes such as central fibrosis, hemorrhage, and foci of calcification are frequently observed.

#### Microscopic Features
*   **Architecture:** The tumor primarily exhibits a follicular growth pattern, though it may also show trabecular patterns, solid sheets of polygonal or spindle-shaped cells, and sometimes Hürthle cells (oncocytes).
*   **Cellular Atypia:** [[Anaplasia]] and typical malignant nuclear features are highly variable and generally not marked; the cells may look deceptively benign.
*   **The Diagnostic Hallmark:** The absolute criteria for malignancy are **capsular invasion** and/or **vascular invasion**. 
    *   The tumor cells must be seen penetrating completely through the thick fibrous capsule.
    *   [[Blood vessels]] within or just outside the capsule are preferentially invaded. 

### Classification by Invasiveness
Based on the extent of invasion, follicular carcinoma is classified into two distinct types:
1.  **Minimally invasive type:** Shows limited capsular or vascular invasion. It has an excellent prognosis.
2.  **Widely invasive type:** Characterized by extensive infiltration into the adjacent normal thyroid parenchyma or extra-thyroidal soft tissues. This type is associated with a much poorer prognosis and higher rates of distant metastasis.

> [!warning] Diagram Alert
> A side-by-side comparative drawing showing a well-encapsulated follicular adenoma next to a follicular carcinoma demonstrating mushrooming capsular invasion and tumor cells breaking into a capsular blood vessel

### Diagnostic Challenge: Why FNAC Fails
One of the most heavily tested concepts regarding follicular carcinoma is the limitation of its diagnostic workup:
*   **Fine needle aspiration cytology (FNAC)** examines only the aspirated cells and *cannot* evaluate the surrounding tissue architecture.
*   Because the cells of a follicular adenoma (benign) and a follicular carcinoma (malignant) can look cytologically identical, FNAC cannot distinguish between the two.
*   **Definitive Diagnosis:** Requires surgical excision (e.g., lobectomy) to allow for complete, meticulous microscopic examination of the entire tumor capsule to rule in or rule out capsular invasion or vascular invasion.

### Summary Tables

| Feature | [[Papillary Carcinoma]] | Follicular Carcinoma |
| :--- | :--- | :--- |
| **Frequency** | Most common (75-80%) | Second most common (10-20%) |
| **Risk Factor** | Radiation exposure | Iodine deficiency / Multinodular goiter |
| **Genetics** | *RET/PTC*, *BRAF* mutations | *RAS* mutations, *PAX8-PPARG* translocations |
| **Spread** | Lymphatic (cervical nodes) | Hematogenous (bones, lungs, liver) |
| **Diagnosis** | Easily diagnosed by FNAC (nuclear features) | FNAC fails; requires tissue biopsy for capsule |
| **Prognosis** | Excellent (80-95% 10-yr survival) | Good, but worse than papillary (50-70% 10-yr survival) |

| Differential Diagnosis | Follicular Adenoma | Follicular Carcinoma |
| :--- | :--- | :--- |
| **Capsule** | Intact, well-circumscribed | Breached by tumor cells |
| **Blood Vessels** | No invasion | Tumor thrombi in capsular veins |
| **Clinical Behavior** | Benign, does not metastasize | Malignant, hematogenous metastasis |

### Useful Mnemonics
To remember the key characteristics of **F**ollicular Carcinoma, remember the **Four F's**:
*   **F**emales (more commonly affected).
*   **F**ar away spread (**F**lows through blood/Hematogenous spread to bone/lungs).
*   **F**NAC fails (cannot differentiate from adenoma).
*   **F**ibrous capsule invasion is required for diagnosis.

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
