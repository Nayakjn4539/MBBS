---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 216
---

# Prevention of coronary heart disease

### **Prevention of Coronary Heart Disease (CHD)**

The preventive attack on Coronary Heart Disease (CHD) relies on a multifactorial approach aimed at eliminating or modifying risk factors. The World Health Organization (WHO) Expert Committee recommends a comprehensive strategy operating across four levels of prevention.

> [!warning] Diagram Alert
> A flowchart depicting the four levels of prevention for Coronary Heart Disease: Primordial Prevention (preserving healthy lifestyles), Primary Prevention (Population and High-Risk Strategies), Secondary Prevention (Early diagnosis, Medical/Surgical treatment), and Tertiary Prevention (Rehabilitation)

---

### **1. Primordial Prevention**
This is a novel approach to primary prevention that focuses on preventing the *emergence and spread* of CHD risk factors in countries or population groups where they have not yet appeared (especially in developing countries).
*   **Key Interventions:**
    *   Preserving traditional, healthy eating patterns.
    *   Maintaining physically active traditional lifestyles.
    *   Discouraging the adoption of westernized, sedentary habits and energy-dense diets from childhood.

### **2. Primary Prevention**
Primary prevention is implemented before the onset of the disease and is divided into two complementary strategies:

#### **A. Population Strategy**
CHD is a mass disease, and this strategy focuses on the whole community. The principle is that even a small reduction in the average risk factor levels of an entire population produces a large reduction in CHD incidence. The goal is to shift the community distribution towards *"biological normality"*.

**1. Dietary Changes (The "Prudent Diet")**
Dietary modification is the principal preventive strategy. 

> **Mnemonic for WHO Prudent Diet Goals:** **CARDIAC**
> *   **C**onsume **C**omplex carbohydrates (increase fruits, vegetables, whole grains)
> *   **A**void **A**lcohol
> *   **R**educe fat intake to 20-30% of total energy
> *   **D**ietary cholesterol < 200 mg/day (or <100 mg/1000 kcal/day)
> *   **I**ntake of saturated fats < 7-10% of total energy
> *   **A**lways keep salt < 5 grams/day
> *   **C**holesterol/HDL ratio < 3.5 

| Dietary Component | WHO Recommended Goal |
| :--- | :--- |
| **Total Fat** | 20–30% of total energy intake |
| **Saturated Fat** | < 10% (Latest guidelines recommend < 7%) |
| **Dietary Cholesterol** | < 100 mg per 1000 kcal/day (or < 200 mg/day) |
| **Salt (Sodium Chloride)** | ≤ 5 grams/day |
| **Carbohydrates** | Increase complex carbohydrates and dietary fiber |

**2. Smoking Cessation**
*   Goal is to achieve a completely *smoke-free society*.
*   Implemented through mass media education, legislative restrictions, heavy taxation, and smoking cessation programs.
*   *Note:* Filter cigarettes do **not** offer a protective effect against CHD.

**3. Blood Pressure Control**
*   A minute reduction of the population's average blood pressure by just **2 to 3 mm Hg** can drastically reduce cardiovascular complications. 
*   Achieved via weight control, salt restriction, and exercise.

**4. Physical Activity**
*   Regular aerobic physical activity (>30 minutes/day on most days) should be incorporated into daily routines to elevate protective HDL levels and manage weight.

#### **B. High-Risk Strategy**
This strategy identifies and targets individuals who are at a highly elevated risk of developing CHD.
*   **Identifying Risk:** Opportunistic screening of individuals using simple tests (Blood Pressure monitoring, Serum Cholesterol measurement). Target groups include:
    *   Heavy smokers
    *   Diabetics and obese individuals
    *   Persons with a strong family history of premature CHD
    *   Young women using Oral Contraceptive Pills (OCPs) combined with smoking.
*   **Specific Advice:** Aggressive risk factor modification, such as starting anti-hypertensive therapy, using nicotine replacement (e.g., nicotine chewing gum) for smoking cessation, and prescribing lipid-lowering drugs.

---

### **3. Secondary Prevention**
The aim of secondary prevention is to halt the disease process, prevent the *recurrence* of myocardial infarction (MI), and prevent disease progression.

*   **Lifestyle Continuation:** Cessation of smoking is the **most effective single means of intervention** post-MI, reducing the risk of a fatal recurrence by **50%**.
*   **Medical Therapy:** 
    *   _Anti-thrombotic agents:_ Aspirin
    *   _Beta-blockers_
    *   _Angiotensin-Converting Enzyme (ACE) inhibitors_
    *   _Lipid-lowering agents:_ Statins
*   **Surgical Therapy (Revascularization):**
    *   **CABG** (Coronary Artery Bypass Grafting)
    *   **PTCA** (Percutaneous Transluminal Coronary Angioplasty) with intracoronary stent placement.
    *   Heart transplantation or pacemaker insertion for severe arrhythmias/cardiac failure.

---

### **4. Tertiary Prevention**
Aims to reduce impairments, minimize suffering, and promote the patient's adjustment to irremediable conditions following severe cardiac events or surgery.
*   **Disability Limitation:** Intensive cardiovascular monitoring and prompt management of heart failure or arrhythmias.
*   **Rehabilitation:** 
    *   *Medical & Physical:* Graded cardiac exercise programs.
    *   *Psychological & Social:* Counseling to overcome depression, occupational retraining, and returning the patient to a socially and economically productive life.

---

### **Clinical Relevance & Epidemiological Pearls**
*   **The Cholesterol/HDL Ratio:** A total cholesterol to HDL ratio of **< 3.5** is the ideal clinical goal for CHD prevention.
*   **Apolipoproteins:** Current evidence suggests that **Apolipoprotein A-I** (major HDL protein) and **Apolipoprotein B** (major LDL protein) are far more accurate predictors of CHD risk than traditional HDL or LDL cholesterol levels.
*   **Tracking of Blood Pressure:** Children whose BP sits at the higher end of the normal distribution curve tend to remain in that higher "track" into adulthood. Identifying this early allows for targeted lifestyle interventions long before CHD develops.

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
