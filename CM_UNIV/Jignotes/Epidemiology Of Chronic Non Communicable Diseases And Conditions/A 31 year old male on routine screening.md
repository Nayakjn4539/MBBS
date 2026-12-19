---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 189
---

# A 31 year old male on routine screening

### **a) Diagnosis**

Based on the clinical parameters provided, the diagnosis is **Pre-diabetes** with **Pre-hypertension (High Normal Blood Pressure)**. 

*   **Impaired Fasting Glucose (IFG):** Fasting Blood Sugar (FBS) of 120 mg/dL falls in the WHO IFG range of *110 to 125 mg/dL*.
*   **Impaired Glucose Tolerance (IGT):** Postprandial Blood Sugar (PPBS) of 166 mg/dL falls in the WHO IGT range of *140 to 199 mg/dL*.
*   **High Normal Blood Pressure / Pre-hypertension:** Blood pressure of 132/86 mmHg falls in the WHO classification of High Normal (Systolic 130–139 and/or Diastolic 85–89 mmHg) or JNC-7 Pre-hypertension.

___

### **b) Risk Factors for this Condition**

The risk factors for developing impaired glucose tolerance, diabetes, and hypertension are multifactorial and can be classified into:

**1. Non-Modifiable Risk Factors**
*   **Age:** Risk increases steeply with advancing age.
*   **Genetic Factors & Family History:** Polygenic inheritance plays a major role. A strong family history significantly increases the risk of both hypertension and diabetes.
*   **Ethnicity:** Certain ethnicities (e.g., South Asians) are genetically more prone to insulin resistance and central adiposity.

**2. Modifiable Risk Factors**
*   **Obesity:** Especially *central adiposity* (increased waist-to-hip ratio). It induces insulin resistance and increases blood pressure.
*   **Sedentary Lifestyle (Physical Inactivity):** Lack of exercise alters insulin-receptor interaction and contributes to weight gain.
*   **Dietary Factors:** High saturated fat, high salt intake (>5 grams/day), refined carbohydrates, and low dietary fibre.
*   **Substance Abuse:** 
    *   **Alcohol:** High intake promotes obesity and independently raises blood pressure.
    *   **Smoking/Tobacco:** Induces insulin resistance and accelerates vascular damage.
*   **Environmental Stress:** Constant psychosocial stress increases catecholamine levels, raising blood pressure and precipitating metabolic changes.

> **Mnemonic to remember Modifiable Risk Factors:** **"SAD POSE"**
> *   **S**tress
> *   **A**lcohol
> *   **D**iet (High salt/fat, low fibre)
> *   **P**hysical inactivity
> *   **O**besity (Central)
> *   **S**moking
> *   **E**nvironmental/Socio-economic factors

___

### **c) Relevant National Programme and its Activities**

The relevant programme is the **National Programme for Prevention and Control of Cancer, Diabetes, Cardiovascular Diseases and Stroke (NPCDCS)**.

**Activities at Various Levels of Health Care:**

| Level of Health Care | Key Activities under NPCDCS |
| :--- | :--- |
| **Sub-Centre** | • **Health Promotion:** Interpersonal communication, camps, and posters for behavior and lifestyle changes.<br>• **Opportunistic Screening:** Screening of population *above 30 years* using BP measurement and blood glucose strip method.<br>• **Referral:** Suspected cases of diabetes and hypertension are referred to CHCs. |
| **Community Health Centre (CHC)** | • **NCD Clinic:** Diagnosis, management, and stabilization of common cases (out-patient and in-patient).<br>• **Investigations:** Blood sugar, lipid profile, ECG, Ultrasound.<br>• **Home Visits:** Undertaken by nurses for bedridden cases to ensure compliance.<br>• **Referral:** Complicated cases referred to District Hospitals. |
| **District Hospital** | • **District NCD Clinic:** Detailed investigation of high-risk individuals and those referred from CHCs.<br>• **Medical Care:** Regular management and annual assessment of confirmed cases.<br>• **Tertiary Support:** Home-based palliative care for chronic, progressive patients.<br>• **Health Education:** Promotion of healthy lifestyle and counseling for patients and attendants. |

> [!warning] Diagram Alert
> Flowchart demonstrating the referral pathway under NPCDCS from Sub-Centre opportunistic screening -> CHC NCD Clinic -> District Hospital NCD Clinic

___

### **d) Advice to the Patient to Prevent Disease Progression**

Since the patient is in the "Pre-diabetes" and "Pre-hypertension" stage, the disease process is reversible. **Lifestyle modification is the cornerstone of management**.

**1. Dietary Modifications**
*   **DASH Diet (Dietary Approaches to Stop Hypertension):** Emphasize a diet rich in fresh fruits, vegetables, and low-fat dairy products.
*   **Salt Restriction:** Reduce dietary sodium intake to *less than 5 grams per day*. Avoid processed and canned foods.
*   **Fat & Carbohydrates:** Limit saturated fats to <10% of total energy. Switch to complex carbohydrates and increase dietary fibre (e.g., whole grains, legumes).

**2. Physical Activity**
*   Engage in regular, moderate-intensity aerobic physical activity (e.g., brisk walking, swimming, cycling) for **at least 30 minutes a day, on most days of the week** (min 150 mins/week).

**3. Weight Reduction & Maintenance**
*   Maintain a normal Body Mass Index (BMI). *Note: For Asian populations, the normal BMI range is **18.5 to 22.99 kg/m²***.
*   Target a gradual weight loss of 5-10% of total body weight if the patient is overweight, which significantly improves insulin sensitivity and lowers blood pressure.

**4. Substance Avoidance**
*   **Tobacco Cessation:** Strictly avoid smoking or chewing tobacco, as it is a potent multiplier of cardiovascular risk.
*   **Alcohol Moderation:** Abstain from or strictly limit alcohol consumption (no more than 2 drinks/day for men).

**5. Stress Management & Self-Care**
*   Practice yoga, meditation, and adequate sleep hygiene to counteract sympathetic overactivity.
*   **Regular Monitoring:** Advise the patient to monitor BP and blood glucose levels at regular intervals (e.g., every 3-6 months) to track progress.

*Clinical Relevance:* Patients with IGT and High-Normal BP exhibit the **"Tracking Phenomenon"** and the **"Iceberg Phenomenon"**. Without active primary prevention (High-Risk Strategy), they are on a fast track to developing frank Type 2 Diabetes Mellitus and Grade 1 Hypertension, bringing inevitable microvascular and macrovascular complications. Early intervention halts this progression.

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
