---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 389
---

# Goiter

### Definition
Goiter refers to the abnormal enlargement of the [[thyroid gland]]. It can be associated with diminished, normal, or increased thyroid function and may present as a diffuse or nodular enlargement.

### Etiology
The causes of goiter in children can be broadly classified based on the morphological appearance of the gland.

#### Diffuse Goiter
*   **Thyroiditis:** [[Hashimoto Thyroiditis|Autoimmune thyroiditis]] (such as Hashimoto thyroiditis and [[Graves Disease|Graves disease]]), De Quervain's subacute thyroiditis, and Reidel thyroiditis. Autoimmune thyroiditis is the most common cause of acquired goiter in older children.
*   **Environmental Goitrogens:** Iodine deficiency (the primary cause of [[Goiter|endemic goiter]]) and ingestion of dietary goitrogens.
*   **Dyshormonogenesis:** Inborn errors of thyroid hormone synthesis, such as Pendred syndrome or mutations in the genes encoding [[thyroid peroxidase]] and [[thyroglobulin]].
*   **Resistance to Thyroid Hormones:** A rare genetic condition leading to unresponsiveness to circulating thyroid hormones.
*   **Idiopathic:** Where no clear underlying cause can be identified.
*   **Congenital Causes:** Maternal ingestion of antithyroid medications, maternal iodine deficiency, transplacental passage of thyroid-stimulating antibodies, or congenital dyshormonogenesis.

**Mnemonic to remember causes of Diffuse Goiter: TIGER**
*   **T**hyroiditis (Hashimoto, Graves)
*   **I**diopathic / **I**odine deficiency
*   **G**oitrogens (environmental and dietary)
*   **E**nzyme defects (Dyshormonogenesis like Pendred syndrome)
*   **R**esistance to thyroid hormones

#### Nodular Goiter
*   **Multinodular Goiter:** Often arises due to long-standing simple goiter, chronic autoimmune thyroiditis, or dyshormonogenesis. 
*   **Solitary Nodule:** 
    *   *Hyperfunctioning (Toxic) Nodule:* Actively secretes thyroid hormones.
    *   *Hypofunctioning (Cold) Nodule:* Can be a follicular adenoma, cyst, abscess, or thyroid cancer.

### Pathophysiology
The enlargement of the thyroid gland typically represents a structural adaptation or response to one of the following mechanisms:
*   **Compensatory Hypersecretion:** Decreased thyroid hormone production (e.g., due to iodine deficiency or enzyme defects) leads to reduced negative feedback and a compensatory surge in [[thyroid-stimulating hormone]] (TSH) secretion, driving glandular hyperplasia.
*   **Infiltration:** The gland is infiltrated by inflammatory cells or other tissues, as seen in autoimmune thyroiditis, neoplasms, or hemochromatosis.
*   **Receptor Stimulation:** The presence of TSH receptor-stimulating autoantibodies directly triggers thyroid gland enlargement and hyperfunction, which is the hallmark of Graves disease.

### Clinical Evaluation and Staging
Clinical assessment focuses on identifying signs of hyperthyroidism or [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]. A firm, homogeneous goiter is typically associated with Graves disease (often accompanied by a vascular bruit), whereas a firm, nodular goiter strongly suggests Hashimoto thyroiditis. 

#### World Health Organization (WHO) Staging of Endemic Goiter
Endemic goiter is graded by palpation and visual inspection according to WHO guidelines:

| Stage | Clinical Description |
| :--- | :--- |
| **Stage 0** | No goiter present. |
| **Stage 1A** | Goiter is detectable only by palpation and is not visible even when the neck is fully extended. |
| **Stage 1B** | Goiter is palpable and visible only when the neck is fully extended (this stage also includes any nodular glands, even if they are not overtly goitrous). |
| **Stage 2** | Goiter is visible when the neck is in a normal position; palpation is not needed for diagnosis. |
| **Stage 3** | Very large goiter, which can be easily recognized from a considerable distance. |

### Solitary Thyroid Nodule Evaluation
The identification of a [[solitary thyroid nodule]] in a child requires a high index of suspicion for thyroid malignancy.
*   **Benign Indicators:** A well-circumscribed, cystic nodule on imaging is usually benign.
*   **Malignancy Pointers:** A firm, hard nodule with limited mobility, especially when associated with cervical lymphadenopathy, points toward a malignant process.
*   **Diagnostic Action:** Any child presenting with a solitary thyroid nodule must undergo ultrasound-guided fine needle aspiration cytology (FNAC) to definitively exclude an underlying cancer.

> [!warning] Diagram Alert
> Algorithm for the step-by-step diagnostic evaluation and management of a child presenting with a newly discovered goiter or a solitary thyroid nodule

### Prevention and Public Health
*   **Universal Salt Iodization:** The most successful public health intervention to prevent [[iodine deficiency disorders]] (IDD) globally.
*   **National Goiter Control Programme:** Initiated in India, the program recommends salt iodization levels of one part iodine in 25,000 to 50,000 parts of salt.
*   **Daily Iodine Requirements:** The recommended intake is 40–120 μg/day for children up to 10 years of age, and 150 μg/day for older children and adults.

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
