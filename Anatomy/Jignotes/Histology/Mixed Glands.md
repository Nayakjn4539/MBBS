---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 63
---

# Mixed Glands

### Definition and Core Concept
A mixed gland is a specialized glandular structure that produces and secretes both thick mucus and enzyme-rich watery secretions. The functional secretory unit of a mixed gland typically consists of a central mucous acinus combined with a peripheral cap of serous cells.

### Structural Features
*   **Mucous Acini:** The central portion of the secretory unit is formed by pyramidal-shaped mucous cells that secrete a thick, viscous mucoid product. 
*   **Serous Demilunes (Demilunes of Giannuzzi):** The serous cells form a distinct crescent-shaped cap over the convex, blind end of the mucous acini. 
*   **Canaliculi:** The superficially located serous cells pour their watery, protein-rich secretions into the central lumen of the mucous acinus through fine intercellular channels known as canaliculi.

> [!warning] Diagram Alert
> A histological cross-section of a mixed acinus showing central pale mucous cells capped by a darker, crescent-shaped serous demilune of Giannuzzi, with fine canaliculi leading to the central lumen

### The "New Concept" of Serous Demilunes (Preparation Artifact)
*   **Traditional View:** On standard H&E staining, the serous cells appear to be pushed to the periphery, forming the classic half-moon shape.
*   **Modern View (Rapid Freezing):** Recent histological evidence utilizing rapid freezing methods proves that the serous demilunes are actually a preparation artifact. During routine tissue processing, the mucinogen granules inside the mucous cells swell considerably, physically pushing the adjacent serous cells outward to produce the demilune appearance. In reality, both serous and mucous cells align side-by-side to border the same acinar lumen.

### Cellular Comparison in a Mixed Gland

| Feature | Serous Cells | Mucous Cells |
| :--- | :--- | :--- |
| **Size & Shape** | Small pyramidal cells. | Large pyramidal cells. |
| **H&E Staining** | Exhibits basal basophilia (due to abundant rough endoplasmic reticulum) and apical eosinophilia (due to zymogen granules). | Empty or foamy cytoplasm because mucinogen granules are washed out during tissue processing. |
| **Nucleus** | Rounded and centrally/basally placed. | Flattened, elongated, and pushed tightly against the basal lamina. |
| **Secretory Granules** | Zymogen granules (enzyme-rich). | Mucinogen granules (mucus-rich). |
| **Lumen Size** | Narrow. | Wider. |

> **Mnemonic:** 
> **S**erous cells are **S**erious (Round central nucleus, deeply stained with dark **S**ecretory granules). 
> **M**ucous cells are **M**ushy (Pale, empty-looking cytoplasm with a flattened, squished nucleus at the base).

### Supporting Structures
*   **Myoepithelial Cells (Basket Cells):** Star-shaped contractile cells situated between the glandular epithelium and the basal lamina. They contain actin filaments and contract to squeeze the acini, aiding in the expulsion of the mixed secretions into the duct system.
*   **Duct System:** Secretions pass from the acini into intercalated ducts, followed by striated ducts, and eventually into excretory ducts located in the interlobular connective tissue septa.

### Examples of Mixed Glands
*   **[[Submandibular Gland]]:** A classic mixed salivary gland that contains both serous and mucous acini, equipped with prominent serous demilunes.
*   **[[Sublingual Gland]]:** A predominantly mucous mixed gland, where the majority of the secretory units are mucous acini accompanied by serous demilunes.

### Applied Anatomy
*   **[[Sialolithiasis]] (Salivary Stones):** Because the submandibular gland contains a significant proportion of mucous acini, its mixed secretions are highly viscous. This increased viscosity makes the gland highly susceptible to the precipitation of salts and the subsequent formation of calculi (stones) within its duct system.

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
