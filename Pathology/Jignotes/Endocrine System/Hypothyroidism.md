---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 860
---

# Hypothyroidism

Hypothyroidism is a clinical and biochemical syndrome resulting from a structural or functional derangement that interferes with the production of adequate levels of [[thyroid hormones]] ([[thyroxine]] or T4, and tri-iodothyronine or T3). This hormone deficiency leads to a generalized decrease in the [[basal metabolic rate]] and slowing of physiological processes.

> [!warning] Diagram Alert
> Flowchart illustrating the Hypothalamus-Pituitary-Thyroid axis indicating the exact anatomic levels where primary, secondary, and tertiary defects occur in hypothyroidism

### Classification and Etiology

Hypothyroidism can be broadly classified based on the anatomical level of the defect into primary, secondary, and tertiary forms. 

#### 1. Primary Hypothyroidism
Accounts for the vast majority of cases. The primary defect lies within the [[thyroid gland]] itself, leading to decreased hormone production and a compensatory increase in [[thyroid-stimulating hormone]] (TSH).
*   **Insufficient Thyroid Parenchyma:**
    *   **Developmental anomalies:** Thyroid dysgenesis or agenesis.
    *   **Autoimmune destruction:** [[Hashimoto Thyroiditis|Hashimoto's thyroiditis]] (most common cause in iodine-sufficient areas).
    *   **Iatrogenic causes:** Post-radiation injury (e.g., radioiodine therapy) or surgical ablation (thyroidectomy).
*   **Interference with Thyroid Hormone Synthesis:**
    *   Iodine deficiency (most common cause worldwide).
    *   **Drugs:** [[Lithium]], exogenous iodides, and p-aminosalicylic acid (PAS).
    *   **Genetic defects:** Heritable biosynthetic defects (dyshormonogenesis).
    *   Idiopathic primary hypothyroidism.

#### 2. Secondary Hypothyroidism
The defect lies in the [[pituitary gland]], leading to reduced secretion of thyroid-stimulating hormone (TSH). 
*   **Causes:** [[Pituitary adenoma]], [[Sheehan Syndrome|Sheehan's syndrome]] (postpartum pituitary necrosis), [[Pituitary Gland#Craniopharyngioma|craniopharyngioma]], or pituitary irradiation.

#### 3. Tertiary Hypothyroidism
The defect lies in the Adrenal Gland, leading to reduced secretion of [[thyrotropin-releasing hormone]] (TRH), which subsequently decreases TSH and thyroid hormone levels.
*   **Causes:** Hypothalamic tumors, trauma, or infiltrative diseases.

---

### Clinical Manifestations

The clinical presentation varies depending on the age of onset and the severity of the hormone deficiency. 

#### Cretinism (Congenital Hypothyroidism)
Occurs when hypothyroidism develops in infancy or early childhood. 
*   **Features:** Severe mental retardation, short stature, coarse facial features, protruding tongue, and umbilical hernia.
*   *Note:* Early detection through neonatal screening prevents permanent neurological damage.

#### Myxedema (Adult Hypothyroidism)
Occurs in older children and adults. The term [[myxedema]] refers to the accumulation of hydrophilic mucopolysaccharides in the connective tissues, leading to non-pitting edema.

**Mnemonic to remember the clinical features of Hypothyroidism:** 
**C O L D S**
*   **C**old intolerance / Constipation / Coarse hair
*   **O**besity (Weight gain despite decreased appetite)
*   **L**ethargy (Depression, fatigue, weakness)
*   **D**ry, cool skin
*   **S**lowed heart rate (bradycardia) / Sluggish reflexes

| Parameter | Primary Hyperthyroidism (for contrast) | Primary Hypothyroidism |
| :--- | :--- | :--- |
| **Basal Metabolic Rate** | High | Low |
| **Weight & Appetite** | Weight loss with increased appetite | Weight gain despite decreased appetite |
| **Physical Activity** | Irritability, nervousness, anxiety | Depression, lethargy, weakness, fatigue |
| **Thermal Tolerance** | Heat intolerance | Cold intolerance |
| **Skin** | Warm, moist | Cool, dry |
| **Hair** | Fine | Coarse |
| **Gastrointestinal** | Diarrhea | Constipation |

---

### Laboratory Diagnosis

Accurate diagnosis relies heavily on biochemical [[thyroid function tests]]. The interpretation of these tests helps localize the defect.

#### 1. Thyroid Hormone Levels
*   **Serum TSH:** The most sensitive screening test. 
    *   *Elevated* in primary hypothyroidism (loss of negative feedback).
    *   *Low or inappropriately normal* in secondary or tertiary hypothyroidism.
*   **Total T4 and Free T4:** Decreased in all forms of clinically significant hypothyroidism.
*   **Total T3 and Free T3:** Often normal in early disease but decreased in severe hypothyroidism.

#### Interpretation of Thyroid Function Tests

| Condition | Serum TSH | Serum Free T4 |
| :--- | :--- | :--- |
| **Primary Hypothyroidism** | High | Low |
| **Secondary/Tertiary Hypothyroidism** | Low (or normal) | Low |
| **Subclinical Hypothyroidism** | Mildly High | Normal |

#### 2. Autoantibody Screening
Useful for diagnosing autoimmune etiologies (e.g., Hashimoto's thyroiditis).
*   **Antimicrosomal antibodies** (also known as anti-thyroid peroxidase antibodies or Anti-TPO).
*   **Antithyroglobulin antibodies**.

#### 3. Neonatal Screening
*   Mandatory screening to prevent [[cretinism]]. 
*   Estimation of TSH is performed on dry blood spots on filter paper or cord serum between the 3rd and 5th days of life. An elevated TSH is diagnostic of congenital hypothyroidism.
*   If confirmed, a radioactive iodine uptake scan can be used to distinguish between thyroid agenesis and dyshormonogenesis.

#### 4. Other Associated Laboratory Findings
*   **Lipid Profile:** Hypercholesterolemia (elevated [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]]) is common due to decreased hepatic clearance.
*   **Hematology:** Macrocytic anemia or normocytic normochromic anemia can be seen.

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
