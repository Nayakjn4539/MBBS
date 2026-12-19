---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 854
---

# Corticotroph Adenoma

### Definition
A corticotroph adenoma is a benign tumor of anterior pituitary cells. It is one of the most common functional pituitary tumors, responsible for the excessive elaboration of [[adrenocorticotropic hormone]]. 

### Pathogenesis and Pathophysiology
*   These tumors synthesize and secrete excess amounts of adrenocorticotropic hormone (ACTH).
*   Elevated ACTH levels continuously stimulate the [[adrenal cortex]] to overproduce [[glucocorticoids]].
*   The chronic state of hypercortisolism produced by an ACTH-secreting [[pituitary adenoma]] results in the classic clinical syndrome known as [[Cushing Syndrome|Cushing's syndrome]].

### Morphologic Features
**Gross Appearance**
*   The tumor forms a spherical, soft, and encapsulated mass within the anterior pituitary gland.
*   Because of their prominent hormonal effects, they are frequently discovered while still very small, often measuring less than 10 mm in size, classifying them as a microadenoma.

**Microscopic Appearance**
*   The neoplasm is composed of uniform polygonal cells that typically show features of [[basophils]] or chromophobes on routine H&E staining.
*   The cellular architecture can display one of three main patterns: a diffuse pattern composed of sheets of cells with scanty stroma, a sinusoidal pattern consisting of cells with a fibrovascular stroma, or a papillary pattern consisting of cells arranged about fibrovascular papillae.
*   [[immunohistochemistry]] is routinely used to functionally classify the tumor and reveals positive staining for adrenocorticotropic hormone within the tumor cells.

> [!warning] Diagram Alert
> Microscopic representation of a pituitary adenoma showing a sinusoidal growth pattern with monomorphic cells containing granular cytoplasm

### Clinical Manifestations
The clinical presentation is primarily driven by the hormonal effects of hypercortisolism, but local mass effects can occur if the tumor significantly enlarges.

**Hormonal Effects**
*   Patients characteristically develop Cushing's syndrome due to the excess production of glucocorticoids.
*   Systemic metabolic derangements often include secondary [[diabetes mellitus]].

**Mass Effects**
*   Although usually small, if a corticotroph adenoma grows into a macroadenoma, it can compress surrounding structures.
*   Compression of the [[optic chiasm]] classically results in [[Optic Chiasm#Bitemporal Hemianopsia|bitemporal hemianopsia]].
*   Compression of the normal pituitary tissue can lead to [[Hypopituitarism]], while stretching of the surrounding structures can cause severe headache.

### Differential Diagnosis
*   When evaluating a patient with ACTH-dependent hypercortisolism, the primary differential diagnosis is the ectopic production of ACTH by a non-pituitary tumor.
*   Ectopic ACTH production is a well-known [[paraneoplastic syndrome]] most frequently associated with small cell carcinoma of the [[lung]], as well as [[pancreatic carcinoma]] and neural tumors.
*   In contrast, ACTH-independent Cushing's syndrome may arise directly from primary adrenal lesions such as an adrenocortical adenoma or adrenocortical carcinoma.

### Mnemonic
To remember the major features and clinical consequences of a corticotroph adenoma, use the mnemonic **CUSHING**:
*   **C**entral obesity / **C**hromophobe adenoma
*   **U**rinary free cortisol elevated
*   **S**triae / **S**inusoidal pattern on microscopy
*   **H**ypertension / **H**emianopsia (bitemporal)
*   **I**mmunosuppression
*   **N**eoplasm of the pituitary
*   **G**lucose intolerance (diabetes mellitus)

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
