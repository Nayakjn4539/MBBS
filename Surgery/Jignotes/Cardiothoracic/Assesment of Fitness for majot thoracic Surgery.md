---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 233
---

# Assesment of Fitness for majot thoracic Surgery

### General Preoperative Assessment

The assessment of fitness for major Thoracic Surgery (e.g., lung resection, oesophagectomy) aims to identify patients at high risk of perioperative morbidity and mortality. The physiological stress of major surgery increases oxygen demand by up to 40%.

**Clinical History and Examination**
*   **cardiorespiratory history:** Enquire about Dyspnoea, Orthopnoea, chest pain, and palpitations.
*   **Smoking history:** Smoking cessation is essential prior to surgery to improve outcomes.
*   **Nutritional status:** Assess for weight loss. Patients with high-grade oesophageal tumour stenosis may require nutritional support via a fine-bore Nasogastric Tube or Feeding Jejunostomy while work-up is performed.
*   **Comorbidities:** Identify [[Diabetes Mellitus]], [[Cardiovascular Diseases|Hypertension]], and [[Atherosclerosis|Ischaemic Heart Disease]].

---

### Respiratory Functional Assessment

Evaluation of pulmonary reserve is critical to predict whether the patient can tolerate the loss of lung tissue (in resection) and the physiological insult of thoracotomy.

#### 1. Spirometry
Spirometry is the primary screening tool.
*   **Key Parameters:**
    *   **Forced Expiratory Volume in 1 second (FEV1):** The volume exhaled in the first second of a forced expiration.
    *   **Forced Vital Capacity (FVC):** The total volume exhaled after full inspiration.
    *   **FEV1/FVC Ratio:** Used to distinguish obstructive from restrictive deficits.

> [!warning] Diagram Alert
> Spirometry tracings comparing Normal, Obstructive (asthma/COPD), and Restrictive patterns

| Pattern | FEV1 | FVC | FEV1/FVC Ratio | Clinical Context |
| :--- | :--- | :--- | :--- | :--- |
| **Normal** | Normal | Normal | > 70% | Healthy individual |
| **Obstructive** | Reduced | Normal/Reduced | Reduced (< 70%) | [[Asthma]], [[Chronic Bronchitis\|COPD]] |
| **Restrictive** | Reduced | Reduced | Normal/High | Pulmonary Fibrosis, Chest wall deformity |

#### 2. Gas Exchange Capacity
*   **Diffusing Capacity of the Lung for Carbon Monoxide (DLCO):** Assesses the alveolar-capillary membrane function. It is a strong predictor of postoperative complications.
*   **Arterial Blood Gases (ABG):** Essential to establish baseline oxygenation and ventilation status.

**Normal Arterial Blood Gas Values**
*   **pH:** 7.35–7.45
*   **PaCO2:** 4.5–6.0 kPa (35–50 mmHg)
*   **PaO2:** 11–14 kPa (83–105 mmHg)
*   **Bicarbonate:** 22–28 mmol/L
*   **Base Excess:** -2 to +2

---

### Prediction of Postoperative Lung Function

In lung resection surgery (e.g., lobectomy or pneumonectomy), it is vital to calculate the **Predicted Postoperative FEV1 (ppoFEV1)** and **ppoDLCO**. This estimation relies on the anatomical loss of functioning lung tissue.

**Calculation Method:**
The lung is divided into **19 bronchopulmonary segments** (Right lung: 10, Left lung: 9). The calculation assumes all segments contribute equally to function (unless a ventilation/perfusion scan proves otherwise).

**Formula:**
$$ \text{ppoFEV1} = \text{Preoperative FEV1} \times \frac{19 - \text{Number of segments to be removed}}{19} $$

**Example:**
*   A patient has a preoperative FEV1 of 2.5 L (85% predicted).
*   Planned surgery: Left Upper Lobectomy (removal of 5 segments).
*   Calculation: $((19 - 5) / 19) \times 85\% = 62.6\%$ predicted postoperative function.

**Interpretation:**
*   **> 40% predicted:** Generally considered safe for resection.
*   **< 40% predicted:** High risk of postoperative Dyspnoea and complications. However, surgery may still be offered if the patient accepts the risks and quality of life implications.

---

### Cardiovascular Assessment

Major thoracic surgery places significant strain on the heart.

*   **Electrocardiogram (ECG):** Mandatory to detect arrhythmias, previous Myocardial Infarction, or hypertrophy.
*   **Echocardiography:** Indicated if there are murmurs, history of heart failure, or abnormal ECG. Assesses valvular function and Left Ventricular Ejection Fraction.
*   **Functional Capacity (METs):**
    *   Functional fitness is judged by **Metabolic Equivalent Tasks (METs)**.
    *   **1 MET** = Oxygen consumption at rest (~3.5 mL/kg/min).
    *   Ability to perform **> 4 METs** (e.g., climbing one flight of stairs) is generally required for surgery.
*   **Cardiopulmonary Exercise Testing (CPET):**
    *   This is the gold standard for high-risk patients.
    *   It measures **VO2 peak** (peak oxygen consumption).
    *   Low VO2 peak indicates poor cardiopulmonary reserve and higher perioperative mortality.

**NYHA Classification of Heart Failure**
1.  **Class I:** No limitation of physical activity.
2.  **Class II:** Slight limitation; comfortable at rest, but ordinary activity causes fatigue/dyspnoea.
3.  **Class III:** Marked limitation; comfortable at rest, but less than ordinary activity causes symptoms.
4.  **Class IV:** Unable to carry out physical activity without discomfort; symptoms present at rest.

---

### Pre-habilitation and Optimization

Before surgery, an **Enhanced Recovery After Surgery (ERAS)** pathway should be initiated to optimize the patient.

1.  **Chest Physiotherapy:** Including **Incentive Spirometry** exercises to improve lung volume and clearance of secretions.
2.  **Smoking Cessation:** Alcohol and tobacco must be stopped to reduce secretions and improve healing.
3.  **Correction of Comorbidities:** Optimization of Diabetes Mellitus and Hypertension.
4.  **Nutritional Support:** Correction of malnutrition/anaemia prior to surgery.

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
