---
status: pending
tags: []
subject: Biochemistry
topic: Minerals
up: 684
---
# Iodine

**Iodine** (I) is an essential trace element (micromineral/ultratrace mineral) required by the body in small amounts primarily for the synthesis of [[thyroid hormones]].

#### Distribution in the Body
*   **Total body content:** The adult human body contains approximately 20 to 50 mg of iodine. 
*   **Storage:** Around 80% of the body's total iodine is concentrated and stored in the [[thyroid gland]] in an organic form as iodothyroglobulin.
*   **Other tissues:** Smaller amounts are present in skeletal muscle, [[salivary glands]], and [[ovaries]]. 

#### Daily Requirements and Dietary Sources
The dietary requirement for iodine varies across different age groups and physiologic states:

| Demographic / State | Recommended Dietary Allowance (RDA) |
| :--- | :--- |
| **Adults** | 100 - 200 µg/day |
| **Pregnant Women** | 200 - 220 µg/day |
| **Lactating Women** | 250 - 290 µg/day |

*   **Dietary Sources:** The major sources include seafood, iodized table salt, drinking water, and vegetables and fruits grown in coastal areas.
*   *Note:* The iodine content of drinking water and soil is extremely low in high-altitude regions (e.g., the Himalayan goitrous belt). Foods grown in these areas are deficient, necessitating dietary fortification through iodized salt.

#### Biochemical Functions
The only known physiological role of iodine is as an integral structural component of the thyroid hormones:
1.  **[[Triiodothyronine]] (T3)** - The most functionally active form.
2.  **Tetraiodothyronine** or **[[Thyroxine]] (T4)**.

These hormones profoundly influence the basal metabolic rate (BMR), cellular oxidation, neurodevelopment, and normal physical growth.

#### Absorption, Transport, and Excretion
*   **Absorption:** Dietary iodine is rapidly absorbed in the form of iodide (I⁻) from the small intestine. Absorption can also occur via the skin and lungs.
*   **Transport & Plasma Levels:** Normal plasma iodine concentration is 4–10 µg/dL (or 5–10 µg/dL). The majority exists as protein-bound iodine (PBI), representing the iodine fraction incorporated into circulating thyroid hormones. Red blood cells do not contain iodine.
*   **Uptake:** Roughly 30% of circulating iodide is taken up by the thyroid gland; minor amounts are taken up by salivary glands and mammary glands.
*   **Excretion:** Predominantly excreted by the kidneys (70-80%) in the urine. Small fractions are eliminated through bile, skin, saliva, and human milk in lactating mothers.

#### Metabolism of Iodine: Thyroid Hormone Synthesis
The incorporation of iodine into thyroid hormones involves a specific, sequential biochemical pathway:

1.  **Iodide Trapping:** Circulating iodide (I⁻) is actively transported and concentrated inside the epithelial follicular cells of the thyroid gland.
2.  **Oxidation:** Iodide (I⁻) is oxidized to active iodine (I₂ or I⁺) in the follicular lumen by the [[heme]]-containing enzyme **thyroperoxidase (TPO)**. This step requires [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] (H₂O₂).
3.  **Organification:** Active iodine rapidly iodinates the [[tyrosine]] residues of the protein **[[thyroglobulin]]** within the colloid, yielding monoiodotyrosine (MIT) and diiodotyrosine (DIT).
4.  **Coupling:** Thyroperoxidase then catalyzes the coupling of these iodotyrosines:
    *   MIT + DIT → **Triiodothyronine (T3)**
    *   DIT + DIT → **Thyroxine (T4)**.

> [!warning] Diagram Alert
> Flowchart demonstrating the uptake of Iodide into thyroid follicular cells, oxidation by thyroperoxidase, organification onto thyroglobulin, coupling to form T3/T4, and final release into the bloodstream.

> **Mnemonic for Thyroid Hormone Synthesis Steps:**
> **T**hyroid **O**nly **O**rganizes **C**ouples
> **T**rapping → **O**xidation → **O**rganification → **C**oupling

#### Goitrogens
**[[Iodine#Goitrogens|Goitrogens]]** are specific dietary substances that interfere with iodine utilization or thyroid hormone production, thereby inducing [[goiter]]. 
*   **Thiocyanates:** Found in cabbage, tapioca, cassava, and sweet potatoes. They competitively inhibit the active trapping of iodide by the thyroid gland.
*   **Thiourea:** Found in mustard seeds. It specifically inhibits the iodination (organification) of thyroglobulin.

> **Mnemonic for Goitrogenic Foods:**
> **C**abbage **C**auses **M**y **T**hyroid **T**rouble!
> (**C**abbage, **C**assava, **M**illet/Mustard, **T**apioca, **T**hiourea).

#### Clinical Significance & Disorders
Abnormalities in iodine intake or metabolism result in severe clinical conditions:

##### 1. Iodine Deficiency Disorders
*   **Endemic Goiter:** Chronic iodine deficiency in adults triggers compensatory hypertrophy and hyperplasia of the thyroid gland (to extract maximum possible iodine from the blood), leading to visible swelling in the neck. 
*   **[[Cretinism]]:** Severe iodine deficiency in pregnant mothers leads to maternal and fetal[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]. It affects fetal neurodevelopment, causing cretinism in offspring. Clinical hallmarks include profound mental retardation, [[Somatotropes|dwarfism]], slow body development, and characteristic coarse facial features.

##### 2. Iodine Toxicity (Selenosis/Hyperthyroidism)
*   *[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]]:** Excessive ingestion of iodine-containing supplements (above the tolerable upper limit of 1.1 g/day) can trigger overproduction of thyroid hormones. 
*   **[[Graves Disease|Graves' disease]]:** Though primarily an autoimmune disease producing TSH-mimicking antibodies, it results in profound hyperthyroidism, elevated metabolic rate, weight loss, [[tachycardia]], and exophthalmos. 

##### 3. Diagnostic Applications
*   **Radioactive Iodine (I¹³¹):** Selectively taken up by the thyroid gland. Used extensively for diagnostic thyroid scanning (evaluating uptake capability and identifying cold/hot nodules) and therapeutically to ablate hyperactive thyroid tissue in hyperthyroidism or [[Thyroid Carcinomas|thyroid carcinoma]].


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
