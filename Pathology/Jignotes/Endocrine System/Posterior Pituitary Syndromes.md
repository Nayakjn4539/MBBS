---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 856
Date: 2026-10-02
Time: 20:09
video link:
---

# Posterior Pituitary Syndromes

### Anatomy and Physiology of the Posterior Pituitary

The posterior pituitary, also known as the [[neurohypophysis]], is one of the two major anatomic divisions of the [[pituitary gland]]. 

*   **Structure:** It is composed predominantly of interlacing nerve fibres in which specialized glial cells, called pituicytes, are scattered. 
*   **Hormone Storage:** The neurohypophysis does not synthesize its own hormones; instead, its nerve fibres contain granules of neurosecretory material composed of two octapeptides: [[Antidiuretic Hormone\|vasopressin]] (also known as [[antidiuretic hormone]] or ADH) and [[oxytocin]]. 
*   **Source:** Both of these hormones are produced by the neurosecretory cells of the Adrenal Gland and travel down the axons to be stored in the cells of the posterior pituitary until their release is triggered.
*   **Function:** Antidiuretic hormone acts on the renal tubules to cause the reabsorption of water, which is absolutely essential for the maintenance of normal plasma osmolality.

> [!warning] Diagram Alert
> Flowchart of the hypothalamic-neurohypophyseal axis showing the synthesis of ADH and oxytocin in hypothalamic nuclei, their transport along axonal tracts, and their storage and subsequent release from the posterior pituitary

### Pathology of Posterior Pituitary Syndromes

Pathologic conditions of the posterior pituitary typically manifest as syndromes of hormone deficiency or hormone excess, specifically involving ADH. 

#### 1. [[Diabetes Insipidus]] (DI)
Diabetes insipidus represents a deficiency in ADH activity, resulting in a failure of the kidneys to concentrate urine.

*   **Pathogenesis:** The condition is caused by a deficiency of antidiuretic hormone (Central DI) or an inability of the renal tubules to respond to it (Nephrogenic DI). 
*   **Clinical Features:** Characterized by uncontrolled diuresis (polyuria) and excessive thirst (polydipsia). 
*   **Diagnosis:** The water deprivation test is utilized in the laboratory to differentiate nephrogenic from central diabetes insipidus by testing the ability of the kidneys to concentrate urine when plasma osmolality is increased.

#### 2. Syndrome of Inappropriate Antidiuretic Hormone (SIADH)
SIADH is characterized by the excessive and inappropriate release of ADH, leading to an over-retention of free water by the kidneys.
*   **Etiologies:** 
    *   *Paraneoplastic Syndromes:* Frequently associated with ectopic hormone production by small cell carcinoma of the lung, as well as prostate carcinoma and intracranial tumours. 
    *   *Non-neoplastic Causes:* CNS trauma, pulmonary infections, and specific drugs (e.g., [[cyclophosphamide]]).
*   **Clinical Features:** Patients present with [[hyponatremia]] and low serum osmolality secondary to the retention of free water. The drop in sodium levels causes neuronal swelling and cerebral edema, leading to severe neurologic manifestations like mental status changes and seizures.
*   **Diagnosis:** The water loading test is a specific investigation used to confirm the presence of SIADH.
*   **Treatment:** Management relies on free water restriction or the administration of drugs that inhibit ADH action at the renal tubules, such as [[demeclocycline]].

> **Mnemonic for SIADH Causes & Features:**
> **S** - **S**mall cell carcinoma of the lung
> **I** - **I**nfections (pulmonary) / **I**ntracranial tumors
> **A** - **A**ltered CNS (trauma)
> **D** - **D**rugs (e.g., cyclophosphamide)
> **H** - **H**yponatremia / **H**2O retention

#### 3. Tumours of the Posterior Pituitary
Tumours directly arising from the neurohypophysis are extremely rare. 
*   **Granular Cell Tumour (Choristoma):** This is the most common tumour of the posterior pituitary.
*   **Pathogenesis:** It arises as a developmental anomaly, which is why it is also designated as a choristoma. 
*   **Morphology:** It is composed of a solid mass of cells with granular, eosinophilic cytoplasm that closely mimics the native cells of the posterior pituitary.
*   **Clinical Presentation:** It generally remains completely asymptomatic and is most often discovered as an incidental finding during autopsy.

### Summary of Major ADH Disorders

| Feature | Diabetes Insipidus | SIADH |
| :--- | :--- | :--- |
| **Pathophysiology** | Deficiency or resistance to ADH | Inappropriate, excess secretion of ADH |
| **Water Balance** | Massive free water loss | Severe retention of free water |
| **Key Blood Findings** | High plasma osmolality | Hyponatremia and low serum osmolality |
| **Clinical Presentation** | Polyuria, polydipsia | Seizures, mental status changes, cerebral edema |
| **Diagnostic Test** | Water deprivation test | Water loading test |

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
