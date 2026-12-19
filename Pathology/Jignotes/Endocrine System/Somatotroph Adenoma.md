---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 853
---

# Somatotroph Adenoma

### Definition and Etiology
A **Somatotroph adenoma** is a benign, functional [[pituitary adenoma]] arising from the anterior pituitary gland that secretes an excess of [[growth hormone]] (GH). 
*   **Pure somatotroph adenomas** account for approximately 5% of all [[Pituitary Gland#Pituitary Adenomas|pituitary adenomas]].
*   **Mixed somatotroph-lactotroph adenomas** account for another 5% of cases and are characterized by the dual secretion of both growth hormone and [[prolactin]] (PRL).
*   These tumors can occur sporadically or as part of inherited genetic syndromes, most notably **[[Multiple Endocrine Neoplasia Type 1]]** (MEN I), which is characterized by the triad of pituitary adenomas, parathyroid hyperplasia, and pancreatic islet tumors.

> [!warning] Diagram Alert
> flowchart illustrating the hypothalamic-pituitary axis showing normal growth hormone regulation versus autonomous secretion by a somatotroph adenoma

### Morphologic Features
The pathology of a somatotroph adenoma involves distinct macroscopic and microscopic features typical of pituitary adenomas:

**Gross Morphology**
*   They form soft, spherical, and encapsulated masses within the sella turcica.
*   Depending on their size at the time of diagnosis, they are classified as **microadenomas** (less than 10 mm in diameter) or **macroadenomas** (greater than 10 mm in diameter).

**Microscopic Features**
*   **Cellular Pattern:** The neoplastic cells typically display a uniform, monotonous appearance. They arrange themselves in one of three classic architectures: a *diffuse pattern* (solid sheets of cells with scanty stroma), a *sinusoidal pattern* (columnar/fusiform cells surrounding a fibrovascular stroma), or a *papillary pattern*.
*   **Staining Characteristics:** On routine Hematoxylin & Eosin (H&E) staining, the tumor is composed of **acidophil cells**. 
*   **Immunohistochemistry:** The functional classification is definitively confirmed by applying specific immunostains against the hormone products, which will vividly highlight intracellular growth hormone.

### Clinical Manifestations
The clinical presentation of a somatotroph adenoma depends entirely on the patient's age at the onset of excess growth hormone secretion, as well as the physical size of the tumor.

**1. Hormonal Effects (Hyperpituitarism)**
*   **[[Gigantism]]:** If the adenoma develops in children *before* the closure of the epiphyseal plates, the excess GH stimulates massive, unregulated linear bone growth.
*   **[[Acromegaly]]:** If the adenoma develops in adults *after* the epiphyses have fused, the linear bone growth is halted, resulting instead in acromegaly. (Please note: While the sources do not detail the extensive facial and extremity changes of acromegaly, independent medical verification will confirm it classically presents with enlarged hands, feet, and coarse facial features).
*   **[[Diabetes Mellitus]]:** Excess growth hormone has anti-insulin properties. Therefore, acromegaly is a well-documented cause of secondary diabetes mellitus.
*   **Mixed Secretion Symptoms:** If the tumor is a mixed somatotroph-lactotroph adenoma, the patient will additionally suffer from [[Erectile Dysfunction|hypogonadism]] and galactorrhoea due to the co-secretion of prolactin.

**2. Mass Effects (Local Compression)**
Non-functional and functional pituitary adenomas alike can compress critical local structures as they expand beyond the sella turcica.
*   **[[Optic Chiasm]] Compression:** Results in **[[Optic Chiasm#Bitemporal Hemianopsia|bitemporal hemianopsia]]** (loss of the outer visual fields).
*   **Normal Pituitary Compression:** Expansion can destroy the adjacent normal pituitary parenchyma, leading to **[[Hypopituitarism]]**.
*   **Dural Stretching:** Expansion often leads to severe **headache**.
*   **Pituitary Apoplexy:** Acute bleeding into the adenoma can cause rapid enlargement and sudden, severe symptoms.

*Mnemonic to remember the Mass Effects of Pituitary Tumors:*
> **O**h **P**lease **H**elp!
> **O**ptic chiasm compression (Bitemporal hemianopsia)
> **P**ituitary tissue destruction (Hypopituitarism)
> **H**eadache / Hemorrhage (Pituitary apoplexy)

### Classification of Common Pituitary Adenomas
| Functional Type | Frequency | Hormone Produced | Clinical Syndrome |
| :--- | :--- | :--- | :--- |
| [[Lactotroph adenoma]] | 20-30% | PRL | Hypogonadism, galactorrhoea |
| **Somatotroph adenoma** | **5%** | **GH** | **Acromegaly / Gigantism** |
| **Mixed somatotroph-lactotroph adenoma** | **5%** | **PRL, GH** | **Acromegaly, hypogonadism, galactorrhoea** |
| [[Corticotroph adenoma]] | 10-15% | ACTH | [[Cushing Syndrome\|Cushing's syndrome]] |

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
