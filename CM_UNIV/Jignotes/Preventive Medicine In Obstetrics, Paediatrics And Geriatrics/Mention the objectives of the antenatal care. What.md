---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 299
---

# Mention the objectives of the antenatal care. What

### **Objectives of Antenatal Care**

The primary aim of antenatal care (ANC) is to ensure that a normal pregnancy culminates in the delivery of a healthy baby from a healthy mother. The core objectives include:

1. **To promote, protect, and maintain** the health of the mother during pregnancy.
2. **To detect "high-risk" cases** early and give them special attention.
3. **To foresee complications** and prevent them.
4. **To remove anxiety** and dread associated with delivery.
5. **To reduce maternal and infant mortality** and morbidity.
6. **To teach the mother** elements of child care, nutrition, personal hygiene, and environmental sanitation.
7. **To sensitize the mother** to the need for family planning, including advice to cases seeking medical termination of pregnancy (MTP).
8. **To attend to the under-fives** accompanying the mother to the clinic.

> **💡 Mnemonic to remember ANC Objectives: "MOMS PREP"**
> * **M** - Mortality reduction (maternal & infant)
> * **O** - Observe and attend under-fives 
> * **M** - Mothercraft and hygiene teaching
> * **S** - Sensitize for family planning
> * **P** - Promote and protect health
> * **R** - Remove anxiety
> * **E** - Early detection of high-risk cases
> * **P** - Prevent complications

---

### **Clinical Services**

A comprehensive clinical assessment must be provided during every antenatal visit to monitor the progress of pregnancy and rule out anomalies.

**1. History Taking**
* Confirm the pregnancy and record the date of the **Last Menstrual Period (LMP)** to calculate the **Expected Date of Delivery (EDD)**.
* Identify any past obstetric complications (e.g., previous stillbirths, abortions, or instrumental delivery).
* Elicit history of current systemic illnesses (e.g., hypertension, diabetes, tuberculosis) or drug allergies.

**2. Physical Examination**
* **Pallor:** Check the conjunctiva, nails, tongue, oral mucosa, and palms to rule out anemia.
* **Vital Signs:** Normal pulse rate is 60 to 90 beats/min, and the respiratory rate is 18-20 breaths/min.
* **Blood Pressure:** Must be measured at every visit to rule out hypertensive disorders of pregnancy. *Clinical Relevance: A BP reading of $\ge$ 140/90 mmHg accompanied by albuminuria indicates pre-eclampsia, which requires immediate referral*.
* **Weight:** A normal healthy woman should gain 9-11 kg during her pregnancy. Weight gain of less than 2 kg per month may indicate inadequate nutrition and risk of intrauterine growth retardation (IUGR).
* **Edema:** Check for abnormal swelling of the face, hands, or vulva.

**3. Abdominal Examination**
* **Measurement of Fundal Height:** Assesses fetal growth. 
  * 12 weeks: Just palpable above the pubic symphysis.
  * 20 weeks: Lower border of the umbilicus.
  * 36 weeks: Level of the xiphisternum.
* **Fetal Heart Sounds:** Usually heard after the 6th month, at a rate of 120-140 beats per minute.
* **Fetal Movements (Quickening):** Felt by the mother between 18 to 22 weeks.
* **Fetal Parts and Lie:** Distinguish the head, back, and limbs (after 28 weeks), and determine fetal lie and presentation (after 32 weeks).

> [!warning] Diagram Alert
> Illustration of a pregnant woman's abdomen depicting the anatomical landmarks for fundal height measurement at various gestational weeks (12, 16, 20, 24, 28, 32, 36, and 40 weeks).

---

### **Laboratory Services**

Routine and specific laboratory investigations should be conducted at various tiers of the health facility to screen for concurrent diseases.

| **Facility Level** | **Investigations Provided** |
| :--- | :--- |
| **Sub-Centre** | $\bullet$ Urine pregnancy detection test <br> $\bullet$ Hemoglobin estimation <br> $\bullet$ Urine test for albumin and sugar <br> $\bullet$ Rapid malaria test |
| **PHC / CHC / FRU** | $\bullet$ Blood grouping including Rh typing <br> $\bullet$ VDRL / RPR for Syphilis screening <br> $\bullet$ HIV testing <br> $\bullet$ Blood sugar testing (OGTT) <br> $\bullet$ HBsAg for Hepatitis B |

---

### **Counseling Services (Prenatal Advice)**

Prenatal counseling is critical because the mother is highly receptive to advice concerning herself and her baby during this period. 

**1. Diet & Nutrition**
* Advise an additional intake of **350 kcal/day** during pregnancy.
* **Iron and Folic Acid (IFA) Supplementation:** One tablet containing 100 mg elemental iron and 500 mcg folic acid daily, for at least 180 days, to prevent nutritional anemia. 
* Encourage consumption of green leafy vegetables, fruits, and milk.

**2. Personal Hygiene and Lifestyle**
* **Rest and Sleep:** Advise 8 hours of sleep at night and at least 2 hours of rest after mid-day meals.
* **Bowel Habits:** Increase fluid and fiber intake to avoid constipation; avoid drastic purgatives like castor oil.
* **Exercise:** Light household work is encouraged, but heavy manual labor must be avoided in late pregnancy.
* **Sexual Intercourse:** Best avoided during the first trimester (if there is a history of abortion) and in the last 6 weeks of pregnancy.

**3. Avoidance of Harmful Exposures**
* **Smoking & Alcohol:** Advise strict cessation. Smoking reduces birth weight (by an average of 170g) and increases perinatal mortality. Alcohol intake is associated with Fetal Alcohol Syndrome (FAS) and spontaneous abortions.
* **Drugs:** Avoid unnecessary drugs, especially in the first trimester (e.g., thalidomide, streptomycin, tetracyclines) due to teratogenic effects.
* **Radiation:** Avoid elective abdominal X-rays during pregnancy to prevent chromosomal damage or microcephaly.

**4. Warning Signs (Danger Signals)**
The mother should be thoroughly educated to seek immediate medical attention if any warning signs appear. 

> **💡 Mnemonic for Warning Signs: "B-FAST"** (Be FAST to report to the hospital!)
> * **B** - Bleeding or discharge per vagina
> * **F** - Fits (Convulsions)
> * **A** - Abdominal or pelvic pain
> * **S** - Swelling (Severe edema of the face/limbs)
> * **T** - Terrible headache or blurring of vision

**5. Family Planning & Institutional Delivery**
* Motivate the mother for postpartum family planning (spacing methods or puerperal sterilization if family size is complete).
* Educate the mother about birth preparedness, the importance of institutional delivery, and government incentive schemes like the *Janani Suraksha Yojana (JSY)* and *Janani Shishu Suraksha Karyakram (JSSK)*.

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
