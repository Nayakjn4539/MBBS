---
status: pending
tags: []
subject: Surgery
topic: Transplant-Lung
up: 471
---
# Indications and Patient Selection for Lung Transplantation

[[Lung Transplantation]] is a therapeutic option reserved for patients with end-stage lung disease who have exhausted all medical management options and have a limited life expectancy. The goal is to provide a survival benefit and improve the quality of life.

### 1. Primary Indications for Lung Transplantation

The indications are generally categorized based on the underlying pathology: obstructive, restrictive, septic/suppurative, and vascular diseases.

| Disease Category | Specific Conditions | Notes |
| :--- | :--- | :--- |
| **Obstructive Lung Disease** | • Chronic Obstructive Pulmonary Disease (COPD)<br>• [[Alpha 1 antitrypsin\|Alpha-1 Antitrypsin Deficiency]]<br>• [[Emphysema]] | These constitute the most common indication for lung transplantation. Referral is usually considered when the BODE index (Body mass index, obstruction, dyspnea, and exercise capacity) is high. |
| **Restrictive Lung Disease** | • [[Idiopathic Pulmonary Fibrosis]] (IPF)<br>• Interstitial Lung Disease (ILD) of other causes<br>• [[Sarcoidosis]] | Patients with IPF have a high mortality rate on the waiting list; therefore, early referral is crucial. |
| **Septic/Suppurative Lung Disease** | • [[Cystic Fibrosis]] (CF)<br>• Non-CF [[Bronchiectasis]] | Usually requires **bilateral** lung transplantation to prevent cross-contamination from the remaining septic lung. |
| **Pulmonary Vascular Disease** | • Primary Pulmonary Hypertension (PPH)<br>• [[Heart Disease in Pregnancy#Eisenmenger Syndrome\|Eisenmenger Syndrome]] | Depending on right ventricular function, these patients may require a Heart-Lung Transplant. |

### 2. Criteria for Patient Selection (The "Transplant Window")

The selection process aims to identify patients who are "sick enough" to need the organ but "well enough" to survive the surgery and the rigorous post-operative course.

**General Referral Criteria:**
*   Life expectancy is predicted to be < 24–36 months without transplantation.
*   NYHA (New York Heart Association) Functional Class III or IV.
*   Refractory symptoms despite maximal medical therapy (including rehabilitation and oxygen).

**Disease-Specific Referral Thresholds:**

*   **COPD:**
    *   BODE index score of 7–10.
    *   History of hospitalization for exacerbation associated with acute hypercapnia ($PCO_2$ > 50 mmHg).
    *   [[Pulmonary Hypertension]] or Cor Pulmonale.
    *   $FEV_1$ < 20% predicted.

*   **Cystic Fibrosis:**
    *   $FEV_1$ < 30% predicted.
    *   Rapid decline in $FEV_1$.
    *   Frequent hospitalization for pulmonary exacerbations.
    *   Massive [[Haemoptysis]] or recurrent [[Pneumothorax]].

*   **Pulmonary Fibrosis:**
    *   Histologic or radiographic evidence of [[Universal Immunization Program and NIS|UIP]] (Usual Interstitial Pneumonitis).
    *   Significant drop in FVC (Forced Vital Capacity) or $DL_{CO}$ (Diffusing capacity of the lung for carbon monoxide) over 6 months.
    *   Oxygen requirement at rest.

> [!warning] Diagram Alert
> Flowchart depicting the 'Transplant Window' - The zone between 'Too Healthy' (Survival > 2 years) and 'Too Sick' (Multi-organ failure/sepsis).

### 3. Contraindications

To ensure optimal utilization of scarce donor organs, strict contraindications are applied.

**Absolute Contraindications:**
*   **Active Malignancy:** History of malignancy within the last 2–5 years (excluding non-melanoma skin cancer).
*   **Major Organ Failure:** Significant dysfunction of other vital organs (e.g., [[Acute renal failure\|Renal Failure]] not correctable by transplant, advanced [[Primary Biliary Cirrhosis|Liver Cirrhosis]]).
*   **Active Infection:** Uncontrolled systemic infection or sepsis (e.g., HIV with high viral load, active [[Hepatitis B]] or [[Hepatitis C]]). *Note: Controlled HIV/Hepatitis is increasingly considered a relative rather than absolute contraindication in some centers.*
*   **Substance Abuse:** Active smoking, alcohol dependency, or illicit drug use (usually requires 6 months of documented abstinence).
*   **Severe Psychiatric Illness:** Conditions that impair the ability to comply with complex postoperative immunosuppression and follow-up.

**Relative Contraindications:**
*   **Age:** Generally >65 years for bilateral and >70 years for single lung transplant (biological age is often more important than chronological age).
*   **Poor Rehabilitation Potential:** Severe osteoporosis, severe musculoskeletal disease, or profound deconditioning.
*   **Obesity:** BMI > 30–35 kg/m².
*   **High-dose Corticosteroids:** Chronic use of high-dose steroids (impairs healing).

### 4. Types of Procedures Selected

The choice of procedure depends on the underlying pathology and donor availability.

*   **Single Lung Transplant:** Often used for IPF or [[Chronic Bronchitis|COPD]]. Maximizes the donor pool (one donor can save two recipients).
*   **Bilateral (Double) Lung Transplant:** Mandatory for **septic lung diseases** (e.g., Cystic Fibrosis, Bronchiectasis) to remove the reservoir of infection. Also preferred for young patients and those with Pulmonary Hypertension.
*   **Heart-Lung Transplant:** Indicated for patients with Eisenmenger Syndrome or end-stage lung disease with unrecoverable right heart failure.

### 5. Preoperative Assessment (The Work-up)

A comprehensive multidisciplinary assessment is required before listing:
*   **Pulmonary:** Spirometry, lung volumes, diffusion capacity, V/Q scan, High-Resolution CT (HRCT).
*   **Cardiac:** Echocardiogram (to assess Right Ventricular function), Left and Right heart catheterization.
*   **Infectious:** Screening for occult infections (dental, sinus clearance is vital in CF patients).
*   **Psychosocial:** Evaluation of social support network, financial status, and psychological stability.

---
### Mnemonic for Contraindications: **M-O-S-T**
*   **M** - Malignancy (Active)
*   **O** - Organ Failure (Systemic/Extra-pulmonary)
*   **S** - Sepsis (Uncontrolled infection)
*   **T** - Tobacco/Substance abuse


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
