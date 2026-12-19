---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 870
---

# Thyroglobulin

### Structure and Characteristics of Thyroglobulin

Thyroglobulin is a large, specialized glycoprotein that plays a central role in the synthesis and storage of [[thyroid hormones]].
*   **Molecular Weight:** Approximately 335,000 Daltons.
*   **Composition:** It is composed of two subunits and contains exactly 123 tyrosine residues, which are the essential building blocks for thyroid hormone synthesis.
*   **Location:** It is the major constituent of the colloid, a thick, viscous, proteinaceous solution that completely fills the lumen of the thyroid follicles.

### Synthesis and Secretion

The formation of thyroglobulin follows the typical secretory pathway of glandular cells:
1.  **Synthesis:** It is synthesized in the rough endoplasmic reticulum and packaged by the [[Golgi apparatus]] of the thyroid epithelial cells (thyrocytes).
2.  **Secretion:** The packaged molecules are secreted across the apical membrane into the follicular lumen via [[exocytosis]].
3.  **Regulation:** The synthesis of thyroglobulin is heavily upregulated by [[thyroid-stimulating hormone]] (TSH) from the anterior pituitary.

> [!warning] Diagram Alert
> flowchart illustrating the cellular synthesis of thyroglobulin in the endoplasmic reticulum to its exocytosis into the follicular lumen

### Role in Thyroid Hormone Synthesis

Thyroglobulin acts as a large structural scaffold where the actual synthesis of thyroid hormones takes place.

*   **Organification (Iodination):** Once inside the colloid, the enzyme [[thyroid peroxidase]] catalyzes the binding of oxidized [[iodine]] to the tyrosine residues embedded on the surface of the thyroglobulin molecule. 
    *   A single iodination forms monoiodotyrosine (MIT).
    *   A double iodination forms diiodotyrosine (DIT).
*   **Coupling Reaction:** The iodinated residues undergo a coupling process while still bound to the thyroglobulin backbone.
    *   **MIT + DIT** = [[triiodothyronine]] (T3).
    *   **DIT + DIT** = [[thyroxine]] (T4).
*   **Storage:** The newly formed T3 and T4 remain attached to thyroglobulin via peptide linkages, allowing the thyroid gland to store large quantities of inactive hormones for weeks to months.

### Hormone Release (Proteolysis)

Under normal physiological conditions, intact thyroglobulin does not enter the bloodstream in significant amounts. It must first be broken down to release the active hormones:
1.  **Endocytosis:** Upon stimulation by TSH, the apical surface of the thyrocytes sends out pseudopod extensions to engulf small portions of the colloid via pinocytosis (or macropinocytosis).
2.  **Lysosomal Fusion:** These endocytotic vesicles immediately fuse with intracellular [[lysosomes]] to form digestive vesicles.
3.  **Cleavage:** Multiple proteases within the vesicles digest the thyroglobulin molecule, liberating free thyroxine (T4) and triiodothyronine (T3).
4.  **Diffusion:** The free lipophilic hormones readily diffuse through the basal membrane of the thyrocyte and enter the surrounding capillaries.

### Recycling of Leftover Iodotyrosines

About three-quarters of the iodinated tyrosines on thyroglobulin never couple to form T3 or T4; they remain as MIT and DIT.
*   During the proteolytic digestion of thyroglobulin, these uncoupled MIT and DIT molecules are also freed into the cytoplasm.
*   They are not secreted into the blood. Instead, an intracellular enzyme called iodotyrosine deiodinase strips the iodine off them.
*   This highly efficient recycling mechanism ensures that iodine is reused within the gland for future thyroglobulin iodination.

### Clinical Significance

| Pathology/Condition | Relationship to Thyroglobulin |
| :--- | :--- |
| **[[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]]** | An autoimmune disease where the body produces destructive autoantibodies directed specifically against thyroglobulin (Anti-Tg) and thyroid peroxidase (Anti-TPO). This causes chronic inflammation, follicular destruction, and ultimately[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]. |
| **[[Congenital hypothyroidism]]** | Can be caused by an inherited defect in iodotyrosine deiodinase. This prevents the recycling of iodine from the degraded thyroglobulin, leading to severe iodine deficiency and failure to synthesize future hormones. |

**Mnemonic to Remember the Life Cycle of Thyroglobulin:**
*Think of the thyroglobulin cycle as a **S I C E P R** (Secreted Ice PR):*
*   **S**ynthesis (Made in ER/Golgi and exocytosed into colloid)
*   **I**odination (Organification by TPO)
*   **C**oupling (MIT and DIT form T3 and T4)
*   **E**ndocytosis (Re-entering the thyrocyte via pinocytosis)
*   **P**roteolysis (Lysosomal enzymes digest Tg)
*   **R**elease & **R**ecycle (T3/T4 enter blood; MIT/DIT get their iodine recycled)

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
