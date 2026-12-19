---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 138
---
# Parathyroid Gland - Hypoparathyroidism

# Hypoparathyroidism

## Definition
Hypoparathyroidism is a clinical condition characterized by the underproduction of [[parathyroid hormone]] (PTH) or the insensitivity of tissues to its action. This deficiency leads to hypocalcaemia and hyperphosphataemia.

*   **Biochemical definition:** PTH level <10 pg/mL (normal range 10–65 pg/mL) with concomitant hypocalcaemia.
*   **Permanent Hypoparathyroidism:** Defined as the requirement for therapeutic [[Vitamin D]] and/or [[calcium]] replacement for more than 6 months after surgery, or a fasting albumin-corrected serum calcium below 8.0 mg/dL.

## Etiology

### 1. Iatrogenic (Post-Surgical)
This is the most common cause of hypoparathyroidism.
*   **Mechanism:**
    *   Inadvertent removal of the [[parathyroid glands]] during total thyroidectomy, parathyroidectomy, or radical neck dissection.
    *   Infarction due to damage to the end-arteries supplying the glands (vascular insult), specifically the inferior thyroid artery.
*   **Incidence:** Permanent hypoparathyroidism occurs in <1% of thyroidectomies but is higher in total thyroidectomy with central neck dissection.
*   **Timeline:** Usually presents dramatically 2–5 days post-operatively.

### 2. Congenital
*   **[[DiGeorge Syndrome]] (22q11 deletion):** Associated with thymic aplasia, cardiac defects, and parathyroid hypoplasia.
    *   *Mnemonic:* **CATCH 22**
        *   **C**ardiac anomalies
        *   **A**bnormal facies
        *   **T**hymic hypoplasia
        *   **C**left palate
        *   **H**ypocalcemia
        *   **22**q11 deletion

### 3. Autoimmune
*   May occur as part of Autoimmune Polyglandular Syndrome type 1 (APS-1).

### 4. Metabolic
*   **Severe [[Hypomagnesemia]]:** Magnesium is required for PTH secretion and action. Chronic magnesium deficiency (e.g., in alcoholism or malabsorption) can cause reversible hypoparathyroidism.

### 5. Infiltrative Diseases
*   [[Wilson's disease]], [[Hemochromatosis]], or metastatic cancer (rare).

## Clinical Features
The clinical presentation depends on the acuity and severity of the hypocalcaemia.

### Acute Manifestations (Post-operative)
Symptoms usually start 48–72 hours after surgery.
*   **Neuromuscular Excitability:**
    *   **Early:** Perioral numbness (circumoral paresthesia), tingling in fingertips and toes.
    *   **Progression:** Muscle cramps, carpopedal spasm (tetany), laryngeal spasm (stridor), and generalized [[seizures]].
    *   **Respiratory:** Respiratory muscle paralysis is a potential cause of death.
*   **Cardiovascular:** Prolonged [[QT interval]] on ECG.
*   **Psychiatric:** Irritability, anxiety, and confusion.

### Chronic Manifestations
*   **Neurological:** Papilloedema (increased intracranial pressure), calcification of the [[basal ganglia]], parkinsonism.
*   **Ophthalmological:** Subcapsular cataracts.
*   **Dermatological:** Dry skin, brittle nails, coarse hair, and defects in tooth enamel (if onset in childhood).

## Physical Examination Signs

> [!warning] Diagram Alert
> Illustration of Trousseau's sign showing the obstetrician's hand position and Chvostek's sign showing facial twitching

| Sign | Description | Significance |
| :--- | :--- | :--- |
| **Chvostek's Sign** | Tapping the [[facial nerve]] just anterior to the ear (over the parotid) causes twitching of the ipsilateral facial muscles (lip/nose). | Indicates latent tetany (neuromuscular hyperexcitability). |
| **Trousseau's Sign** | Inflation of a sphygmomanometer cuff above systolic pressure for 3 minutes precipitates **carpopedal spasm**. | More specific than Chvostek's sign. Also known as the **"Obstetrician's hand"**. |

## Investigations

1.  **Serum Electrolytes:**
    *   **Calcium:** Low (Total and Ionized).
    *   **Phosphate:** High (Hyperphosphataemia).
    *   **Magnesium:** Check to rule out hypomagnesemia.
2.  **Parathyroid Hormone (PTH):** Low or undetectable in the presence of hypocalcemia.
3.  **ECG:** Prolonged QT interval which may predispose to ventricular arrhythmias.
4.  **Urine:** Low urinary calcium excretion (due to low filtered load, despite loss of PTH-mediated reabsorption).

## Management

### 1. Acute Management (Hypocalcemic Crisis/Tetany)
This is a medical emergency.
*   **Airway:** Ensure patent airway; rule out laryngeal spasm.
*   **IV Calcium:** Administration of Calcium Gluconate.
    *   **Dose:** 10 mL of 10% Calcium Gluconate IV over 10 minutes.
    *   *Caution:* Rapid infusion can cause cardiac arrest.
*   **Magnesium:** If hypomagnesemia is present, administer Magnesium sulphate (e.g., 2g IV).

### 2. Chronic Management
The goal is to maintain serum calcium in the low-normal range (8.0–8.5 mg/dL) to prevent symptoms while avoiding hypercalciuria and kidney stones.
*   **Oral Calcium:** Calcium carbonate or calcium citrate supplements (1–3 g/day).
*   **Vitamin D Analogues:**
    *   Since PTH is required for the conversion of Vitamin D to its active form in the kidney, native Vitamin D (cholecalciferol) is often ineffective.
    *   **Active Metabolites:** [[1,25-Dihydroxycholecalciferol|Calcitriol]] (1,25-dihydroxyvitamin D3) or Alfacalcidol are the drugs of choice.
*   **Diet:** Low phosphate diet may be recommended.
*   **Recombinant PTH:** Used in selected refractory cases (not first-line).

### 3. Prevention during Thyroid Surgery
*   Meticulous identification and preservation of parathyroid glands and their blood supply (branches of inferior thyroid artery).
*   **Auto-transplantation:** If a gland is devascularized or inadvertently removed, it should be minced and implanted into the sternocleidomastoid or brachioradialis muscle.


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
