---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 967
---

# Non-Ossifying Fibroma

### Non-Ossifying Fibroma (NOF)

Also known as a Metaphyseal Fibrous Defect. It is categorized under Tumour-like Lesions of Bone rather than being classified as a true neoplasm. 

#### Terminology and Gross Pathology
*   **Size-based Nomenclature:**
    *   Smaller lesions that are less than 4 cm in diameter are generally granular and brown. 
    *   Larger lesions, specifically those measuring 5 to 10 cm in diameter, are clinically referred to as a Non-Ossifying Fibroma.
*   **Appearance:** Macroscopically, the lesion is characteristically **granular** and exhibits a **brown** coloration.

> [!warning] Diagram Alert
> Flowchart illustrating the size-based classification and gross appearance of a non-ossifying fibroma versus smaller cortical defects

#### Microscopic Features (Histopathology)
The histopathological evaluation reveals a highly characteristic cellular landscape composed of the following key features:
*   **Fibrous Tissue:** The lesion is primarily composed of cellular masses of benign fibrous tissue.
*   **Storiform Pattern:** The fibrous elements are classically arranged in a *cartwheel* or *storiform* architectural pattern.
*   **Multinucleate Osteoclast-like Giant Cells:** These prominent cells are profusely interspersed throughout the fibrous, storiform background.
*   **Haemosiderin-laden Macrophages:** Present in focal areas, which directly accounts for the macroscopic brown appearance of the tissue.
*   **Foam Cells:** Clusters of lipid-laden macrophages are a typical and characteristic finding in focal areas of the lesion.

> [!warning] Diagram Alert
> Microscopic drawing or photomicrograph showing spindle cells arranged in a storiform pattern with interspersed multinucleate osteoclast-like giant cells, haemosiderin-laden macrophages, and foam cells

#### High-Yield Summary Table

| Feature | Description |
| :--- | :--- |
| **Classification** | Tumour-like Lesions of Bone |
| **Gross Appearance** | Granular and brown mass, typically 5-10 cm in size |
| **Key Architectural Pattern** | Storiform Pattern |
| **Cellular Components** | Fibroblasts, Multinucleate Osteoclast-like Giant Cells, Foam Cells, Haemosiderin-laden Macrophages |

#### Memory Aid (Mnemonic)
To easily recall the cardinal histological features of a Non-Ossifying Fibroma, remember **NOF**:
*   **N**umerous giant cells (Multinucleate Osteoclast-like Giant Cells)
*   **O**ld blood pigment (Haemosiderin-laden Macrophages) & Oval Foam Cells
*   **F**ibrous tissue arranged in a Storiform Pattern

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
