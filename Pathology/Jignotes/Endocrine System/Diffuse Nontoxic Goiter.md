---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 867
---

# Diffuse Nontoxic Goiter

**Definition:** A diffuse enlargement of the [[thyroid gland]] without nodularity, not resulting from an inflammatory or neoplastic process. Patients are characteristically in a euthyroid state (normal thyroid function). It is also known as Simple Goiter or Colloid Goiter.

### Etiology and Types
Broadly classified into two forms based on geographic distribution and causative factors:

**1. Endemic Goiter**
* Occurs in geographic areas where the soil, water, and food supply contain extremely low levels of [[iodine]].
* **Endemic areas:** Classically seen in mountainous regions like the Alps, Andes, and Himalayas.
* **Criteria:** A [[goiter]] is termed "endemic" when it affects more than 10% of the population in a specific region.
* **Dietary influences:** In regions with similar iodine levels, prevalence can be influenced by the consumption of [[Iodine#Goitrogens|goitrogens]] (substances that interfere with thyroid hormone synthesis).
    * *Examples of goitrogens:* Vegetables of the *Brassicaceae* and *Cruciferae* families (cabbage, cauliflower, Brussels sprouts, turnip, cassava) and excessive dietary [[calcium]].

**2. Sporadic Goiter**
* Occurs less frequently and in non-endemic areas.
* Most commonly affects young females, especially during periods of increased physiologic demand for [[Thyroid Hormones|thyroid hormone]] (e.g., puberty, pregnancy).
* **Causes:**
    * Suboptimal iodine intake coupled with increased physiologic demand.
    * Genetic factors and hereditary defects in thyroid hormone synthesis and transport (e.g., dyshormonogenesis).
    * Inborn errors of iodine metabolism.
    * Dietary goitrogens.

### Pathogenesis
The core mechanism involves impaired synthesis of thyroid hormones, which triggers a compensatory hormonal cascade.

> [!warning] Diagram Alert
> Flowchart showing the sequence of events in the pathogenesis of diffuse nontoxic goiter

1. Dietary iodine deficiency, intake of goitrogens, or enzyme defects.
2. Decreased synthesis of thyroid hormones (T3 and T4).
3. Decreased negative feedback on the pituitary leads to a compensatory increase in [[Thyroid-Stimulating Hormone]] (TSH).
4. Elevated TSH causes hypertrophy and hyperplasia of thyroid follicular cells.
5. Thyroid enlargement occurs.
6. Compensatory enlargement allows for increased production of thyroid hormones, ultimately achieving a clinically euthyroid state.

### Morphology
The morphological appearance depends on the stage of the disease.

**Gross Pathology**
* **Size & Weight:** The thyroid gland exhibits moderate, symmetric, and diffuse enlargement, typically weighing up to 100–150 grams.
* **Appearance:** The cut surface is gelatinous, translucent brown, and rich in colloid.

**Microscopic Features**
Histologically, the disease evolves through two distinct stages:
* **Hyperplastic Stage (Early Stage):**
    * Characterized by tall columnar follicular epithelium.
    * Shows papillary infoldings of piled-up epithelium into the small, newly formed follicles (a direct response to TSH stimulation).
* **Involution Stage (Colloid Goiter Stage):**
    * Generally follows the hyperplastic stage after a variable period once the demand for thyroid hormone decreases or iodine intake increases.
    * Characterized by large, dilated follicles distended with abundant colloid.
    * The follicular lining cells become flattened or squamous due to the pressure of the accumulating colloid.

*(Note: Repeated cycles of hyperplasia and involution with growth and fibrosis eventually lead to the development of a [[Multinodular Goiter]].)*

### Clinical Features
* **Thyroid Function:** Patients typically maintain a euthyroid state. 
* **Presentation:** Mostly asymptomatic, presenting simply as a painless mass in the neck.
* **Mass Effects:** Larger goiters may exert lateral pressure on adjacent midline structures.
    * *Mnemonic:* Remember the **3 D's of Mass Effect**: **D**yspnea (airway obstruction due to tracheal compression), **D**ysphagia (esophageal compression), and **D**isfigurement (cosmetic neck swelling).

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
