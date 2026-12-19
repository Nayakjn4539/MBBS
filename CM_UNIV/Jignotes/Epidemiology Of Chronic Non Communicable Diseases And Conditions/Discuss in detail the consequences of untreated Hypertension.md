---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 210
---

# Discuss in detail the consequences of untreated Hypertension

### Consequences of Untreated Hypertension (Target Organ Damage)

Hypertension is often called a "silent killer" because it causes insidious damage to various organs with no or mild symptoms. When left untreated, it leads to severe target organ damage. 

**Mnemonic to remember Hypertension Complications: "S H R E K"** 
*(Think of the big, high-pressure ogre wreaking havoc inside the body!)*
*   **S - Stroke:** Transient ischemic attack (TIA), cerebral hemorrhage, dementia, and carotid bruits.
*   **H - Heart:** Left ventricular hypertrophy (LVH), left ventricular strain on ECG, heart failure, myocardial infarction (MI), and angina.
*   **R - Renal impairment:** Raised serum creatinine, proteinuria, and chronic renal failure.
*   **E - Eyes:** Fundal hemorrhages, exudates, and papilledema (Hypertensive retinopathy).
*   **K - Killer Arteries:** Peripheral vascular disease (PVD).

> [!warning] Diagram Alert
> Flowchart showing the progression of sustained high blood pressure leading to multi-organ failure (Brain, Heart, Kidneys, Eyes, and Blood Vessels)

---

### Epidemiological Determinants of Hypertension
*Note: Hypertension is a non-communicable disease, so conventional agent/host factors are adapted to lifestyle and environmental risk factors.*

*   **Agent Factors:** 
    *   *Chemical agents:* High salt (sodium chloride) intake, excessive alcohol consumption, tobacco use, and soft water. 
*   **Host Factors (Non-Modifiable & Modifiable):**
    *   *Non-Modifiable:* Increasing age (especially >40 years), sex, race/ethnicity, and genetic inheritance (polygenic).
    *   *Modifiable:* Obesity, central adiposity, stressful personality, and high heart rate.
*   **Environmental Factors:** Social environment entailing job struggle, competition, urbanization, mental stress, and upper socio-economic groups.

---

### Clinical Picture & "Rule of Halves"
*   **Clinical Presentation:** Most cases are asymptomatic. Advanced cases may present with headaches, dizziness, palpitations, or symptoms of end-organ damage.
*   **The Rule of Halves:** Hypertension is an "iceberg disease". 
    *   Only *half* of the hypertensive subjects in the general population are aware of their condition.
    *   Only *half* of those aware are being treated.
    *   Only *half* of those treated are adequately controlled.

> [!warning] Diagram Alert
> Concentric circles or Iceberg diagram depicting the 'Rule of Halves' in Hypertension - Total population -> Hypertensive -> Diagnosed -> Treated -> Adequately Treated

---

### Control and Management as per NPCDCS
The **National Programme for Prevention and Control of Cancer, Diabetes, Cardiovascular Diseases and Stroke (NPCDCS)** was formulated to integrate the management of non-communicable diseases (NCDs) into the primary health care system.

#### Program Objectives
*   **Health Promotion:** Prevent and control common NCDs through behavior and lifestyle changes.
*   **Early Diagnosis:** Provide early diagnosis and management of common NCDs.
*   **Capacity Building:** Train human resources (doctors, paramedics, nurses) to cope with the NCD burden.
*   **Rehabilitation:** Establish capacity for palliative and rehabilitative care.

#### Organizational Structure and Service Delivery

| Healthcare Level | Key Activities under NPCDCS |
| :--- | :--- |
| **Sub-Centre** | • Health promotion for behavior and lifestyle change.<br>• **Opportunistic screening** of the population **>30 years** using BP measurement and blood glucose strips.<br>• Referral of suspected cases to CHC. |
| **Community Health Centre (CHC)** | • Establishment of **NCD Clinics**.<br>• Diagnosis via blood sugar, lipid profile, X-ray, ultrasound, and ECG.<br>• Management and stabilization of common CVDs.<br>• Nurses undertake home visits for bedridden cases.<br>• Referral of complicated cases to District Hospital. |
| **District Hospital** | • **NCD Clinic** screens persons >30 years for diabetes, hypertension, and CVDs.<br>• Detailed investigations and regular annual assessments.<br>• Management of established CVDs.<br>• Home-based palliative care for chronic, debilitating patients. |

#### Operational Guidelines for Referral and Treatment under NPCDCS
*   **Cut-off for Referral:** Individuals with a systolic BP **>140 mmHg** or diastolic BP **>90 mmHg** are referred to a Medical Officer at the nearest facility for confirmation and initiation of treatment.
*   **Drug Dispensing:** Once diagnosed, patients receive at least a **one-month supply of drugs** from the PHC. Stable patients may receive a three-month supply.
*   **Follow-up & Compliance:** ASHA and ANM workers conduct regular home visits to check treatment compliance, monitor lifestyle changes, and record progress in the health card. The goal is to minimize treatment defaulters.
*   **Urban Health Check-up Scheme:** Specifically targets urban slum populations >30 years and pregnant women of all ages for BP and blood sugar screening.

---

### Prevention of Hypertension

**1. Primary Prevention (Population & High-Risk Strategy)**
*   **Dietary Changes:** **DASH Diet** (Dietary Approaches to Stop Hypertension) - rich in fruits, vegetables, and low-fat dairy.
*   **Salt Reduction:** Restrict sodium intake to < 5g per day (< 100 mmol/day).
*   **Weight Reduction:** Maintain normal Body Mass Index (BMI 18.5–24.9).
*   **Physical Activity:** Regular aerobic physical activity (e.g., brisk walking) for at least 30 minutes/day, most days of the week.
*   **Behavioral Changes:** Moderation of alcohol intake, smoking cessation, and stress management (Yoga, meditation).
*   **Tracking of BP:** Monitoring blood pressure from childhood to identify high-risk individuals early.

**2. Secondary & Tertiary Prevention**
*   **Early Case Detection:** Mass or opportunistic screening of high-risk populations (as done under NPCDCS).
*   **Treatment:** Lifelong anti-hypertensive pharmacotherapy to maintain BP < 140/90 mmHg (ideally 120/80 mmHg) to prevent target organ damage.
*   **Disability Limitation:** Managing complications like stroke, renal failure, or myocardial infarction through specialized tertiary care.

*Clinical Relevance:* Beware of **White Coat Syndrome**, which accounts for 20-50% of newly diagnosed hypertension cases. It is defined as hypertensive BP readings in the clinic but normal readings at home. Ambulatory Blood Pressure Monitoring (ABPM) is strongly indicated here to avoid unnecessary life-long medication.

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
