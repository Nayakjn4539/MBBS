---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 61
---

# Serous Glands

### Definition and Functional Role
Serous glands are specialized [[exocrine glands]] designed to secrete a thin, protein-rich, watery fluid. These secretions are typically rich in enzymes (such as amylase) and antibacterial proteins (such as lysozyme) which play critical roles in digestion and mucosal protection.

### Microscopic Structure of the Serous Acinus
The fundamental secretory unit of a serous gland is the serous acinus (plural: acini). 
*   **Shape of Acinus:** Spherical (round in cross-section) or flask-shaped.
*   **Lumen:** The central lumen of a serous acinus is very narrow and small compared to that of a mucous acinus.
*   **Lining Cells:** The acinus is lined by pyramidal-shaped [[simple columnar epithelium]] or tall [[simple cuboidal epithelium]]. 
*   **Cellular Boundaries:** The lateral boundaries between adjacent serous cells are often indistinct under standard light microscopy.
*   **Myoepithelial Cells:** Stellate-shaped myoepithelial cells (basket cells) are situated between the epithelial cells and the basal lamina. Their contraction helps expel the serous secretions into the duct system.

### Staining Characteristics and Subcellular Organelles
Under standard Hematoxylin and Eosin staining (H&E), serous cells display a highly characteristic dual-staining pattern due to their intense protein-synthesizing activity:
*   **Nucleus:** The nucleus is spherical (rounded) and placed in the basal part of the cell.
*   **Basal Basophilia:** The basal region of the cell stains dark blue/purple (basophilic) with hematoxylin. This is due to the massive accumulation of rough endoplasmic reticulum (rER) required for active protein and enzyme synthesis.
*   **Apical Eosinophilia:** The apical region of the cell stains pink (eosinophilic) with eosin. This staining is attributed to a well-developed supranuclear Golgi complex and the accumulation of numerous apical secretory vesicles known as zymogen granules (containing inactive enzyme precursors).

> [!warning] Diagram Alert
> structure of a serous acinus showing pyramidal cells with basal rounded nuclei and apical zymogen granules

### Examples of Serous Glands
Pure serous glands are located in highly specific regions of the body where watery, enzyme-rich fluids are required:
1.  **[[Parotid gland]]:** The largest salivary gland; purely serous in adults.
2.  **Exocrine [[pancreas]]:** Secretes bicarbonate and enzyme-rich pancreatic juice.
3.  **[[Lacrimal gland]]:** Produces tears to lubricate and protect the eye.
4.  **von Ebner's glands:** Small lingual serous glands situated beneath the circumvallate papillae of the tongue. Their watery secretion washes away food particles from taste buds.

*Mnemonic to remember pure Serous Glands:* **P**aul **P**lays **L**oud **V**iolins
*   **P**arotid gland
*   **P**ancreas (exocrine)
*   **L**acrimal gland
*   **V**on Ebner's glands

### Comparative Histology: Serous vs. Mucous Acini
To correctly identify a serous gland in a histological section, it must be differentiated from a mucous gland.

| Feature | Serous Cells / Acini | Mucous Cells / Acini |
| :--- | :--- | :--- |
| **Cell Shape & Size** | Small pyramidal cells | Large pyramidal or columnar cells |
| **Acinus Size** | Smaller overall diameter | Larger overall diameter |
| **Lumen** | Narrow and small | Wider and prominent |
| **Nucleus** | Spherical (rounded), basally located | Flattened (compressed), pushed strictly against the [[basement membrane]] |
| **Cytoplasm (H&E)** | Basal basophilia and apical eosinophilia | Pale, empty, or foamy appearance |
| **Secretory Granules** | Zymogen granules (protein-rich) | Mucinogen granules (carbohydrate-rich, wash out during processing) |
| **Nature of Secretion** | Thin, watery, enzyme-rich | Thick, viscous, mucoid |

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
