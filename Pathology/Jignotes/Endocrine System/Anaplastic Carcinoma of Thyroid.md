---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 873
---

# Anaplastic Carcinoma of Thyroid

[[Anaplastic carcinoma]] is a highly aggressive, undifferentiated malignant neoplasm derived from the thyroid follicular epithelium. It is recognized as one of the most malignant and lethal tumors in humans.

### Epidemiology
* **Incidence:** Accounts for approximately 5% of all primary thyroid cancers. 
* **Age:** Predominantly affects the elderly population, typically presenting in the 7th to 8th decades of life (mean age of 65 years).

### Etiology and Pathogenesis
* **Pre-existing Lesions:** About 50% of patients have a history of a long-standing multinodular goitre (often linked to endemic goitre). 
* **Concurrent Malignancy:** 20% to 30% of cases are associated with a previous or concurrent well-differentiated [[Thyroid Carcinomas|thyroid carcinoma]] (e.g., [[papillary carcinoma]] or [[follicular carcinoma]]), suggesting anaplastic transformation from a pre-existing low-grade tumor.
* **Genetic Alterations:** The progression to an anaplastic state is strongly associated with mutations in the **[[TP53 gene]]**.

### Clinical Features
* Patients classically present with a rapidly enlarging, bulky, and hard neck mass.
* Symptoms are primarily driven by the aggressive invasion of local neck structures:
  * **[[Dysphagia]]**: Due to compression or direct invasion of the esophagus.
  * **Respiratory compromise / [[Stridor]]**: Due to invasion of the trachea or airway obstruction.
  * **Hoarseness**: Arising from the involvement of the recurrent laryngeal nerve.

> [!warning] Diagram Alert
> Flowchart depicting the rapid progression of a pre-existing multinodular goiter or differentiated carcinoma into anaplastic carcinoma via TP53 mutation, leading to airway compromise.

### Morphology

#### Gross Pathology
* The tumor is typically massive, stony-hard, and completely replaces the normal [[thyroid gland]].
* Highly infiltrative, frequently extending directly into the strap muscles of the neck and surrounding vital structures.
* The cut surface is characteristically white and firm, with extensive irregular areas of [[Tissue Necrosis|necrosis]] and [[haemorrhage]].

#### Microscopic Pathology
* The tumor is undifferentiated and lacks any normal follicular or papillary architecture. 
* It is composed of three predominant morphological cell types, which can occur in varying proportions:
  1. **Spindle cell carcinoma variant:** Composed of elongated, spindle-shaped cells closely resembling a sarcoma.
  2. **Giant cell carcinoma variant:** Features highly anaplastic, bizarre, pleomorphic multinucleated giant cells exhibiting numerous atypical mitoses.
  3. **Small cell carcinoma variant:** Consists of closely packed, undifferentiated small cells with hyperchromatic nuclei, which may closely mimic a malignant lymphoma. 
* Background areas may occasionally reveal remnants of a better-differentiated thyroid carcinoma.

### Spread and Prognosis
* **Spread:** Anaplastic carcinoma displays extensive and rapid local invasion, along with a high frequency of both regional lymph node metastasis and distant haematogenous metastasis. 
* **Prognosis:** The prognosis is universally poor and almost always fatal. Most patients succumb to the disease due to local extension and airway compromise within 6 months of diagnosis. 
* **Survival Rates:** The median survival is approximately 2 months, and the 10-year survival rate is an abysmal 5-10%.

### Summary Table: Differentiating Features of Thyroid Carcinomas

| Feature | Papillary Carcinoma | Follicular Carcinoma | Anaplastic Carcinoma |
| :--- | :--- | :--- | :--- |
| **Frequency** | 75-80% | 10-20% | ~5% |
| **Age Group** | All ages | Middle to old age | Old age (Elderly) |
| **Genetic Link** | BRAF, RET/PTC | RAS, PAX8-PPARγ | TP53 mutation |
| **Microscopy** | Papillae, psammoma bodies, Orphan Annie nuclei | Malignant follicles, capsular/vascular invasion | Bizarre giant cells, spindle cells, extreme [[anaplasia]] |
| **Prognosis** | Best | Good | Worst (Fatal) |

### Quick Revision Mnemonic
Remember the aggressive nature of this tumor with **ANAPLASTIC**:
* **A** - **A**ged patients (mean age 65)
* **N** - **N**ecrosis and haemorrhage prominently seen
* **A** - **A**irway compromise (stridor/dysphagia)
* **P** - **P53 mutation**
* **L** - **L**ethal (median survival ~2 months)
* **A** - **A**rises often from pre-existing multinodular goitre
* **S** - **Spindle cells** and **Small cells**
* **T** - **T**hird cell type: **Giant cells**
* **I** - **I**nvasion of local strap muscles
* **C** - **C**oncurrent differentiated thyroid carcinoma in 20-30%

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
