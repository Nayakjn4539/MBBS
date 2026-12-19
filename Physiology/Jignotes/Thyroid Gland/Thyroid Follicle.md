---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 867
---

# Thyroid Follicle

### Structure of the Thyroid Follicle
* The thyroid follicle (also known as acini or [[alveoli]]) is the fundamental structural and functional unit of the thyroid gland.
* It is a spherical structure measuring approximately 200 to 300 Âµm in diameter.
* **Epithelial Lining:** Formed by a single, continuous layer of thyroid epithelial cells (also known as thyrocytes).
  * These cells rest on a basal lamina that separates them from the highly vascularized surrounding tissue.
  * The apical surface of the thyrocytes faces the central lumen and features numerous [[microvilli]] that project into the luminal space.
* **Follicular Lumen:** The central cavity of the follicle is filled with a thick, viscous, gel-like proteinaceous solution called colloid.
  * Colloid is predominantly composed of [[thyroglobulin]], a large glycoprotein (molecular weight ~335,000) that serves as a scaffold and storage site for [[thyroid hormones]].
* **Surrounding Structures:**
  * A rich network of fenestrated capillaries completely surrounds each follicle, providing an extensive blood supply for nutrient delivery and rapid hormone uptake into the systemic circulation.
  * [[Parafollicular cells]] (also called C cells) are interspersed between the follicles or located in the interstitial spaces. They are distinct from thyrocytes and are responsible for the secretion of [[calcitonin]].

> [!warning] Diagram Alert
> cross section of a thyroid follicle showing the cuboidal epithelial cells colloid lumen c cells and surrounding fenestrated capillaries

### Histological States of the Thyroid Follicle
The morphologic appearance of the thyroid follicle strongly correlates with its functional activity. The metabolic state of the gland dictates the shape of the [[Simple diffusion|epithelial cells]] and the volume of the luminal colloid.

| Feature | Active Thyroid Follicle | Inactive (Resting) Thyroid Follicle |
| :--- | :--- | :--- |
| **Follicle Size** | Small | Large and distended |
| **Epithelial Cells** | Tall cuboidal epithelial cells or columnar epithelial cells | Flattened (squamous-like) epithelium |
| **Colloid Volume** | Scant (depleted due to active utilization) | Abundant and thick |
| **Reabsorption Lacunae**| Numerous (punched-out, clear areas at the periphery of the colloid) | Rare or absent |

**Mnemonic:**
To remember the active state of a follicle, think **ACT**:
**A**ctive = **C**olumnar/Cuboidal cells + **T**hin (scant) colloid.

### Subcellular Features of the Thyrocyte
The thyrocyte is a highly specialized protein-secreting and hormone-processing cell. Important ultrastructural features include:
* **Rough endoplasmic reticulum (RER) & [[Golgi apparatus]]:** Highly developed and prominent for the continuous synthesis and packaging of thyroglobulin.
* **Secretory granules:** Contain newly synthesized thyroglobulin migrating toward the apical membrane for exocytosis into the colloid.
* **[[Lysosomes]]:** Essential for the proteolytic cleavage of endocytosed colloid. They fuse with colloid-containing endocytic vacuoles to release free [[thyroxine]] (T4) and [[triiodothyronine]] (T3).
* **Apical Membrane Proteins:** Houses crucial transport and enzymatic machinery, such as the chloride-iodide exchanger ([[pendrin]]) and [[thyroid peroxidase]] (TPO), which catalyzes the oxidation of iodide and organification of thyroglobulin.
* **Basolateral Membrane Proteins:** Contains the [[sodium-iodide symporter]] (NIS), which actively traps iodide from the bloodstream into the cell against its electrical and chemical concentration gradient.

### Core Functions of the Thyroid Follicle
1. **Iodide Trapping:** Extracts inorganic iodide from the surrounding fenestrated capillaries via the NIS on the basolateral membrane.
2. **Thyroglobulin Synthesis:** Manufactures and secretes thyroglobulin into the follicular lumen.
3. **Organification and Coupling:** Binds oxidized [[iodine]] to tyrosine residues on the thyroglobulin molecule at the apical border (forming monoiodotyrosine and diiodotyrosine), which then couple to form T3 and T4.
4. **Storage:** Maintains a large extracellular reservoir of pre-formed thyroid hormones stored within the luminal colloid (typically enough to supply the body's normal metabolic needs for several months).
5. **Secretion:** Upon stimulation by [[thyroid-stimulating hormone]] (TSH), the apical membrane forms pseudopods that engulf the colloid (visible histologically as reabsorption lacunae). The endocytosed colloid is digested by lysosomes to liberate active thyroid hormones into the bloodstream.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
