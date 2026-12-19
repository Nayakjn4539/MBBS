---
status: pending
tags: []
subject: Surgery
topic: Preoperative Care
up: 32
---

# Risk prediction and Possum Score

### Risk Prediction in Surgery

**Risk prediction** is the cornerstone of modern perioperative care. It involves the identification and accurate quantification of a patient's risk profile to minimize adverse outcomes.

**Objectives of Risk Prediction:**
*   **Consent:** To provide patients with accurate, individualized information regarding mortality and morbidity risks to facilitate informed decision-making.
*   **Optimization:** To identify modifiable risk factors (e.g., anemia, diabetes) that can be improved prior to surgery.
*   **Resource Allocation:** To determine which patients require postoperative admission to critical care units (HDU/ICU).
*   **Audit:** To compare surgical outcomes between different surgeons, units, or time periods by adjusting for case mix (risk-adjustment).

---

### The POSSUM Scoring System

POSSUM stands for **P**hysiologic and **O**perative **S**everity **S**core for the en**U**meration of **M**ortality and **M**orbidity.

*   **Origin:** Developed to assess the quality of surgical care by adjusting for the physiological status of the patient and the severity of the operation.
*   **Function:** It calculates a predicted risk of mortality and morbidity using a complex regression equation based on two component scores: the physiological score and the operative score.
*   **Timing:** Because it includes intraoperative variables (e.g., blood loss, peritoneal soiling), the final score can only be calculated **after surgery**. This makes it an excellent **audit tool** but less useful for preoperative consenting compared to purely preoperative scores like ACS NSQIP.

#### Components of POSSUM
The system assigns a score (1, 2, 4, or 8) to variables in two categories.

**1. Physiological Score (12 Factors)**
*Measured prior to surgery.*

| System | Variables |
| :--- | :--- |
| **General** | Age, Glasgow Coma Scale (GCS) |
| **Cardiovascular** | Cardiac signs (e.g., JVP, cardiomegaly), Pulse rate, Systolic blood pressure, ECG changes |
| **Respiratory** | Respiratory signs (e.g., dyspnea, COPD), Chest X-ray findings |
| **Labs/Metabolic** | [[Hemoglobin]], White blood cell count, Urea, [[Sodium]], [[Potassium]] |

**2. Operative Score (6 Factors)**
*Recorded during or immediately after surgery.*

| Variable | Description |
| :--- | :--- |
| **Operative Severity** | Minor, Moderate, Major, Major+ (Complex) |
| **Multiple Procedures** | Single vs. Multiple procedures performed |
| **Total Blood Loss** | Estimated blood loss (ml) |
| **Peritoneal Soiling** | None, Minor (serous fluid), Major (pus/bowel content) |
| **Malignancy** | None, Primary only, Nodal metastases, Distant metastases |
| **Urgency** | Elective, Scheduled (expedited), Urgent, Emergency (Resuscitation allowed), Emergency (Immediate) |

#### Variants of POSSUM

1.  **P-POSSUM (Portsmouth-POSSUM):**
    *   **Why it exists:** The original POSSUM equation was found to **over-predict mortality**, particularly in low-risk patients (predicting deaths where few occurred).
    *   **Modification:** P-POSSUM uses the exact same 18 variables (12 physiological + 6 operative) but applies a different mathematical regression equation.
    *   **Usage:** It is currently the standard for predicting **mortality** in general surgery audits (e.g., NELA - National Emergency Laparotomy Audit).

2.  **Specialty-specific POSSUMs:**
    *   **V-POSSUM:** Vascular surgery.
    *   **Cr-POSSUM:** Colorectal surgery.
    *   **O-POSSUM:** Oesophagogastric surgery.

> [!warning] Diagram Alert
> flowchart showing the timeline of risk scoring: Pre-op assessment -> Physiological Scoring -> Surgery -> Operative Scoring -> Calculation of P-POSSUM -> Audit/Post-op care planning

---

### Comparison of Risk Scoring Systems

Risk scores can be classified based on whether they predict mortality or morbidity, and whether they require intraoperative data.

| Score System | Full Name | Key Features | Primary Use |
| :--- | :--- | :--- | :--- |
| **ASA Classification** | American Society of Anesthesiologists | Subjective assessment of physical status (Grades I-VI). Does not use specific variables. | Communication between clinicians; Administrative data. |
| **ACS NSQIP** | American College of Surgeons National Surgical Quality Improvement Program | Web-based calculator using 21 pre-operative patient risk factors and the specific procedure code. | **Preoperative consent** (Provides % risk of complications); Does *not* require intraoperative data. |
| **APACHE II** | Acute Physiology and Chronic Health Evaluation | Physiological score primarily for ICU patients. Scores worst values in first 24h. | Predicting mortality in **critically ill** patients. |
| **POSSUM / P-POSSUM** | Physiologic and Operative Severity Score | Uses 12 physio + 6 operative variables. | **Comparative Audit**; Post-operative risk adjustment. |
| **Lee Cardiac Risk Index** | - | Assesses cardiac risk based on history (MI, CHF), insulin use, creatinine, and high-risk surgery type. | Assessing **cardiac complications** in non-cardiac surgery. |

---

### Practical Application in Surgery

**1. The Elective Patient**
*   **Tool:** ACS NSQIP or CPET (Cardiopulmonary Exercise Testing).
*   **Goal:** To obtain informed consent by quoting personalized risk percentages and to plan critical care bed availability.

**2. The Emergency Patient**
*   **Tool:** P-POSSUM or NELA risk score.
*   **Goal:**
    *   To objectively assess severity (e.g., a P-POSSUM mortality risk >5% or >10% often mandates postoperative ICU admission and consultant surgeon/anesthetist presence during surgery).
    *   To benchmark the unit's performance (Observed vs. Expected mortality).

**3. The "High-Risk" Patient**
*   Patients unable to meet metabolic demands of surgery (often defined as inability to perform 4 METs - Metabolic Equivalent Tasks, e.g., climbing a flight of stairs).
*   Scoring systems help quantify this risk objectively rather than relying on "gut feeling".

### Mnemonic for POSSUM Physiological Variables
**"MAPS U R BACH"** (Think of mapping out the patient's physiology)

*   **M**ental Status (GCS)
*   **A**ge
*   **P**ulse
*   **S**odium
*   **U**rea
*   **R**espiratory Signs
*   **B**lood Pressure (Systolic)
*   **A**naemia (Haemoglobin)
*   **C**ardiac Signs
*   **H**eart (ECG)
*   *(Plus Potassium and WBC)*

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
