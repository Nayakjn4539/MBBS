---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 868
---

### Colloid of the Thyroid Gland

The colloid is a thick, viscous, gel-like proteinaceous solution that completely fills the central lumen of the thyroid follicles (also known as acini or [[alveoli]]). It is entirely surrounded by a single layer of thyroid epithelial cells (or thyrocytes). 

#### Composition
*   **[[Thyroglobulin]]:** The predominant constituent of the colloid is thyroglobulin, a massive glycoprotein (660 kDa). 
*   **Stored Hormones:** The colloid holds newly synthesized [[thyroid hormones]], specifically [[thyroxine]] (T4) and [[triiodothyronine]] (T3), which remain peptide-bound to the thyroglobulin molecule until they are required by the body.

#### Functional Significance
The colloid serves as the primary extracellular storage site and structural scaffold for the synthesis of thyroid hormones.
1.  **Iodination and Coupling:** Once iodide is transported into the follicular lumen and oxidized to [[iodine]], it reacts with the tyrosine residues exposed on the surface of the thyroglobulin molecules residing within the colloid.
2.  **Reservoir:** It acts as a vast reservoir of stored thyroid hormones, allowing the thyroid gland to maintain a steady supply of hormones even if dietary iodine fluctuates.

#### Dynamic Histological Changes
The physical appearance and volume of the colloid are highly dynamic and change depending on the functional state of the thyroid gland:

| Glandular State | Epithelial Cell Shape | Colloid Appearance |
| :--- | :--- | :--- |
| **Inactive Gland** | Flattened | Colloid is extremely abundant; thyroid follicles become enlarged and distended. |
| **Active Gland** | Cuboidal epithelial cells or Columnar | Colloid is reduced in volume; thyroid follicles are smaller. Pale, punched-out areas called **reabsorption lacunae** appear at the periphery, indicating active uptake of colloid by the thyrocytes. |

#### Role in Hormone Release (Endocytosis)
When the thyroid gland is stimulated (e.g., by [[thyroid-stimulating hormone]] or TSH), the colloid must be reabsorbed to release the active hormones into the bloodstream:
1.  **Pseudopod Extension:** The apical surfaces of the thyrocytes send out pseudopod extensions that engulf small portions of the colloid.
2.  **Pinocytosis:** The engulfed colloid forms pinocytic vesicles (or endocytic vacuoles) that are brought into the cell's cytoplasm.
3.  **Digestion:** [[Lysosomes]] immediately fuse with these vesicles, creating digestive vesicles. Multiple proteases digest the thyroglobulin backbone.
4.  **Release:** Free thyroxine and triiodothyronine are cleaved from the thyroglobulin and diffuse through the basal membrane of the thyrocyte into the surrounding capillaries.

> [!warning] Diagram Alert
> Histological drawing comparing an inactive thyroid follicle (large lumen, abundant colloid, flattened cells) with an active thyroid follicle (cuboidal/columnar cells, scant colloid, prominent reabsorption lacunae)

> **Mnemonic for Colloid Characteristics:**
> **C-O-L-L-O-I-D**
> **C**entral lumen location
> **O**rganification of iodine occurs here
> **L**arge glycoprotein scaffold
> **L**acunae form when active
> **O**utside the cell (extracellular storage)
> **I**nactive gland = abundant amount
> **D**igested by lysosomes after uptake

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
