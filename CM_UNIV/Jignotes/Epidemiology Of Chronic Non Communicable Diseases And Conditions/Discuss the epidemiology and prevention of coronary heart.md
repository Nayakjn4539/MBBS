---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 193
---

# Discuss the epidemiology and prevention of coronary heart

### **Epidemiology of Coronary Heart Disease (CHD)**

**Definition**
Coronary Heart Disease (CHD) or Ischemic Heart Disease (IHD) is defined as the impairment of heart function due to inadequate blood flow to the heart compared to its needs, which is caused by obstructive changes in the coronary circulation.

**Magnitude and Distribution**
*   **Global:** CHD is termed the "modern epidemic" and is the number one cause of death globally. It accounts for 25-30% of deaths in most industrialized nations. 
*   **India:** CHD is occurring a decade earlier in India compared to developed nations. The prevalence is 2-3 times higher in urban areas compared to rural areas. 

**Clinical Manifestations**
The disease may present as angina pectoris (effort-induced chest pain), myocardial infarction (heart attack), cardiac failure, irregularities of the heart, or sudden death. 
*   *Clinical Relevance:* A classic presentation of a heart attack includes pain or discomfort in the center of the chest that radiates to the arms, left shoulder, jaw, or back, often accompanied by shortness of breath, cold sweats, and pallor. 

**Epidemiological Determinants (Risk Factors)**
The etiology of CHD is multifactorial and strongly linked to lifestyle and behavior.

| **Modifiable Risk Factors** | **Non-Modifiable Risk Factors** |
| :--- | :--- |
| Cigarette Smoking (causes 25% of CHD deaths under 65 yrs) | Age (risk increases with advancing age) |
| High Blood Pressure (single most useful predictor) | Sex (Males > Females) |
| Elevated Serum Cholesterol (High LDL, Low HDL) | Family History of premature CHD |
| Diabetes Mellitus (risk is 2-3 times higher) | Genetic Factors |
| Obesity & Sedentary Habits | Personality (Type A: competitive, aggressive, hostile) |
| Stress, High Alcohol Intake, and Oral Contraceptives | |

> **Mnemonic for Modifiable Risk Factors:**
> **S**ome **H**eavy **O**striches **D**rink **C**ola **A**nd **S**leep
> (**S**moking, **H**ypertension, **O**besity, **D**iabetes, **C**holesterol, **A**lcohol, **S**edentary lifestyle)

> [!warning] Diagram Alert
> Web of causation for myocardial infarction illustrating the complex interactions between lack of physical exercise, stress, high-fat diet, obesity, hypertension, and smoking leading to coronary atherosclerosis and occlusion.

---

### **Prevention of Coronary Heart Disease**

**1. Primordial Prevention**
*   Targeted at preventing the *emergence* of risk factors in populations where they have not yet appeared.
*   Involves preserving traditional, healthy eating patterns and lifestyles, particularly in developing countries, to stop the epidemic before it starts. 

**2. Primary Prevention**
Action taken prior to the onset of disease to eliminate risk factors. It utilizes two complementary strategies:
*   **Population Strategy:** Aims to shift the whole community's risk-factor distribution toward "biological normality".
    *   *Prudent Diet:* Limit total fat intake to <20-30% of total energy, saturated fats to <10%, and dietary cholesterol to <100 mg/1000 kcal/day. Salt intake should be reduced to <5g/day, and complex carbohydrate consumption (fruits, veggies, whole grains) should be increased. 
    *   *Smoking Cessation:* Comprehensive health education and legislation to achieve a smoke-free society.
    *   *Physical Activity:* Encouraging regular aerobic exercise to reduce weight, blood lipids, and blood pressure.
*   **High-Risk Strategy:** 
    *   Identifying individuals at special risk (e.g., strong family history, obesity, heavy smokers) via screening tests for blood pressure and serum cholesterol. 
    *   Providing specific advice and interventions (e.g., lipid-lowering drugs, anti-hypertensives, and nicotine replacement therapies) to control these identified risks. 

**3. Secondary Prevention**
*   Aimed at halting disease progression, preventing recurrences, and limiting complications.
*   **Early Diagnosis & Treatment:** Requires prompt initiation of medications such as Aspirin, Beta-blockers, ACE inhibitors, and Statins. Used together with smoking cessation, these can prevent nearly 75% of recurrent vascular events.
*   **Revascularization Procedures:** Coronary Artery Bypass Grafting (CABG) and Percutaneous Transluminal Coronary Angioplasty (PTCA) for severely symptomatic patients.

**4. Tertiary Prevention**
*   Focuses on the medical, psychological, and social rehabilitation of patients who have suffered a myocardial infarction or undergone cardiac surgery, ensuring they can return to a socially and economically productive life.

---

### **Contributions of National Program for Prevention**

The Government of India integrated major non-communicable diseases under the **National Programme for Prevention and Control of Cancer, Diabetes, Cardiovascular Diseases and Stroke (NPCDCS)**.

**Objectives of NPCDCS:**
*   Prevent and control common NCDs through behavior and lifestyle changes.
*   Provide early diagnosis and management of CVDs.
*   Build capacity of health personnel at various levels of healthcare.
*   Establish and develop capacity for palliative and rehabilitative care.

**Program Interventions at Different Healthcare Levels:**

1.  <u>**At the Sub-Centre (and Health & Wellness Centres):**</u>
    *   **Health Promotion:** Organizing camps and using interpersonal communication to foster behavior change (e.g., healthy diet, avoiding tobacco).
    *   **Opportunistic Screening:** Screening individuals over 30 years of age for blood pressure and blood glucose.
    *   **Referral:** Suspected cases of hypertension or diabetes are referred to Community Health Centres (CHCs) for further diagnosis.

2.  <u>**At the Community Health Centre (CHC):**</u>
    *   **NCD Clinics:** Established to confirm diagnoses using laboratory tests like lipid profiles, blood sugar measurements, X-rays, and ECGs.
    *   **Management:** Stabilization and management of common CVD cases.
    *   **Outreach:** Nurses conduct home visits for bedridden patients and supervise peripheral health workers.

3.  <u>**At the District Hospital:**</u>
    *   **Specialized NCD Clinics:** Screen individuals above 30 years and provide detailed investigations for high-risk referrals.
    *   **Advanced Care:** Regular clinical management of established cardiovascular diseases and provision of home-based palliative care for debilitating cases.

4.  <u>**Recent Innovations:**</u>
    *   **Ayushman Bharat - Health and Wellness Centres (AB-HWCs):** NPCDCS has been integrated into the comprehensive primary healthcare model of AB-HWCs, expanding free screening, essential drugs, diagnostic services, and wellness activities (like Yoga) directly to the community level.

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
