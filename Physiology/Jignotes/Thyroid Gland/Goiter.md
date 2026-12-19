---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 889
---

# Goiter

A goiter is defined as a noticeably enlarged thyroid gland. This enlargement occurs due to sustained stimulation of the thyroid follicular cells, most commonly by [[thyroid-stimulating hormone]] (TSH) or abnormal autoantibodies acting on the TSH receptors. It can present in states of[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]],[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]], or euthyroidism.

### Pathophysiology of Endemic Goiter
The most common cause of goiter worldwide is a lack of adequate dietary iodine. The sequence of events leading to gland enlargement in [[Goiter|endemic goiter]] is as follows:

1. **Iodine Deficiency:** A lack of [[iodine]] prevents the adequate production of active [[thyroid hormones]], namely [[thyroxine]] (T4) and [[triiodothyronine]] (T3). 
2. **Loss of Negative Feedback:** Due to low circulating levels of T3 and T4, the normal negative feedback inhibition on the Adrenal Gland and the anterior pituitary gland is lost.
3. **Excessive TSH Secretion:** The anterior pituitary gland responds by secreting excessively large quantities of TSH.
4. **Follicular Hypertrophy and Colloid Accumulation:** The high levels of TSH stimulate the thyroid cells to secrete massive amounts of [[thyroglobulin]] (colloid) into the thyroid follicles. 
5. **Glandular Enlargement:** Because there is no iodine to complete the synthesis of the hormones, the thyroglobulin remains trapped and the follicles greatly enlarge. The thyroid gland can progressively increase to 10 to 20 times its normal size.

> [!warning] Diagram Alert
> flowchart showing the pathophysiological mechanism of endemic goiter due to iodine deficiency

### Classification and Causes of Goiter

Goiter can be classified based on the functional status of the thyroid gland (metabolic state) and the underlying etiology.

| Metabolic State | Common Causes & Mechanisms |
| :--- | :--- |
| **Hypothyroid Goiter** | **Endemic goiter:** Due to severe iodine deficiency leading to elevated TSH. <br><br> **[[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]]:** A chronic autoimmune disorder involving destruction of thyroid cells by autoantibodies (against thyroglobulin and [[thyroid peroxidase]]), initially presenting with gland enlargement. |
| **Hyperthyroid Goiter** | **[[Graves Disease\|Graves' disease]]:** Also known as toxic goiter. Caused by thyroid stimulating immunoglobulin (TSI) or Long Acting Thyroid stimulator (LATS) that pathologically bind and activate TSH receptors, causing hypertrophy and hypersecretion.<br><br>**Toxic multinodular goiter:** Characterized by multiple hyperfunctioning thyroid nodules.<br><br>**Solitary toxic adenoma:** A single hyperactive nodule causing enlargement. |
| **Euthyroid Goiter** | **Thyroid hormone resistance:** Tissues (especially peripheral tissues and the anterior pituitary) are resistant to thyroid hormones. Causes inappropriately high TSH despite normal or high T3 and T4, leading to a goiter without clear signs of clinical hypothyroidism. |

*Note: Ectopic thyroid tissue, such as a lingual thyroid at the base of the tongue, can also enlarge if subjected to the same stimuli.*

### Clinical Features

The presentation of a goiter largely depends on its size and the accompanying metabolic state:
*   **Local Neck Symptoms:** Visible or palpable swelling in the anterior neck.
*   **Compressive Symptoms:** If the goiter grows excessively large or extends retrosternally, it can compress adjacent structures such as the [[trachea]] (causing dyspnea or stridor), the esophagus (causing [[dysphagia]]), or the recurrent laryngeal nerve (causing hoarseness).
*   **Symptoms of Hyperthyroidism:** If the goiter is toxic (e.g., Graves' disease), patients will exhibit heat intolerance, [[tachycardia]], weight loss despite hyperphagia, sweating, tremors, and potentially exophthalmos.
*   **Symptoms of Hypothyroidism:** If associated with glandular failure (e.g., Hashimoto's thyroiditis or iodine deficiency), patients exhibit cold intolerance, [[bradycardia]], weight gain, dry skin, fatigue, and a puffy face ([[myxedema]]).

### Diagnostic Evaluation

1. **[[Thyroid Function Tests]]:** Evaluation of serum TSH, free T4, and free T3 to determine the functional status of the gland (hyperthyroid, hypothyroid, or euthyroid).
2. **Thyroid Scan and Radioactive Iodine Uptake (RAIU):** 
    *   Uses tracers like Radioactive I 131 or technetium pertechnetate. 
    *   Helps determine if the enlargement is diffuse (like in Graves' disease) or nodular. 
    *   Identifies "hot" nodules (highly active, rarely malignant) versus "cold" nodules (inactive, up to 10 times more likely to be cancerous).
3. **Fine-Needle Aspiration Biopsy (FNAB):** Used primarily to evaluate "cold" nodules or suspicious lesions to rule out [[Thyroid Carcinomas|thyroid carcinoma]].
4. **Autoantibody Testing:** Detection of TSH receptor antibodies (in Graves' disease) or anti-thyroid peroxidase/anti-thyroglobulin antibodies (in Hashimoto's thyroiditis).

### Mnemonic for Causes of Goiter
To remember the primary causes of a goiter, use **I G**o **T**o **H**ospital:
*   **I** = **I**odine deficiency (Endemic goiter)
*   **G** = **G**raves' disease
*   **T** = **T**oxic multinodular goiter / **T**umors
*   **H** = **H**ashimoto's thyroiditis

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
