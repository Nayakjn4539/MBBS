---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 851
---

# Pituitary Adenoma

### Definition
A pituitary adenoma is a benign neoplasm arising from the cells of the anterior pituitary gland (adenohypophysis). It is the most common tumor of the anterior pituitary. 

### Classification
Pituitary adenomas are traditionally classified based on their size and functional status.

**Based on Size:**
*   **Microadenoma:** Less than 10 mm in diameter.
*   **Macroadenoma:** Greater than 10 mm (1 cm) in diameter.

**Based on Functional Status:**
*   **Functional Adenomas:** Hormone-producing tumors leading to characteristic clinical syndromes of hyperpituitarism.
*   **Non-functional (Silent) Adenomas:** Do not produce active hormones; these typically present later with symptoms related to local mass effect.

### Clinical Manifestations
The clinical presentation of a pituitary adenoma is driven by two main mechanisms: **local pressure effects** and **hormonal effects**.

#### 1. Local Pressure Effects (Mass Effect)
Expanding macroadenomas cause pressure atrophy of surrounding structures, producing the following manifestations:
*   **[[Optic Chiasm#Bitemporal Hemianopsia|Bitemporal hemianopsia]]:** Visual field defects resulting from upward extension of the tumor and subsequent compression of the [[optic chiasm]].
*   **[[Hypopituitarism]]:** Destruction or compression of the surrounding normal pituitary parenchyma leading to a global decrease in normal pituitary hormones.
*   **Headache:** Due to stretching of the meninges.
*   **Bony changes:** Erosion and enlargement of the sella turcica (the bony hollow in the sphenoid bone where the pituitary resides).
*   **Pituitary apoplexy:** An acute, life-threatening complication characterized by bleeding (haemorrhage) or infarction within the adenoma, which causes sudden symptom exacerbation.

#### 2. Hormonal Effects (Hyperpituitarism)
Functional tumors secrete excess hormones, leading to specific clinical syndromes depending on the cell of origin.

| Tumor Type | Hormone Secreted | Clinical Syndrome / Features |
| :--- | :--- | :--- |
| **Prolactinoma (Lactotroph adenoma)** | [[Prolactin]] (PRL) | *Most common functional adenoma*. <br> *Females:* Galactorrhea, [[amenorrhea]]. <br> *Males:* Decreased libido, headache. <br> *Treatment:* Surgically excised or medically managed with dopamine agonists (e.g., [[bromocriptine]], cabergoline). |
| **[[Somatotroph adenoma]]** | [[Growth Hormone]] (GH) | *Children:* [[Gigantism]] (increased linear bone growth before epiphyseal fusion). <br> *Adults:* [[Acromegaly]]. |
| **[[Corticotroph adenoma]]** | [[Adrenocorticotropic hormone]] (ACTH) | [[Cushing Syndrome\|Cushing's syndrome]] / Cushing's disease. |
| **Gonadotroph adenoma** | [[Follicle-stimulating hormone]] (FSH) & [[Luteinizing hormone]] (LH) | Usually rare and often non-functioning or silent. |
| **Thyrotroph adenoma** | [[Thyroid-stimulating hormone]] (TSH) | Rare cause of secondary [[Pathology/Jignotes/Endocrine System/Hyperthyroidism]]. |
| **Mixed Adenomas** | Multiple (e.g., GH & PRL) | Produce combined clinical features (e.g., mixed somatotroph-lactotroph adenoma). |
| **Null-cell adenoma / Oncocytoma** | None | Endocrinologically inactive; typically presents with mass effect. |

### Associated Genetic Syndromes
While most pituitary adenomas occur sporadically, they can manifest as part of a familial syndrome, most notably **[[Multiple Endocrine Neoplasia type 1]] (MEN-1)**.

> **Mnemonic for MEN-1 Syndrome (Wermer syndrome): The 3 P's**
> *   **P**ituitary adenoma
> *   **P**arathyroid hyperplasia/adenoma (causing [[hyperparathyroidism]])
> *   **P**ancreatic islet cell tumors (e.g., [[Zollinger-Ellison syndrome]])

### Morphologic Features

#### Gross Morphology
*   Appears as a spherical, soft, and encapsulated mass.
*   Ranges from tiny microscopic foci (microadenoma) to massive tumors (macroadenoma). 
*   May show areas of necrosis or haemorrhage, especially in large tumors or in cases of pituitary apoplexy.

> [!warning] Diagram Alert
> Gross anatomy showing a macroadenoma expanding out of the sella turcica and compressing the overlying optic chiasm

#### Microscopic Pathology (Histology)
*   On standard H&E staining, the tumor is composed predominantly of a single, monotonous population of normal anterior pituitary cell types: acidophils, [[basophils]], or chromophobes.
*   **Cellular Patterns:** The neoplastic cells generally display one of three distinct architectural patterns:
    1.  **Diffuse pattern:** Polygonal cells arranged in solid sheets with very scanty stroma.
    2.  **Sinusoidal pattern:** Columnar or fusiform cells arranged around a rich fibrovascular stroma.
    3.  **Papillary pattern:** Columnar or fusiform cells covering fibrovascular papillae.
*   **Ancillary Testing:** Because H&E staining characteristics (acidophilic/basophilic) are inadequate for identifying tumor functionality, definitive functional classification requires [[immunohistochemistry]]. Specific immunostains are directed against the respective [[peptide hormones]] (e.g., staining positive for PRL, GH, or ACTH) to confirm the adenoma type.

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
