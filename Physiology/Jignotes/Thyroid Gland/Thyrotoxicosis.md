---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 885
---

# Thyrotoxicosis

### Thyrotoxicosis (Hyperthyroidism)

**Definition**
Thyrotoxicosis refers to the clinical, physiological, and biochemical manifestations of excessive circulating [[thyroid hormones]] ([[Thyroxine]] or T4, and [[Triiodothyronine]] or T3). When this excess is specifically caused by increased synthesis and secretion from the thyroid gland, it is properly termed [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]].

**Etiology (Causes)**

| Category | Specific Causes |
| :--- | :--- |
| **Primary Hyperthyroidism** | [[Graves Disease\|Graves' disease]] (most common, accounting for 60-80% of cases)<br>Toxic multinodular goiter<br>Solitary toxic adenoma<br>Early stages of [[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]] (Hashitoxicosis)<br>Mutations causing constitutive activation of the TSH receptor |
| **Secondary Hyperthyroidism** | TSH-secreting pituitary tumor<br>[[Choriocarcinoma]] (due to hCG cross-reactivity with TSH receptors) |
| **Extrathyroidal Causes** | Iatrogenic or factitious hyperthyroidism (excessive exogenous administration of T3 or T4)<br>Ectopic thyroid tissue (e.g., struma ovarii) |

**Pathophysiology of Graves' disease**
*   An autoimmune disorder that predominantly affects females between the ages of 30 and 50.
*   It is characterized by the production of autoantibodies known as Thyroid Stimulating Immunoglobulin (TSI) or Long Acting Thyroid Stimulator (LATS).
*   These antibodies mimic TSH and constitutively bind to the TSH receptors on the thyroid follicular cells.
*   This continuous stimulation leads to massive gland hypertrophy, hyperplasia ([[Goiter]]), and unchecked hypersecretion of T3 and T4, completely bypassing the normal negative feedback mechanism.

> [!warning] Diagram Alert
> Flowchart showing the pathophysiology of Graves' disease and the disruption of the normal negative feedback loop of the hypothalamic-pituitary-thyroid axis

**Clinical Features**
The systemic effects are primarily driven by a hypermetabolic state and increased sympathetic nervous system overactivity.

*   **Metabolic:** Heat intolerance (due to increased [[Basal Metabolic Rate]]), marked weight loss despite hyperphagia (increased appetite), and increased sweating.
*   **Central Nervous System:** Nervousness, extreme excitability, irritability, insomnia, and a fine tremor of the outstretched fingers.
*   **Cardiovascular:** [[Tachycardia]] (including sleeping tachycardia), palpitations, widened pulse pressure, high systolic BP. Severe cases can lead to [[atrial fibrillation]] and high-output cardiac failure.
*   **Gastrointestinal:** Diarrhea or frequent bowel movements due to increased GI motility.
*   **Neuromuscular:** Muscle weakness and wasting (thyrotoxic myopathy).
*   **Reproductive:** [[Oligomenorrhea]] or [[amenorrhea]] in females.
*   **Specific to Graves' Disease:**
    *   **Exophthalmos:** Protrusion of the eyeballs resulting from weakness of extraocular muscles and edematous swelling of retro-orbital tissues. It may cause optic nerve stretching (vision loss) or corneal ulceration due to incomplete eyelid closure.
    *   **[[Myxedema#Pretibial Myxedema|Pretibial myxedema]]:** Raised, itchy, pink plaques on the anterior aspect of the legs due to mucopolysaccharide deposition.

> **Mnemonic for Thyrotoxicosis Symptoms:** **SWEATING**
> **S**weating
> **W**eight loss (despite hyperphagia)
> **E**xophthalmos (specific to Graves')
> **A**ppetite increased / Atrial fibrillation
> **T**remor / Tachycardia
> **I**ntolerance to heat / Irritability
> **N**ervousness
> **G**oiter

**Diagnosis and Investigations**

| Test | Finding in Primary Hyperthyroidism | Finding in Secondary Hyperthyroidism |
| :--- | :--- | :--- |
| **Plasma Total & Free T3 and T4** | High | High |
| **Plasma [[Thyroid-Stimulating Hormone\|TSH]]** | Low (suppressed by negative feedback) | High |
| **Radioactive Iodine Uptake (RAIU)** | Markedly increased (>60% at 24 hrs in Graves') | Increased |
| **Thyroid Antibodies** | Positive for TSH-receptor antibodies in Graves' | Negative |
| **Basal Metabolic Rate (BMR)** | Increased (+80% to +100% in severe cases) | Increased |

*   **Fine needle aspiration cytology (FNAC)** and **Thyroid scan** (using Technetium-99m or 131-I) are utilized to detect "hot nodules" or rule out underlying malignancies.

**Management and Treatment**

**1. Medical Therapy (Antithyroid Drugs)**
*   **Thionamides:** Includes Propylthiouracil (PTU), Methimazole, and Carbimazole.
    *   *Mechanism:* Competitively inhibit [[thyroid peroxidase]], directly blocking the oxidation of iodide, iodination of tyrosine (organification), and coupling reactions. PTU additionally inhibits peripheral deiodinase, preventing the conversion of T4 to T3 in peripheral tissues.
*   **Anionic Inhibitors:** Includes Perchlorate, Thiocyanate, and Nitrates.
    *   *Mechanism:* Block [[iodide trapping]] via competitive inhibition of the [[Sodium-iodide symporter]] (NIS).
*   **High-dose [[Iodine]] Therapy:** Inhibits all steps of thyroid hormone synthesis and rapidly blocks hormone release. It is often used to decrease gland vascularity and size prior to surgery.
*   **Beta-blockers:** Agents like Propranolol are used adjunctively to rapidly control sympathetic symptoms such as tachycardia, tremor, and anxiety.

**2. Radioactive Iodine Therapy**
*   Administration of [[Radioactive Iodine]] (131-I). The radioactive isotope concentrates in the hyperactive follicular cells and emits beta-radiation, causing partial or complete destruction of the thyroid gland over several weeks.

**3. Surgical Therapy**
*   **Subtotal thyroidectomy** or total thyroidectomy is indicated for massive goiters compressing adjacent structures (trachea, esophagus) or when medical therapy is contraindicated or fails.
*   *Precautions:* Extreme surgical care is required to preserve the [[parathyroid glands]] (to prevent acute [[hypocalcemic tetany]]) and to avoid damage to the recurrent laryngeal nerve (to prevent vocal cord paralysis).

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
