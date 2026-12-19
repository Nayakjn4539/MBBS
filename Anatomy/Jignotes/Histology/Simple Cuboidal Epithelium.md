---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 47
---

# Simple Cuboidal Epithelium

### General Features and Morphology

Simple cuboidal epithelium is composed of a single layer of cells that rest on a [[basement membrane]]. The structural characteristics of this tissue include:
*   **Dimensions:** The cells have approximately equal width and height, appearing cube-shaped in a vertical or transverse section. 
*   **Surface View:** When viewed from the free surface, the cells appear polygonal or hexagonal in shape.
*   **Nucleus:** The [[nucleus]] is characteristically rounded and is located centrally within each cell. Because the width of the cells is uniform, the nuclei are seen equally spaced in a single row.
*   **Cytoplasm:** The [[cytoplasm]] typically stains pink (eosinophilic). It contains the necessary cellular machinery for protein synthesis, but lacks a well-developed [[Golgi apparatus]] for the extensive storage of these synthesized substances.

> [!warning] Diagram Alert
> cross section and surface view of simple cuboidal epithelium showing central round nuclei and equal cell height and width

### Primary Functions

The structural properties of simple cuboidal epithelium make it highly specialized for:
*   **Secretion:** Producing and releasing substances, such as hormones or sweat.
*   **Absorption:** Taking up nutrients or fluids, heavily utilized in the renal system.
*   **Excretion:** Removing waste products from the body.

### Key Anatomical Locations

Simple cuboidal epithelium is distributed throughout various organs and duct systems in the body. 

| Organ/Structure | Specific Location / Characteristics |
| :--- | :--- |
| **[[Thyroid gland]]** | Lines the thyroid follicles. |
| **[[Kidney]]** | Lines multiple tubules including the [[proximal convoluted tubule]] (which features a brush border of microvilli), the [[distal convoluted tubule]], the thick ascending limb of the [[loop of Henle]], and the collecting tubules. |
| **[[Ovary]]** | Covers the surface of the ovary, where it is classically referred to as the germinal epithelium. |
| **[[Central Nervous System]]** | Lines the choroid plexuses, playing a role in the production of [[cerebrospinal fluid]]. |
| **Eye** | Found on the inner surface of the [[lens]] and forms the pigmented cell layer of the [[retina]]. |
| **[[Exocrine glands]]** | Lines the smaller ducts of various exocrine glands. Also lines the secretory part (fundus/body) of eccrine sweat glands. |
| **Reproductive system** | Lines the duct of Bartholin gland. It also forms the single cellular layer of the [[amnion]] covering the umbilical cord and fetal structures. |
| **Respiratory tract** | Found lining the respiratory bronchiole alongside columnar cells. |

### Mnemonic for Major Locations

To easily remember the most high-yield exam locations for simple cuboidal epithelium, use the mnemonic **TOK**:
*   **T** - Thyroid follicles
*   **O** - Ovary (surface covering)
*   **K** - Kidney tubules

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
