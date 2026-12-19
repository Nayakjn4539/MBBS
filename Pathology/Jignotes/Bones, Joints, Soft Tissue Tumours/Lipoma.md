---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 983
---

# Lipoma

### Definition and Overview
A **lipoma** is the most common soft tissue tumour encountered in clinical practice. It is a benign neoplasm of mesenchymal origin that arises from mature adipose cells (fat cells). As per the standard nomenclature of mesenchymal tumours, the suffix "-oma" is attached to the cell of origin to denote its benign nature.

### Epidemiology and Common Sites
*   **Age of Onset:** Most frequently occurs in adulthood; it is very rare in children.
*   **Location:** Lipomas are predominantly found in the subcutaneous tissue. The most common anatomic sites of involvement are the:
    *   Neck
    *   Back
    *   Shoulder

### Clinical Behavior
*   Lipomas typically present as slow-growing, painless, and mobile subcutaneous masses.
*   They are universally benign. A lipoma *rarely ever* undergoes malignant transformation into a [[liposarcoma]].

> [!warning] Diagram Alert
> Illustration showing the anatomical distribution of common lipomas on the human back and neck

### Morphologic Features
The diagnosis of a lipoma is readily established by its characteristic macroscopic and microscopic pathology.

#### Gross Appearance
*   **Shape:** Usually a small, round to oval encapsulated mass.
*   **Cut Surface:** The sectioned surface is characteristically **soft, lobulated, yellowish-orange**, and **greasy** in appearance.

#### Microscopic Features
*   **Cellular Composition:** The tumour is composed entirely of lobules of mature adipose cells.
*   **Stroma:** The lobules of fat cells are separated by delicate fibrous septa.
*   **Border:** The entire neoplastic mass is surrounded by a thin fibrous capsule, separating it from the surrounding normal tissue.

> [!warning] Diagram Alert
> Microscopic view of a lipoma demonstrating lobules of mature adipose cells separated by thin fibrous septa and enclosed by a fibrous capsule

### Histological Variants of Lipoma
While the conventional lipoma is composed solely of fat, it can sometimes present as an admixture with other tissue components. These morphological variants are important to identify, as some may mimic malignant lesions. 

| Variant | Distinguishing Histological Feature | Clinical Note |
| :--- | :--- | :--- |
| **Fibrolipoma** | Admixture of mature fat with abundant fibrous tissue | Common benign variant |
| **Angiolipoma** | Combination of mature fat with proliferating [[blood vessels]] | Often presents as a painful subcutaneous nodule |
| **Myelolipoma** | Admixture of mature fat with bone marrow elements | Frequently discovered as an incidental finding in the [[Adrenal Glands - Anatomy and Physiology\|adrenal glands]] |
| **Infiltrating lipoma** (or **Intramuscular lipoma**) | Benign adipose tissue that infiltrates into adjacent striated muscle | Lacks a well-defined capsule, mimicking invasive growth |
| **Spindle cell lipoma** | Adipocytes mixed with uniform spindle cells | Uncommon benign variant |
| **Pleomorphic lipoma** (or **Atypical lipoma**) | Displays cellular pleomorphism and floret-like giant cells | *Diagnostic Challenge:* May be extremely difficult to distinguish histologically from a well-differentiated liposarcoma |

### Mnemonic for Lipoma Variants
To remember the rare and common admixtures/variants of lipomas, use the mnemonic **"FAMOUS"**:
*   **F** - **Fibrolipoma** (Fat + Fibrous tissue)
*   **A** - **Angiolipoma** (Fat + Blood vessels)
*   **M** - **Myelolipoma** (Fat + Bone marrow elements)
*   **O** - **O**ur ordinary **Lipoma** (Classic type)
*   **U** - **U**nder muscle (**Intramuscular lipoma** / Infiltrating lipoma)
*   **S** - **Spindle cell lipoma** / Pleomorphic lipoma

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
