---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 198
---

### **Risk Factors for Hypertension**

Hypertension is a chronic condition of paramount public health concern and the most prevalent cardiovascular disorder. Its etiology is multifactorial, and the risk factors are broadly classified into **Non-modifiable** and **Modifiable** categories. 

---

### **1. Non-Modifiable Risk Factors**
These factors are immutable and represent the genetic and demographic background of the host.

1. **Age**: Blood pressure (BP) progressively rises with age in both sexes, especially after 40 years. This rise reflects an accumulation of environmental influences and genetically programmed senescence.
2. **Sex**: 
   * *Early life*: No significant difference between sexes.
   * *Adolescence to Middle age*: Men display higher average BP levels.
   * *Late life*: The pattern reverses, and older females tend to have higher BP, likely due to post-menopausal hormonal changes.
3. **Genetic Factors (Heredity)**: Hypertension has a _polygenic inheritance_ pattern. 
   * Monozygotic twins show a stronger correlation in BP values than zygotic twins.
   * If both parents are normotensive, the child has a 3% risk; if one parent is hypertensive, the risk is 28%; if both are hypertensive, the risk leaps to 45%.
4. **Ethnicity**: Hypertension is consistently more prevalent in black communities (e.g., African Americans) compared to other ethnic groups, with differences widening by the sixth decade of life.

---

### **2. Modifiable Risk Factors**
These factors are heavily influenced by lifestyle and environment and form the core targets for primary and secondary prevention strategies.

1. **Obesity**: There is a direct relationship between weight gain and BP. _Central obesity_ (indicated by an increased waist-to-hip ratio) is a prime determinant. BP usually falls with weight reduction.
2. **Salt (Sodium) Intake**: High salt intake (7–8 g/day) increases blood pressure. Primitive societies consuming <60 mmol/day of sodium have virtually no hypertension, while populations with high intakes demonstrate high prevalence. A genetic defect in renal sodium excretion may make salt processing difficult for hypertensives.
3. **Dietary Fats and Fibre**: 
   * *Saturated fat*: Raises both blood pressure and serum cholesterol. 
   * *Dietary fibre*: Has an inverse relationship with hypertension and coronary heart disease (CHD).
4. **Alcohol**: High alcohol intake (>75g/day or >3 units/day) significantly increases the risk. Alcohol elevates _systolic pressure_ more than diastolic pressure, though abstinence can return BP to normal.
5. **Physical Inactivity**: A sedentary lifestyle promotes obesity and indirectly raises blood pressure. Regular aerobic exercise (brisk walking) lowers BP.
6. **Heart Rate**: Untreated hypertensives invariably exhibit a higher heart rate than normotensives, reflecting an overactivity of the sympathetic nervous system.
7. **Environmental and Psychological Stress**: Mental conflicts, competition, job struggles, and tension trigger sympathetic over-activity and raise noradrenaline levels, leading to elevated BP.
8. **Socio-economic Status (SES)**: 
   * In *developed/post-transitional* nations: Higher BP is seen in lower SES groups.
   * In *developing/pre-transitional* nations: Higher BP is initially seen in upper SES groups.
9. **Other Factors**: Oral Contraceptives (due to the oestrogen component), soft water, excessive caffeine, tobacco, noise, and vibration also contribute to secondary or essential hypertension.

---

### **Summary Table: Risk Factors of Hypertension**

| **Category** | **Risk Factors** |
| :--- | :--- |
| **Non-Modifiable** | Age, Sex, Genetic factors (Heredity), Ethnicity |
| **Modifiable** | Obesity (Central), High Salt Intake, High Saturated Fat, Low Dietary Fibre, Alcohol abuse, Sedentary habits (Physical inactivity), Environmental/Psychological Stress, OCPs |

---

### 🧠 **Funny & Useful Mnemonic** 
To remember the modifiable risk factors for Hypertension, just think of the phrase: 
**"OH, PASS" the salt!** 

* **O** - **O**besity (Central)
* **H** - **H**eart rate (High) / **H**igh Alcohol
* **P** - **P**hysical inactivity / **P**ills (Oral Contraceptives)
* **A** - **A**nxiety (Stress/Psychosocial factors)
* **S** - **S**alt intake (High)
* **S** - **S**aturated fats (High)

---

### 🩺 **Clinical Relevance & Public Health Concepts**

* **Tracking of Blood Pressure**: If individuals are followed from childhood into adult life, their blood pressure remains in the same "track". Low BP tends to remain low, and high BP tends to become higher. This phenomenon is crucial for identifying at-risk children early.
* **Rule of Halves**: Hypertension is considered an _"Iceberg Disease"_. Out of the total hypertensive population, only **half** are diagnosed; of those diagnosed, only **half** are treated; and of those treated, only **half** are adequately controlled. 
* **White Coat Syndrome**: Occurs in 20-50% of newly diagnosed patients where BP spikes in the clinician's office due to fear/stress but remains normal during home/ambulatory monitoring.

> [!warning] Diagram Alert
> A concentric circle or Venn diagram illustrating the "Rule of Halves" in hypertension, showing the total population shrinking by half at each stage: Total Hypertensives -> Diagnosed -> Treated -> Adequately Controlled.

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
