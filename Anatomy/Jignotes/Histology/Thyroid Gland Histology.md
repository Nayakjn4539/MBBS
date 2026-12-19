---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 150
---
# Thyroid Gland Histology
![](https://digitalhistology.org/wp-content/uploads/2018/04/Or.Endo_.Thy-1.jpg)
For Detailed Histological Analysis Visit [Thyroid Gland Histology](https://digitalhistology.org/organs-systems/endocrine/organs/thyroid/thyroid-1/)
### Stroma and Connective Tissue Framework

The [[thyroid gland]] is enveloped by a thin connective tissue fibrous capsule. 
*   **Septa:** Connective tissue septa extend inwards from the capsule, dividing the glandular parenchyma into numerous poorly defined lobules. 
*   **Vascularity:** The interfollicular connective tissue stroma contains dense plexuses of fenestrated capillaries, extensive lymphatic networks, and sympathetic nerve fibers that supply the arterioles and capillaries.

> [!warning] Diagram Alert
> microscopic structure of thyroid gland showing thyroid follicles lined by follicular cells, enclosed colloid, and parafollicular cells in the interfollicular spaces

### Parenchyma of the Thyroid Gland

The parenchyma is primarily organized into spherical masses known as thyroid follicles (0.2–1.0 mm in diameter), which serve as the structural and functional units of the gland.
#### 1. Thyroid Follicles
*   Each follicle consists of a single layer of epithelial cells resting on a basal lamina. 
*   The central lumen of the follicle is completely filled with a homogenous, gelatinous substance called colloid.
*   The thyroid gland is unique because it is the only endocrine gland that stores its secretory products extracellularly (within the follicular lumen) rather than intracellularly.

#### 2. Follicular Cells (Principal Cells)
*   **Morphology:** They are simple epithelial cells that vary in shape (from squamous to columnar) depending on the functional state of the gland.
*   **Ultrastructure:** Under electron microscopy, they exhibit abundant rough endoplasmic reticulum (resulting in basal basophilia), a well-developed Golgi apparatus (apical eosinophilia), and numerous apical secretory vesicles. 
*   **Function:** They synthesize and secrete [[thyroxine]] (T4) and [[triiodothyronine]] (T3), which regulate the basal metabolic rate (BMR) and facilitate somatic and psychic growth. 

#### 3. Colloid
*   **Composition:** It consists almost entirely of [[thyroglobulin]], an iodinated glycoprotein that serves as an inactive storage form of [[thyroid hormones]]. 
*   **Storage Capacity:** Sufficient thyroglobulin is stored extracellularly to regulate the body's metabolic activity for up to 3 months.
*   **Staining Properties:** It is highly eosinophilic (stains pink with H&E) and stains dark magenta with Periodic acid-Schiff stain (PAS positive). 
*   **Scalloping:** In highly active glands, the edges of the colloid exhibit a moth-eaten or scalloped appearance due to the active reabsorption of colloid by the follicular cells.

#### 4. Parafollicular Cells (C-Cells or Light Cells)
*   **Location:** They lie singly or in small clusters either within the follicular epithelium (between the follicular cells and the basal lamina) or in the interfollicular stroma. They **do not** reach the follicular lumen.
*   **Morphology:** They are larger, pale-staining cells (clear cells) with eccentric nuclei. They are difficult to identify using standard light microscopy without special stains.
*   **Characteristics:** They belong to the APUD system (Amine Precursor Uptake and Decarboxylation).
*   **Function:** They secrete the peptide hormone [[calcitonin]] (thyrocalcitonin), which lowers blood calcium levels by inhibiting bone resorption. 

*Mnemonic for Thyroid Cells:* 
*   **F**ollicular cells **F**uel the body (Basal Metabolic Rate).
*   **C** cells control **C**alcium via **C**alcitonin ("Calcitonin keeps Calcium in the bones").

### Histological States of Thyroid Activity

The histological appearance of the thyroid follicles is highly dynamic and reflects the functional status of the gland. 

| Feature | Resting / Inactive Follicle | Active / Secretory Follicle |
| :--- | :--- | :--- |
| **Epithelium Shape** | Simple squamous (flat) | Simple cuboidal to low columnar |
| **Nucleus** | Flattened | Large and vesicular |
| **Amount of Colloid** | Abundant and distended | Scanty / Reduced |
| **Colloid Edges** | Smooth and intact | Moth-eaten / Scalloped edges |

### Embryological Origins of Thyroid Histology

*   **Follicular cells:** Develop from the thyroglossal duct (an endodermal downgrowth from the primitive pharynx at the foramen caecum).
*   **[[Parafollicular cells]]:** Derived from the [[neural crest cells]] via the ultimobranchial body (ventral part of the 4th pharyngeal pouch).

### Clinical Correlates & Histopathology

*   **Graves' disease (Hyperthyroidism):** The follicular cells become tall columnar and highly active. The epithelium is hyperplastic and thrown into small papillae that project into the follicular lumen. The colloid becomes heavily scalloped and depleted. 
*   **[[Hashimoto thyroiditis]]:** An autoimmune condition characterized by dense infiltration of the thyroid tissue by [[lymphocytes]] and plasma cells. The lymphocytes often organize into prominent lymphoid follicles with germinal centers, gradually destroying the normal thyroid architecture.
*   **Medullary thyroid carcinoma (MTC):** A rare malignancy arising from the parafollicular cells (C-cells). It can be familial and is associated with Multiple Endocrine Neoplasia type 2A (MEN2A syndrome). Diagnosis and follow-up are aided by monitoring serum calcitonin levels.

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
