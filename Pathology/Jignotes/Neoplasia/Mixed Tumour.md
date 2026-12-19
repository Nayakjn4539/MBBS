---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 205
---

# Mixed Tumour

### Definition of Mixed Tumours

A mixed tumour is a specific type of neoplasm characterized by the divergent differentiation of a single line of parenchymal cells into more than one cell type. 
*   These tumours are typically derived from a single germ cell layer.
*   The entire neoplastic population originates from a single clone capable of producing multiple, morphologically distinct cell lineages (usually an epithelial component and a mesenchymal or stromal component).

> [!warning] Diagram Alert
> Flowchart demonstrating a single neoplastic clone (e.g., ductal reserve cell) undergoing divergent differentiation into both epithelial cells and myoepithelial/stromal elements.

### Pathogenesis and Cellular Origin

The underlying mechanism of a mixed tumour involves a single progenitor cell that possesses the potential to differentiate along two distinct morphological paths.
*   **Classic Example**: In the salivary gland, the progenitor cell (which can be either a myoepithelial cell or a ductal reserve cell) gives rise to both [[Simple diffusion|epithelial cells]] and myoepithelial cells. 
*   The resulting myoepithelial elements can further exhibit mesenchymal-like characteristics, producing stromal elements such as cartilage and bone.

### Classification and Examples

Like other neoplasms, mixed tumours are classified into benign and malignant categories based on their biologic behaviour, tissue invasion, and metastatic potential.

#### 1. Benign Mixed Tumours
*   **[[Pleomorphic adenoma]]**: This is the most common example of a benign mixed tumour of salivary gland origin.
*   **Microscopic Features**: It is characterized by small nests of epithelial cells interspersed within a myxoid stroma that frequently forms mature cartilage and bone.

#### 2. Malignant Mixed Tumours
Malignant mixed tumours exhibit the aggressive features of cancer and are named based on their constituent malignant cells. In the salivary gland, the term **malignant mixed salivary tumour** comprises three distinct clinicopathologic entities:
1.  **Carcinoma ex pleomorphic adenoma**: A carcinoma that arises secondary to a pre-existing benign pleomorphic adenoma.
2.  **[[Carcinosarcoma]]**: A rare, highly aggressive malignant tumour that shows a true mixture of both carcinomatous elements (malignant epithelium) and sarcomatous elements (malignant stroma).
3.  **Metastasising mixed salivary tumour**: A rare entity where a morphologically benign-appearing mixed tumour produces metastatic deposits at distant sites.

### Comparison with Teratomas

While standard mixed tumours arise from a single germ layer, **[[teratomas]]** are a special category of mixed tumours derived from cells capable of differentiating into multiple germ cell layers.

| Feature | Mixed Tumour | Teratoma |
| :--- | :--- | :--- |
| **Cell of Origin** | Single clone derived from one germ cell layer. | Totipotent germ cells (normally found in gonads or midline embryonic rests). |
| **Differentiation** | Divergent differentiation along two lineages (e.g., epithelial and stromal). | Differentiates into recognizable mature or immature tissues representing *more than one* germ cell layer (ectoderm, mesoderm, endoderm). |
| **Benign Counterparts** | Pleomorphic adenoma. | Mature teratoma (also known as a [[dermoid cyst]]). |
| **Malignant Counterparts**| Carcinoma ex pleomorphic adenoma, Carcinosarcoma. | Immature teratoma. |

**Mnemonic to remember the difference:**
*   **M**ixed tumours **M**ingle two cell types from **ONE** layer.
*   **T**eratomas have **T**hree layers from **T**otipotent cells.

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
