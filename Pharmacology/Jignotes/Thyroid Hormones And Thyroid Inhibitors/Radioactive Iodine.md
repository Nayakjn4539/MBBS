---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 244
---

# Radioactive Iodine

### Radioactive Iodine (I-131)

**Radioactive Iodine (131I)** is a critical therapeutic and diagnostic agent used extensively in endocrinology for the management of hyperthyroid states and thyroid malignancies. It leverages the unique iodine-concentrating ability of the [[thyroid gland]] to deliver targeted local radiotherapy.

#### Basic Properties and Pharmacokinetics
*   **Isotope Profile:** The stable isotope of [[iodine]] is 127I. The most common radioactive isotope used therapeutically is 131I.
*   **Half-life ($t_{1/2}$):** 8 days. The radioactivity is effectively eliminated from the body within 2 months (56 days).
*   **Administration:** Given orally as a solution or capsule of sodium iodide 131I. 
*   **Emissions:** Emits two types of radiation:
    *   **$\beta$ particles (Beta):** Penetrate only 0.5–2 mm into tissue. Responsible for the local therapeutic/cytotoxic effects.
    *   **$\gamma$ rays (Gamma):** Penetrate completely through tissue without causing local damage. Responsible for diagnostic capabilities (detectable by external scanning/counters).

> [!warning] Diagram Alert
> flowchart showing the uptake of radioactive iodine via the sodium-iodide symporter into thyroid follicular cells, incorporation into colloid, and subsequent emission of beta particles leading to localized cellular necrosis

#### Mechanism of Action
1.  **Uptake:** After oral administration, sodium iodide 131I is rapidly absorbed and efficiently trapped by the thyroid gland via the Na+/I- symporter (NIS).
2.  **Incorporation:** It is incorporated into iodoamino acids and deposited within the thyroid colloid of the follicles.
3.  **Targeted Destruction:** The locally emitted $\beta$ particles act almost exclusively on the parenchymal cells of the thyroid follicles. This radiation induces cellular pyknosis and [[Tissue Necrosis|necrosis]], eventually leading to [[fibrosis]] and volumetric reduction of the thyroid gland. Surrounding structures (e.g., [[parathyroid glands]]) are spared due to the short penetration range of the $\beta$ particles.

#### Clinical Indications and Dosing
| Indication | Dosage Range | Clinical Notes |
| :--- | :--- | :--- |
| **Diagnostic Scanning** | 25–100 $\mu$Ci (microcuries) | Used to assess thyroid size and radioactive iodine uptake (RAIU) without damaging the gland. |
| **[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]** | 3–15 mCi (millicuries) | Treatment of choice for [[Graves Disease\|Graves' disease]] (especially in the elderly or those with heart disease) and toxic nodular goiter. Aim is partial or complete ablation. |
| **Thyroid Carcinoma** | 30–150 mCi (millicuries) | Used post-thyroidectomy for ablation of residual tissue and treatment of metastatic well-differentiated thyroid cancer. Requires elevated [[thyroid-stimulating hormone]] (TSH) levels for optimal uptake (achieved by withdrawing levothyroxine therapy for ~4 weeks prior). |

#### Advantages of 131I Therapy
*   **High Cure Rate:** A single dose cures up to 80% of hyperthyroid patients. (Approximately 20% may require a second dose after 3 months).
*   **Non-invasive:** Avoids surgical complications such as damage to the recurrent laryngeal nerve and subsequent [[Vocal Cord Palsies#Vocal Cord Paralysis|vocal cord paralysis]], or damage to the parathyroid glands causing [[hypoparathyroidism]].
*   **Cost-effective and Simple:** Orally administered and generally well-tolerated.

#### Disadvantages and Adverse Effects
*   **Delayed Onset of Action:** The therapeutic effect is not immediate. Symptom relief begins after 2 weeks, with maximum benefit at 2 to 4 months. **Bridging therapy** with beta blockers (e.g., propranolol) and/or [[antithyroid drugs]] (e.g., methimazole, propylthiouracil) is often required.
*   **Permanent [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]:** The most common and inevitable consequence of therapeutic 131I, requiring lifelong thyroid hormone replacement therapy with levothyroxine.
*   **Worsening of Ophthalmopathy:** May transiently exacerbate the ocular manifestations of Graves' disease.

#### Contraindications
*   **Pregnancy:** Strictly contraindicated. 131I crosses the placenta and actively concentrates in the fetal thyroid gland, causing irreversible fetal hypothyroidism and [[cretinism]].
*   **Lactation:** 131I is secreted into breast milk, putting the nursing infant at high risk for thyroid destruction.
*   **Young Children:** Generally avoided in young children due to the potential, albeit heavily debated, lifelong risk of secondary radiation-induced malignancies.

#### Mnemonic for 131I Pharmacology
To remember the key facts about 131I, remember it destroys the **T-H-Y-R-O-I-D**:
*   **T** - **T**argeted therapy (highly specific to thyroid follicles)
*   **H** - **H**ypothyroidism is the primary outcome/side effect
*   **Y** - **Y**ields both $\beta$ (treatment) and $\gamma$ (scanning) rays
*   **R** - **R**equires 8 days for its physical half-life
*   **O** - **O**ral administration
*   **I** - **I**nfants & In-utero (pregnancy) are absolute contraindications
*   **D** - **D**elayed onset of action (2–4 months for maximum effect)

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
