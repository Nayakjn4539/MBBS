---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 239
---

# Uses of Thyroid Hormones

Exogenous thyroid hormones, primarily **Levothyroxine** (synthetic T4) and **Liothyronine** (synthetic T3), are extensively used in clinical practice. Their indications span from simple hormonal replacement to emergency critical care and oncological suppression. 

#### 1. Replacement Therapy in Hypothyroidism
The most common indication for exogenous thyroid hormone administration is to replace deficient endogenous hormones. **Levothyroxine** is the drug of choice (DOC) because of its long half-life, steady blood levels, and conversion to T3 in peripheral tissues.

*   **Adult Myxoedema (Primary[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]):** 
    *   Lifelong maintenance therapy is required.
    *   The goal is to reverse the clinical signs (sluggishness, weight gain, bradycardia) and normalize serum **[[Thyroid-Stimulating Hormone]]** (**TSH**) levels.
    *   Usually administered orally on an empty stomach (30-60 minutes before breakfast) to maximize absorption.
*   **[[Cretinism]] (Congenital Hypothyroidism):** 
    *   Immediate and aggressive treatment is absolutely critical.
    *   Delay in starting **Levothyroxine** can lead to irreversible mental retardation and stunted skeletal growth. 
*   **Pregnancy-induced Hypothyroidism:** 
    *   During pregnancy, the demand for thyroid hormones increases due to increased **[[Thyroxine-Binding Globulin]]** (**TBG**) and fetal requirements. 
    *   Dosages of **Levothyroxine** often need to be increased to maintain normal physiological function and prevent fetal developmental issues.

#### 2. Emergency Management: Myxoedema Coma
**Myxoedema Coma** is a rare, life-threatening decompensation of hypothyroidism characterized by extreme hypothermia, respiratory depression, bradycardia, and altered sensorium.
*   **Treatment:** Requires immediate Intravenous (IV) administration of thyroid hormones because gastrointestinal absorption is unreliable in a comatose patient.
*   **Drug Choice:** IV **Levothyroxine** is standard, but IV **Liothyronine** (T3) is often preferred initially because of its rapid onset of action and because peripheral conversion of T4 to T3 is severely impaired in critical illness.

#### 3. Suppressive Therapy for Thyroid Malignancy
Thyroid hormones are used not just to replace deficits, but to actively suppress the pituitary gland in certain oncological conditions.
*   **Papillary Thyroid Carcinoma and Follicular Thyroid Carcinoma:** 
    *   **TSH** acts as a trophic (growth-promoting) factor for thyroid tissue, including well-differentiated thyroid cancer cells.
    *   After surgical thyroidectomy and radioactive iodine ablation, high-dose **Levothyroxine** is given to deliberately suppress **TSH** levels to below the normal reference range. This prevents tumour recurrence and metastasis.

> [!warning] Diagram Alert
> flowchart depicting the negative feedback loop where high doses of exogenous levothyroxine suppress the pituitary release of TSH, leading to the starvation of TSH-dependent thyroid carcinoma cells

#### 4. Management of Non-Toxic Goiter and Thyroid Nodules
*   **Simple Goiter / Nodular Thyroid Disease:** 
    *   If the **TSH** is elevated, **Levothyroxine** may be administered to bring the **TSH** into the lower portion of the reference range. 
    *   This reduces the continuous stimulation of the thyroid gland, which can shrink the goiter or halt the further enlargement of **Thyroid Nodules**. (Note: Routine suppressive therapy in strictly euthyroid patients is generally not recommended due to cardiovascular and bone density risks).

#### 5. Diagnostic and Preparation Uses (Liothyronine)
*   **Preparation for Radioactive Iodine Therapy:**
    *   Patients with thyroid cancer undergoing **Radioactive Iodine Ablation** need high endogenous **TSH** to stimulate the uptake of iodine into any remnant cancer cells. 
    *   Because T4 has a very long half-life, patients are temporarily switched to short-acting oral **Liothyronine** (T3). The T3 is then stopped 2 weeks before the scan, allowing it to clear the body rapidly. This triggers a swift, massive spike in endogenous **TSH**, preparing the body for optimal radioactive iodine uptake.

---

### Comparison of Exogenous Thyroid Hormones

| Feature | **Levothyroxine** (T4) | **Liothyronine** (T3) |
| :--- | :--- | :--- |
| **Duration of Action** | Long acting (Half-life ~7 days) | Short acting (Half-life ~1 day) |
| **Potency** | Less potent | Highly potent (Fast onset) |
| **Clinical Use** | Routine daily replacement, suppressive therapy | Acute emergencies (**Myxoedema Coma**), preparation for radioactive scans |
| **Administration Route** | Oral (DOC for replacement), IV | IV (Emergency), Oral |

---

### Important Clinical Pearl & Precaution
*   **Panhypopituitarism (Pituitary Failure):** In a patient with combined pituitary deficiencies, **[[Glucocorticoids]]** (like **[[Hydrocortisone]]**) **MUST** be administered *before* initiating thyroid hormone replacement. 
*   *Why?* Thyroid hormones rapidly increase the basal metabolic rate, which accelerates the hepatic clearance of cortisol. If the patient has co-existing adrenal insufficiency, giving **Levothyroxine** first will quickly deplete whatever little cortisol they have, precipitating a fatal **Adrenal Crisis**.

---

### ðŸ§  Mnemonic to Remember the Uses of Thyroid Hormones
Remember the word **MATCH**:
*   **M**yxoedema coma (Emergency IV T3/T4)
*   **A**dult primary hypothyroidism (Routine replacement)
*   **T**hyroid cancer (TSH suppression)
*   **C**retinism (Congenital hypothyroidism)
*   **H**ypopituitarism caution (Always give steroids before T4)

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
