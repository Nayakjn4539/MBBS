---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 391
---


# Hyperthyroidism in Children

### Epidemiology and Genetics
*   Hyperthyroidism (or [[Thyrotoxicosis]]) is less common than hypothyroidism in childhood.
*   It is more common in girls and is rare before the age of 7 years, with a peak incidence during adolescence.
*   There is a strong genetic predisposition; higher concordance is seen in monozygotic twins. Genetic associations include the HLA-DRB1 locus and cytotoxic T-lymphocyte-associated antigen-4 (CTLA-4) polymorphisms.

### Etiology
The causes of Hyperthyroidism can be categorized by age of onset and duration of the condition. [[Graves Disease|Graves disease]] accounts for 85–95% of cases in children.

**Infancy**
*   Transplacental passage of maternal thyroid autoantibodies resulting in Neonatal thyrotoxicosis.
*   [[Thyroid-stimulating hormone]] (TSH) receptor activating mutations.

**After Infancy**
*   **Graves disease**: An autoimmune condition driven by thyroid-stimulating antibodies (TSAb).
*   Toxic thyroid nodule or toxic multinodular [[goiter]].
*   Pituitary resistance to [[Triiodothyronine]] (T3).
*   McCune Albright syndrome.

**Transient Causes**
*   Release of preformed thyroid hormone during acute or subacute thyroiditis (viral or bacterial).
*   Early phase of [[Hashimoto thyroiditis]] (Hashitoxicosis).
*   Iatrogenic causes.

### Clinical Features
Children present with a variety of systemic and localized symptoms due to a hypermetabolic state and sympathetic overstimulation.

*   **General/Metabolic:** Weight loss despite a good or increased appetite, excessive sweating, heat intolerance, and growth acceleration.
*   **Neurological/Psychiatric:** Irritability, fidgetiness, fine tremors of outstretched hands, emotional lability, anxiety, inability to concentrate, insomnia, and deterioration in school performance. Rare complications include autoimmune encephalopathy and thyrotoxic periodic paralysis.
*   **Cardiovascular:** Palpitations, sinus tachycardia, widened pulse pressure, systolic hypertension, and occasionally high-output cardiac failure.
*   **Gastrointestinal:** Diarrhea or increased frequency of bowel movements.
*   **Thyroid Gland:** A visibly enlarged, firm, homogeneous, and soft goiter. A bruit may be audible over the gland due to increased vascularity.
*   **Ophthalmologic:** Eye signs are less common in children than adults but include a startled stare, wide palpebral fissures, lid retraction, lid lag, ophthalmoplegia, and Exophthalmos (proptosis). Chemosis and conjunctival injection may occur due to exposure.
*   **Gynecological:** Delayed or irregular menstruation in adolescent girls.

### Diagnosis
The diagnosis is established through clinical evaluation and biochemical testing.

*   **Thyroid Function Tests:** Elevated total and free Triiodothyronine (FT3) and [[Thyroxine]] (FT4) levels, accompanied by suppressed Thyroid-stimulating hormone (TSH) levels measured via a suprasensitive assay.
*   **Autoantibodies:** 
    *   Thyroid-binding inhibiting immunoglobulins (TBII) or TSH receptor antibodies (TRAb) are present in 80–90% of children with Graves disease and are disease-specific.
    *   Antithyroglobulin and thyroid antimicrosomal antibodies are positive in about 68% of patients.
*   **Imaging:** 
    *   **Radionuclide Scan:** Shows diffusely increased radiotracer uptake in Graves disease, whereas uptake is reduced in thyroiditis. 
    *   **Ultrasound:** Can be used to evaluate nodules and gland size.

### Management

#### Medical Therapy
A trial of medical treatment with antithyroid drugs (ATDs) is the initial approach, aiming to maintain a euthyroid state.

*   **Antithyroid Drugs:**
    *   **Carbimazole** or **Methimazole** are the drugs of choice.
    *   Starting dose is typically 0.5–1.0 mg/kg/day divided into 2–3 doses, titrated based on FT4 and T3 levels.
    *   *Block and Replace Regimen:* High-dose ATDs to completely suppress endogenous synthesis, combined with Thyroxine replacement to maintain a euthyroid state.
    *   **Propylthiouracil (PTU)** is strictly **contraindicated** in children due to the high risk of severe, irreversible hepatotoxicity.
    *   *Adverse Effects of ATDs:* Skin rashes, neutropenia, agranulocytosis, aplastic anemia, and bone marrow depression.
*   **Symptomatic Relief:**
    *   **Beta-blockers** (e.g., Propranolol 0.5–2 mg/kg/day) are used initially to control sympathetic overstimulation symptoms like tachycardia and tremors.
*   **Management of Thyroid Storm:** 
    *   Prednisolone (1–2 mg/kg/day) is utilized to inhibit peripheral conversion of T4 to T3.

#### Definitive Therapy
Medical therapy has a low spontaneous remission rate in children (<20-30% after 2 years). Definitive therapy is indicated for multiple relapses, failure of medical management, non-compliance, or large toxic nodular goiters.

*   **Radioiodine (131I) Ablation:** Increasingly used as a safe and definitive treatment in older children and adolescents. It avoids surgical risks and cosmetic distress.
*   **Surgery:** Partial or total thyroidectomy is considered for very large or toxic nodular goiters.

### Neonatal thyrotoxicosis
Affects 1–2% of infants born to mothers with a history of autoimmune Hyperthyroidism (even if the mother is currently euthyroid or hypothyroid) due to the transplacental passage of maternal thyroid-stimulating antibodies.

*   **Clinical Presentation:** Fetal thyrotoxicosis, intrauterine growth restriction, premature birth, irritability, poor feeding, poor weight gain, tachycardia, tachypnea, cardiac failure, Exophthalmos, and goiter. Symptoms usually appear within the first week of life but can be delayed if the mother was taking antithyroid medications.
*   **Management:** Prompt treatment is essential. Interventions include:
    *   Potassium iodide drops to block hormone release.
    *   Propranolol to control sympathetic symptoms.
    *   Carbimazole or Methimazole to suppress hormone synthesis.
    *   Corticosteroids may also be added.
    *   Supportive care with digoxin and diuretics if congestive heart failure is present.
*   **Prognosis:** The condition is generally transient and self-limiting over 6 to 12 weeks as maternal antibodies are cleared from the infant's circulation.

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic approach to a child presenting with symptoms of hyperthyroidism, differentiating between Graves disease and thyroiditis based on TRAb levels and radionuclide uptake scan.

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
