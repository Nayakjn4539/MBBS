---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 387
---

# Congenital Hypothyroidism

### **Congenital Hypothyroidism (CH)**

Congenital Hypothyroidism (CH) is a condition characterized by inadequate thyroid hormone production in newborn infants. It is the most common preventable cause of mental retardation and [[Somatotropes|intellectual disability]] globally. The estimated incidence ranges from 1 in 2000 to 1 in 3600 live births, with a higher prevalence in females.

#### **Etiology and Classification**
The causes of Congenital Hypothyroidism can be broadly classified into permanent and transient etiologies:

**1. Permanent Causes**
*   **Thyroid Dysgenesis (75-80% of cases)**: Defective embryological development of the [[thyroid gland]]. 
    *   **Thyroid Aplasia/Agenesis**: Complete absence of the gland.
    *   **Thyroid Hypoplasia**: Underdeveloped gland.
    *   **Ectopic thyroid**: Abnormally located gland (most commonly a lingual thyroid).
*   **Dyshormonogenesis (10-15% of cases)**: Autosomal recessive inborn errors of thyroid hormone biosynthesis. The gland is anatomically normal or enlarged ([[goiter]]).
    *   Defects include issues with iodine trapping, organification (peroxidase defect), thyroglobulin synthesis, and deiodination.
    *   *Syndrome association*: **Pendred syndrome** (mutation in the pendrin gene causing decreased intracellular transport of iodine, presenting with CH and sensorineural hearing deficit).
*   **Central/Secondary Hypothyroidism (<5% of cases)**: Hypothalamic or pituitary defects.
    *   Associated with midline defects like **septo-optic dysplasia** or holoprosencephaly.
    *   Defects in the TSH receptor or pituitary transcription factors (e.g., *POU1F1*, *PROP1*).

**2. Transient Causes**
*   Transplacental passage of maternal **TSH receptor blocking antibodies** (from mothers with autoimmune thyroid disease).
*   Maternal ingestion of **[[antithyroid drugs]]** (e.g., propylthiouracil, methimazole) or excess iodine during pregnancy.
*   Endemic **iodine deficiency** in the mother/infant.

#### **Clinical Features**
Most affected infants appear completely normal at birth because of the transplacental transfer of maternal [[thyroxine]]. Symptoms develop gradually over weeks to months if untreated.

**Early Neonatal Signs (First few days to weeks):**
*   Prolonged physiological jaundice (a classic early pointer).
*   Lethargy and excessive sleeping.
*   Poor feeding and sluggish sucking.
*   Delayed passage of meconium and persistent constipation.
*   [[Hypothermia]] and skin mottling.
*   Hoarse cry.
*   Wide open anterior fontanelle and unusually patent posterior fontanelle.

**Late Signs (If undetected beyond 3-4 months):**
*   **Facies**: Coarse facial features, wrinkled forehead, low hairline, depressed nasal bridge.
*   **Oral/Airway**: Severe **[[macroglossia]]** (large, protruding myxoedematous tongue) causing noisy respiration.
*   **Abdomen**: Protuberant abdomen with a prominent **umbilical hernia**.
*   **Skin and Hair**: Dry, thick, cold, and sallow (yellowish) skin. Hair is dry and sparse.
*   **Musculoskeletal**: Broad, stumpy hands/fingers, hypotonia.
*   **Growth and Development**: Severe psychomotor retardation, failure to thrive. Infantile body proportions (long upper segment/trunk, short legs).

#### **Screening and Investigations**

> [!warning] Diagram Alert
> Flowchart for neonatal screening and diagnostic approach for Congenital Hypothyroidism

**1. Neonatal Screening:**
*   **Test**: Primary TSH screening is done using a **dried blood spot** (DBS) on a Guthrie card via heel prick.
*   **Timing**: Ideally done between 48 to 72 hours of life (testing earlier may yield false positives due to the physiological postnatal TSH surge).
*   **Interpretation**: TSH levels > 40 mIU/L in the first week strongly indicate primary hypothyroidism and mandate immediate confirmatory testing and treatment.

**2. Confirmatory Biochemical Profile:**
*   **Free Thyroxine (fT4)** and **Thyroid Stimulating Hormone (TSH)** from a venous sample.
*   *Primary CH*: Low fT4 and highly elevated TSH.
*   *Central CH*: Low fT4 with a low or inappropriately normal TSH.

**3. Imaging:**
*   **[[Ultrasonography]] (USG) of Thyroid**: Identifies presence, absence, or hypoplasia of the gland in the normal anatomical location.
*   **Radionuclide scan (Thyroid scintigraphy)**: Uses Technetium-99m (99mTc) or Iodine-123 (123I). 
    *   *Absent uptake* indicates aplasia or iodine trapping defect.
    *   *Uptake in abnormal location* confirms an ectopic thyroid.
    *   *Normal/increased uptake in normal location* suggests dyshormonogenesis.

**4. Radiological Assessment (Bone Age):**
*   X-ray of the knee and ankles to assess skeletal maturity. 
*   Absence of the upper tibial or lower femoral epiphyses (which normally ossify at 36 weeks gestation) indicates delayed bone age.
*   **Epiphyseal dysgenesis** (stippled, fragmented appearance of the epiphyses) is a pathognomonic sign of fetal/neonatal hypothyroidism.

#### **Management**

*   **Drug of Choice**: Oral **Levothyroxine** (L-thyroxine sodium).
*   **Dosage**: Initiated immediately upon diagnosis at **10–15 µg/kg/day**. (Ensure it is given on an empty stomach and separated from iron or calcium supplements).
*   *Note*: In cases of central hypothyroidism, [[cortisol]] replacement must precede thyroxine replacement to prevent precipitating an acute adrenal crisis.
*   **Monitoring**: 
    *   fT4 normalizes in about 1 week; TSH normalizes in about 1 month.
    *   Monitor fT4 and TSH every 1-2 months during the first year of life, adjusting the dose to maintain fT4 in the upper half of the normal reference range.
*   **Re-evaluation for Transient CH**: In children with suspected transient CH (e.g., normal scan at birth), levothyroxine can be temporarily stopped for 1 month at **3 years of age**, followed by retesting of thyroid function. If normal, therapy can be discontinued.

#### **Prognosis**
*   **Excellent** if detected by newborn screening and treated adequately within the first 2-3 weeks of life. Somatic growth and intellectual development proceed normally.
*   **Poor** if diagnosis is delayed beyond early infancy. Untreated CH results in irreversible mental retardation (historically termed "cretinism") and severe growth failure. Even with later treatment, neuromotor, visuospatial, and language deficits may persist.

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
