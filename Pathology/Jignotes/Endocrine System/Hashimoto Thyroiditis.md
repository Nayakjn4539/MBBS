---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 863
---

# Hashimoto Thyroiditis

### Definition and Overview

Hashimoto thyroiditis (also known as struma lymphomatosa) is an organ-specific autoimmune disease of the [[thyroid gland]] that results in progressive destruction of the thyroid parenchyma and its replacement by mononuclear cell infiltration and fibrosis. It is the most common cause of goitrous [[Pathology/Jignotes/Endocrine System/Hypothyroidism]] in regions of the world with sufficient dietary iodine levels. 

### Etiopathogenesis

The condition is caused by a breakdown in immune tolerance to thyroid autoantigens. It predominantly affects middle-aged to elderly women. 

The progressive depletion of thyrocytes and destruction of the gland occur via the following mechanisms:
*   **T-Cell Mediated Cytotoxicity:** Sensitization of autoreactive CD4+ T cells (T helper cells) to thyroid antigens leads to direct killing of thyrocytes by CD8+ T cells.
*   **Macrophage Activation:** Release of cytokines by T cells triggers delayed hypersensitivity pathways and widespread macrophage activation within the gland.
*   **Autoantibody Production:** B-cells are stimulated to produce circulating autoantibodies, most notably antimicrosomal antibodies (also called antithyroid peroxidase antibodies or Anti-TPO) and antithyroglobulin antibodies. 
*   **Genetic Susceptibility:** The disease has a familial clustering and is closely associated with genetic markers such as HLA-DR3 and HLA-DR5.

> [!warning] Diagram Alert
> flowchart showing the autoimmune pathogenesis of hashimoto thyroiditis including cd4+ t cell activation, cd8+ t cell cytotoxicity, and autoantibody production

### Morphologic Features

#### Gross Pathology
*   The thyroid gland is usually moderately, symmetrically, and diffusely enlarged, though it may present with a nodular appearance.
*   The capsule remains intact and is generally well-demarcated from adjacent neck structures.
*   On cut section, the thyroid parenchyma is pale, yellow-white, firm, and rubbery, lacking the normal brown translucency of a healthy thyroid.

#### Microscopic Pathology (Histopathology)
*   **Lymphoplasmacytic Infiltrate:** There is extensive infiltration of the thyroid parenchyma by a mononuclear inflammatory infiltrate composed of small lymphocytes, plasma cells, and macrophages.
*   **Lymphoid Follicles:** A defining histologic hallmark is the formation of well-developed lymphoid follicles complete with prominent germinal centers.
*   **Follicular Destruction:** Progressive destruction of the thyroid follicles occurs, resulting in small, atrophic follicles that are largely depleted of colloid.
*   **Hurthle Cell Change:** The surviving follicular epithelial cells undergo an eosinophilic metaplasia, transforming into Hurthle cells (also referred to as [[oxyphil cells]] or Ashkenazi cells). These cells are distinctly large and polyhedral with abundant, granular, eosinophilic cytoplasm due to the massive accumulation of [[mitochondria]].
*   **Fibrosis:** The delicate connective tissue septa separating the thyroid lobules exhibit slight to moderate fibrous thickening. 
*   **Fibrosing Variant:** A less common fibrosing variant of Hashimoto thyroiditis exists, characterized by severe, extensive fibrocollagenous replacement of the parenchyma with a less prominent lymphoid infiltrate.

### Clinical Features

Patients generally present with a painless, firm, and moderate goitrous enlargement of the thyroid gland. 
*   **Hypothyroidism:** Gradual onset of clinical symptoms of reduced metabolic rate, such as fatigue, cold intolerance, weight gain, and constipation.
*   **Hashitoxicosis:** Rarely, the initial phase of the disease involves rapid and massive destruction of thyroid follicles, releasing large amounts of preformed thyroid hormones into the blood. This produces a transient state of [[Pathology/Jignotes/Endocrine System/Hyperthyroidism]] known as Hashitoxicosis, which eventually exhausts the hormone supply and inevitably transitions into hypothyroidism.

### Laboratory Diagnosis

| Parameter | Finding in Hashimoto Thyroiditis |
| :--- | :--- |
| **Thyroid Hormones** | Decreased serum [[triiodothyronine]] (T3) and [[thyroxine]] (T4). |
| **TSH Levels** | Compensatory elevation in serum thyroid stimulating hormone (TSH) indicating primary hypothyroidism. |
| **Serology** | High titers of antimicrosomal antibodies (Anti-TPO) and antithyroglobulin antibodies. |
| **Radioactive Iodine Uptake** | Reduced radioactive iodine uptake (RAIU) in the hypothyroid phase. |

### Complications and Associations

*   **Malignancy Risk:** Patients have a notably increased risk of developing a malignant lymphoma within the thyroid, specifically B-cell lymphoma of the marginal zone type, also known as MALToma. 
*   **Associated Conditions:** Because of its autoimmune nature, it frequently co-exists with other autoimmune disorders, including [[type 1 diabetes mellitus]], idiopathic Addison's disease, [[pernicious anemia]], and polyglandular autoimmune syndromes.

### Mnemonic

Remember the key features of the disease using the acronym **HASHIMOTO**:
*   **H**ypothyroidism
*   **A**utoantibodies (antimicrosomal antibodies, antithyroglobulin antibodies)
*   **S**truma lymphomatosa
*   **H**urthle cells (eosinophilic oncocytic metaplasia)
*   **I**nfiltrate of lymphocytes with germinal centers
*   **M**ALToma risk increased
*   **O**rgan-specific autoimmunity
*   **T**hyroid enlargement (painless goiter)
*   **O**lder women (most commonly affects middle-aged to elderly females)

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
