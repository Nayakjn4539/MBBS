---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 884
---

# Graves Disease

### Definition and Etiology
[[Graves Disease|Graves disease]] is an autoimmune disorder that is the most common cause of[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]], accounting for 60-80% of all cases. It is characterized by the production of autoantibodies against the TSH receptors on the thyroid gland. These specific antibodies are known as Long Acting Thyroid stimulator (LATS) or thyroid stimulating immunoglobulin. The condition is most commonly seen in females between 30 and 50 years of age.

### Pathophysiology
Unlike normal regulatory mechanisms where the anterior pituitary releases [[thyroid-stimulating hormone]] (TSH) to stimulate the thyroid gland, the autoantibodies in Graves disease independently bind to and constitutively activate the TSH receptors.
*   This continuous stimulation causes the thyroid gland to become hyperactive and hypertrophied (enlarged, forming a [[goiter]]), leading to massive hyperplasia and infolding of the follicular cell lining.
*   The secretion rate of [[thyroid hormones]] can increase 5 to 15 times above normal.
*   The excessive production of [[thyroxine]] (T4) and [[triiodothyronine]] (T3) exerts a strong negative feedback effect on the pituitary, resulting in very low levels of circulating TSH.

> [!warning] Diagram Alert
> flowchart showing the autoimmune pathophysiology of graves disease demonstrating autoantibodies binding to tsh receptors and the subsequent overproduction of thyroid hormones with negative feedback on the pituitary

### Clinical Features
The clinical presentation of Graves disease is a combination of hypermetabolism, increased sympathetic overactivity, and specific autoimmune manifestations. 

**Specific Autoimmune Signs:**
*   **Exophthalmos:** Protrusion of the eyeballs seen in about one-third of patients. It is caused by the weakness of [[extraocular muscles]] and edematous swelling of the retro-orbital tissues. Severe cases can cause stretching of the [[optic nerve]] (leading to loss of vision) and corneal ulcerations due to the inability to close the eyelids fully.
*   **[[Myxedema#Pretibial Myxedema|Pretibial myxedema]]:** Raised, itchy, pink plaques typically found on the anterior aspect of the leg. 

**Systemic Manifestations of Hyperthyroidism:**

| System | Clinical Findings |
| :--- | :--- |
| **Metabolic** | Weight loss (despite hyperphagia), heat intolerance, increased [[basal metabolic rate]] (BMR up to +100), profuse sweating, warm and soft skin. |
| **Cardiovascular** | [[Tachycardia]], palpitations, high systolic blood pressure, increased sleeping pulse rate, increased pulse pressure. |
| **Neuromuscular / CNS** | Hyperactivity, irritability, nervousness, insomnia, fine tremors of outstretched fingers, muscle weakness. |
| **Gastrointestinal** | Diarrhea. |
| **Reproductive** | [[Oligomenorrhea]] in females. |

***Mnemonic for Hyperthyroidism Symptoms:*** **SWEATING**
*   **S**weating / Soft skin
*   **W**eight loss (despite increased appetite)
*   **E**xophthalmos / Emotional lability
*   **A**ppetite increased (hyperphagia)
*   **T**remor / Tachycardia
*   **I**ntolerance to heat / Insomnia
*   **N**ervousness
*   **G**oiter / Gastrointestinal issues (diarrhea)

### Diagnosis and Investigations
*   **Thyroid Function Tests:** Plasma T3 and T4 levels are markedly elevated, while TSH levels are suppressed (low).
*   **Antibody Testing:** Detection of TSH receptor antibodies (LATS) in the serum confirms the autoimmune nature of Graves disease. 
*   **Radioactive iodine uptake (RAIU) Test:** Due to extreme chronic stimulation, iodide is trapped, organified, and released as hormone very rapidly. As a result, the 6-hour RAIU will be exceptionally high, but the 24-hour RAIU may be lower due to the extremely rapid turnover of the isotope. 
*   **Other Metabolic Markers:** Increased basal metabolic rate (BMR) and decreased serum cholesterol. 
*   *Note:* It is important to differentiate this condition from thyroid hormone resistance to avoid inappropriate treatments, as hormone resistance presents with high T3/T4 but normal or unsuppressed TSH.

### Treatment and Management
Management focuses on reducing the synthesis and release of thyroid hormones or destroying the hyperactive thyroid tissue.

#### 1. Medical Therapy
*   **[[Antithyroid drugs]] (Thioureylenes):** 
    *   Drugs like propylthiouracil (PTU), methimazole, and carbimazole inhibit the [[thyroid peroxidase]] enzyme, blocking the iodination of [[tyrosine]] residues and the coupling reactions necessary to form T3 and T4. 
    *   Propylthiouracil has the added benefit of inhibiting the D2 deiodinase enzyme, reducing the peripheral conversion of T4 to the more active T3.
*   **Inhibitors of Iodide Trapping:** Anions like perchlorate, thiocyanate, and nitrates block the [[sodium-iodide symporter]], competitively inhibiting iodide uptake into the gland.
*   **Iodine therapy:** High doses of iodine transiently inhibit all steps of thyroid hormone synthesis and block the effects of TSH on the gland.

#### 2. Radioactive Iodine Therapy
*   Infusion of [[radioactive iodine]] (such as I-131) concentrates in the hyperactive follicles and leads to the partial or complete targeted destruction of the overactive thyroid gland.

#### 3. Surgical Management
*   **Thyroidectomy:** Partial or subtotal surgical removal of the gland is indicated if the goiter becomes so large that it severely compresses adjacent structures, affecting breathing or swallowing.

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
