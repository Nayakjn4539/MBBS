---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 866
---

# Graves Disease

Graves' disease (also known as Basedow's disease, primary hyperplasia, exophthalmic goiter, and diffuse toxic goiter) is the most common cause of endogenous[[Pathology/Jignotes/Endocrine System/Hyperthyroidism]]] and [[thyrotoxicosis]]. It is an autoimmune disorder characterized by a classic clinical triad. 

### The Classic Triad
1. **Hyperthyroidism**: Diffuse, hyperfunctional enlargement of the [[thyroid gland]].
2. **Ophthalmopathy**: Features include exophthalmos (protruding eyes), lid retraction, lid lag, corneal ulceration, and impaired eye muscle function.
3. **Dermopathy**: Most commonly presents as [[Myxedema#Pretibial Myxedema|pretibial myxedema]].

### Epidemiology and Genetics
* **Age and Sex:** The disease shows a peak incidence between 20 and 40 years of age, with a striking female-to-male ratio of 7:1.
* **Genetic Susceptibility:** There is a strong genetic basis, evidenced by a 60% concordance rate in monozygotic twins. 
* **HLA Association:** The disease has a strong association with the HLA-B8 and HLA-DR3 haplotypes.
* **Gene Polymorphisms:** Genetic susceptibility is linked to polymorphisms in multiple immune regulatory genes, including cytotoxic T-lymphocyte-associated antigen 4 (CTLA 4) and protein tyrosine phosphatase 22 (PTPN 22).

### Pathogenesis
Graves' disease develops due to a breakdown in immune tolerance, leading to the production of autoantibodies against thyroid tissues.
* **Thyroid Hyperfunction:** The pathogenesis primarily involves the development of thyroid-stimulating antibodies (a type of TSH receptor antibody or TRAb) directed against the TSH receptor. These antibodies bind to the receptor and autonomously stimulate the thyroid follicles to synthesize and secrete excess [[thyroid hormones]], independent of the [[pituitary gland]].
* **Ophthalmopathy and Dermopathy Mechanism:** The infiltrative ophthalmopathy and dermopathy are also of autoimmune origin. There is an intense lymphocytic infiltrate around the ocular muscles. Circulating autoantibodies against muscle antigen cross-react with thyroid microsomes. Activation of local fibroblasts results in a massive buildup of glycosaminoglycan (specifically [[chondroitin sulfate]] and [[hyaluronic acid]]), which leads to inflammation, fibrosis, and edema, ultimately causing exophthalmos and pretibial myxedema. 
* **Associated Conditions:** Patients are at a higher risk of developing other autoimmune disorders, such as [[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]], [[vitiligo]], [[adrenocortical hypofunction - Addison's disease|Addison's disease]], [[pernicious anemia]], and [[type 1 diabetes mellitus]].

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of graves disease showing genetic susceptibility leading to autoantibody production, tsh receptor stimulation, and the subsequent development of hyperthyroidism, ophthalmopathy, and dermopathy

### Clinical Features
The clinical manifestations result from the hypermetabolic state and sympathetic overstimulation caused by excess [[thyroxine]] (T4) and tri-iodothyronine (T3).

* **Metabolic & General:** High [[basal metabolic rate]] (BMR), significant weight loss despite an increased appetite, severe heat intolerance, and warm, moist, flushed skin with excessive perspiration.
* **Cardiovascular:** Tachycardia, palpitations, arrhythmias, cardiomegaly, and high-output [[Heart failure|congestive heart failure]]. 
* **Neuromuscular:** Emotional instability, nervousness, anxiety, fine tremors of the outstretched hands, generalized fatigue, and weakness of skeletal muscles (proximal myopathy).
* **Gastrointestinal:** Increased GI motility resulting in diarrhea.
* **Other:** Menstrual disturbances, generalized lymphoid hyperplasia, lymphadenopathy, and [[osteoporosis]] due to increased bone resorption.

> **Mnemonic for Graves' Disease Presentation:** **SWEATING**
> **S**weating / Skin changes (Pretibial myxedema)
> **W**eight loss (despite excellent appetite)
> **E**motional instability / Exophthalmos
> **A**ppetite increased / Arrhythmias
> **T**remors / Tachycardia
> **I**ntolerance to heat
> **N**ervousness
> **G**oiter (diffuse toxic)

### Morphological Features

#### Gross Pathology
The thyroid gland is moderately, diffusely, and symmetrically enlarged, often weighing up to 70-90 grams. On cut section, the thyroid parenchyma appears typically homogeneous, red-brown, and meaty, notably lacking the normal translucency of a healthy thyroid.

#### Microscopic Pathology
The classical histological findings of the untreated, active phase of Graves' disease include:
1. **Cellular Hyperplasia and Hypertrophy:** There is considerable epithelial hyperplasia and [[hypertrophy]], characterized by an increased height of the follicular lining cells (shifting from cuboidal to tall columnar).
2. **Papillary Infoldings:** The actively proliferating epithelium forms prominent papillary infoldings that pile up and project into the lumina of the small follicles.
3. **Colloid Depletion:** The colloid is markedly diminished, watery, lightly staining, and finely vacuolated. It features scalloped margins directly adjacent to the epithelium, indicative of a highly active resorptive phase.
4. **Stromal Changes:** The supporting stroma displays noticeably increased vascularity and a dense accumulation of [[lymphoid cells]] (comprising both B and T cells), sometimes forming distinct lymphoid follicles.

### Laboratory Diagnosis
The diagnosis is established through a combination of clinical assessment and specific thyroid function tests:

| Laboratory Parameter | Finding in Graves' Disease |
| :--- | :--- |
| **Serum [[Thyroid-Stimulating Hormone\|TSH]]** | Low or undetectable (due to negative feedback) |
| **Total T4 and Free T4** | Elevated |
| **Total T3 and Free T3** | Elevated |
| **TSH receptor antibodies (TRAb)** | Positive (confirms autoimmune etiology) |
| **Radioactive iodine uptake test (RAIU)** | Increased, diffuse uptake across the entire gland ("hot" diffuse pattern) |
| **Basal metabolic rate (BMR)** | High |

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
