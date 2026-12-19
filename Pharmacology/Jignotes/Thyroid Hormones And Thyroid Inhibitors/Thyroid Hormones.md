---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 237
---

# Thyroid Hormones

### Thyroid Hormones (Biosynthesis, Secretion, and Regulation)

The [[Thyroid Gland]] produces two main active hormones that are essential for normal growth, neurodevelopment, and metabolic homeostasis:
*   **[[Thyroxine]] (T4):** The major circulating pro-hormone, produced in higher quantities.
*   **[[Triiodothyronine]] (T3):** The highly active form of the hormone, primarily generated in peripheral tissues.

#### Biosynthesis of Thyroid Hormones
The synthesis of thyroid hormones takes place in the Thyroid Follicular Cells and the adjacent extracellular Thyroid Colloid. 

> **Mnemonic for Biosynthesis steps:** 
> **I** **O**nly **O**rder **C**old **S**weets 
> (* **I**odide trapping, **O**xidation, **O**rganification, **C**oupling, **S**ecretion *)

1. **[[Iodide Trapping]] (Uptake):**
    * Active transport of Iodide (I-) from the blood into the Follicular Cell.
    * Mediated by the basolateral **[[Sodium-Iodide Symporter]] (NIS)**.
2. **Oxidation:**
    * Iodide is oxidized to highly reactive [[Iodine]] (I2) or Iodinium (I+) at the apical membrane.
    * Catalyzed by the enzyme **[[Thyroid Peroxidase]]**.
3. **[[Organification]] (Iodination):**
    * The reactive Iodine binds to tyrosine residues on the large storage glycoprotein **[[Thyroglobulin]]**.
    * Forms **Monoiodotyrosine (MIT)** and **Diiodotyrosine (DIT)**.
    * Catalyzed by **Thyroid Peroxidase**.
4. **Coupling:**
    * The iodotyrosine residues undergo an oxidative coupling reaction (catalyzed by **Thyroid Peroxidase**).
    * MIT + DIT $\rightarrow$ **Triiodothyronine (T3)**
    * DIT + DIT $\rightarrow$ **Thyroxine (T4)**
    * *Note:* Normally, much more T4 than T3 is formed. However, during Iodine Deficiency, relatively more MIT is available, increasing the proportion of T3 formed to maximize metabolic efficiency.

> [!warning] Diagram Alert
> Flowchart detailing the steps of thyroid hormone biosynthesis within the thyroid follicle, indicating the sites of action of various antithyroid drugs

#### Storage, Secretion, and Peripheral Conversion

*   **Storage:** The newly formed T3 and T4 remain attached to Thyroglobulin and are stored extracellularly in the follicular lumen as **Thyroid Colloid**. The Thyroid Gland is unique in storing large quantities of hormone precursor in this manner.
*   **Secretion:**
    *   Upon stimulation by **[[Thyroid-Stimulating Hormone]] (TSH)**, the Follicular Cells engulf the Thyroid Colloid via endocytosis.
    *   Inside the cell, **Lysosomal Proteases** cleave T4 and T3 from Thyroglobulin.
    *   Free T4 and T3 are secreted into the systemic circulation. The normal human thyroid secretes 60-90 Âµg of T4 and 10-30 Âµg of T3 daily.
    *   Remaining MIT and DIT are deiodinated to recycle Iodide.
*   **Peripheral Conversion:**
    *   T4 acts largely as a pro-hormone.
    *   In peripheral tissues (especially the Liver and [[Kidney]]), roughly one-third of T4 is converted to the highly active T3 by the enzyme **Iodothyronine Deiodinase** (Types D1 and D2).
    *   T4 can also be converted to the inactive metabolite **Reverse T3 (rT3)** by type D3 deiodinase.

#### Regulation of Thyroid Function
Thyroid function is strictly regulated by the **Hypothalamic-Pituitary-Thyroid Axis** and intrinsic autoregulatory mechanisms.

> [!warning] Diagram Alert
> Schematic of the Hypothalamic-Pituitary-Thyroid Axis demonstrating positive stimulation from TRH/TSH and negative feedback by free T3/T4

1. **Central Regulation (The HPT Axis):**
    *   **Hypothalamus:** Secretes **[[Thyrotropin-Releasing Hormone]] (TRH)**.
    *   **Anterior Pituitary:** TRH stimulates the release of **Thyroid-Stimulating Hormone (TSH)**.
    *   **Thyroid Gland:** TSH binds to [[G Proteins|G protein-coupled receptors]] on follicular cells, primarily activating the cAMP Pathway (and the Gq-PLC pathway at higher concentrations), which stimulates *all steps* of thyroid hormone synthesis (iodide trapping, oxidation, coupling, endocytosis, and proteolysis).
2. **Negative Feedback:**
    *   Elevated circulating levels of free T3 and T4 exert powerful negative feedback on both the Anterior Pituitary (decreasing TSH release) and the Hypothalamus (decreasing TRH release).
3. **Autoregulation by Iodine:**
    *   Adequate Iodine intake is essential for hormone synthesis.
    *   However, acutely high levels of Iodine paradoxically inhibit T4 synthesis and release (a protective mechanism known as the Wolff-Chaikoff effect).

#### Transport in Blood
More than 99% of T4 and T3 circulate tightly bound to plasma proteins, primarily **[[Thyroxine-Binding Globulin]] (TBG)**, as well as Transthyretin and [[Albumin]]. *Only the free (unbound) hormone is metabolically active* and responsible for the physiological effects and negative feedback mechanism.

#### Pharmacological Inhibitors of Thyroid Function

| Step Inhibited | Drug Class / Specific Agent | Mechanism of Action |
| :--- | :--- | :--- |
| **Iodide Trapping** | Ionic Inhibitors (Thiocyanate, Perchlorate, Nitrates) | Competitively block the **Sodium-Iodide Symporter (NIS)** |
| **Oxidation, Organification & Coupling** | Thioamides (Propylthiouracil, Methimazole, Carbimazole) | Inhibit the enzyme **Thyroid Peroxidase (TPO)** |
| **Hormone Release** | Iodine (high doses), Potassium Iodide | Inhibit endocytosis and Proteolysis of Thyroglobulin |
| **Peripheral Conversion (T4 to T3)** | Propylthiouracil, Propranolol, [[Glucocorticoids]] | Inhibit **Iodothyronine Deiodinase** in peripheral tissues |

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
