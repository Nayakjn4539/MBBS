---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 296
---

# What are the indicators of MCH care Discuss

### **Indicators of Maternal and Child Health (MCH) Care**

Maternal and child health status in a community is assessed through various mortality, morbidity, growth, and developmental indicators. The commonly used mortality indicators to assess MCH care include:

*   **Maternal Mortality Ratio (MMR):** Measures the risk of women dying from puerperal causes.
*   **Perinatal Mortality Rate (PMR):** Combines late fetal deaths (stillbirths) and early neonatal deaths.
*   **Neonatal Mortality Rate (NMR):** Deaths occurring within the first 28 days of life per 1,000 live births. 
*   **Post-neonatal Mortality Rate:** Deaths occurring between 28 days and 1 year of age.
*   **Infant Mortality Rate (IMR):** Deaths of children under 1 year of age per 1,000 live births.
*   **1-4 Year Mortality Rate (Child Death Rate):** Deaths in children aged 1-4 years, which reflects environmental health hazards and nutritional status.
*   **Under-5 Mortality Rate (Child Mortality Rate):** Probability of dying between birth and exactly 5 years of age.
*   **Child Survival Rate/Index:** Calculates the percentage of children who survive up to the age of 5 years.

---

### **Causes of Perinatal Mortality**

Perinatal mortality encompasses late fetal deaths (28 weeks of gestation and more) and early neonatal deaths (first week of life). The causes involve complications in the mother, placenta, fetus, or neonate and are categorized based on the phase of occurrence.

| **Phase** | **Specific Causes** |
| :--- | :--- |
| <u>**Antenatal Causes**</u> | **Maternal Diseases:** Hypertension, cardiovascular diseases, diabetes, tuberculosis, anemia. <br> **Pelvic Diseases:** Uterine myomas, endometriosis, ovarian tumors. <br> **Anatomical Defects:** Uterine anomalies, incompetent cervix. <br> **Other Factors:** Endocrine imbalance, blood incompatibilities, malnutrition, toxemias of pregnancy, antepartum hemorrhages, congenital defects, and advanced maternal age. |
| <u>**Intranatal Causes**</u> | Birth injuries, asphyxia, prolonged effort time, and obstetric complications. |
| <u>**Postnatal Causes**</u> | Prematurity, respiratory distress syndrome, respiratory and alimentary infections, and congenital anomalies. |
| <u>**Unknown Causes**</u> | In some cases, the exact clinical cause remains unascertainable. |

> **Mnemonic to remember Intranatal Causes:** 
> 💡 ***<u>BAPO</u>*** (Funny hook: ***B**abies **A**re **P**opping **O**ut*)
> *   **B** - **B**irth injuries
> *   **A** - **A**sphyxia
> *   **P** - **P**rolonged effort time
> *   **O** - **O**bstetric complications

> [!warning] Diagram Alert
> A flowchart dividing Perinatal Mortality Causes into four distinct branches: Antenatal, Intranatal, Postnatal, and Unknown, with specific disease examples listed under each branch.

---

### **Interventions to Reduce Perinatal Mortality**

To significantly accelerate the decline in neonatal and infant mortality, high-priority interventions must be implemented. The key interventions to reduce perinatal mortality are:

1.  **Pre-pregnancy Medical Counseling:** Advice to women with pre-existing medical problems to avoid pregnancy until their health improves.
2.  **Birth Spacing:** Encouraging adequate intervals between successive pregnancies.
3.  **Routine Antenatal Prophylaxis:** Ensuring Tetanus Toxoid (TT) immunization and Iron-Folic Acid (IFA) tablet distribution for anemia control.
4.  **Prompt Antenatal Management:** Early identification and treatment of maternal complications during pregnancy.
5.  **Targeted Institutional Delivery:** Ensuring hospital admissions and institutional deliveries for women categorized as high-risk.
6.  **Emergency Obstetric Care:** Immediate referral and appropriate, rapid management of emergency obstetric complications.
7.  **Hygienic Intranatal Practices:** Promoting safe and clean delivery practices (the "Cleans") for all births.
8.  **Newborn Care:** Providing essential newborn care immediately following birth.
9.  **Neonatal Resuscitation:** Immediate and expert resuscitation of any newborn that fails to exhibit a spontaneous cry at birth.

> **Mnemonic to remember Interventions:** 
> 💡 ***<u>BE CAREFUL</u>***
> *   **B**irth spacing
> *   **E**arly treatment of maternal complications
> *   **C**lean and safe delivery practices
> *   **A**dvice to avoid pregnancy till medical conditions improve
> *   **R**esuscitation of newborns (no spontaneous cry)
> *   **E**mergency obstetric care and immediate referral
> *   **F**acility (Institutional) delivery for high-risk women
> *   **U**se of Essential newborn care
> *   **L**oad up on IFA & TT (Anemia control & Immunization)

---

### **Clinical Relevance**

_Monitoring the Perinatal Mortality Rate (PMR) is of immense clinical and public health significance._ Because it combines both stillbirths and early neonatal deaths, it acts as an excellent yardstick to evaluate the quality and quantity of obstetric and pediatric care provided before and around the time of birth. PMR effectively reflects the total extent of pregnancy wastage and provides a clearer picture of maternity care outcomes than utilizing the neonatal death rate alone.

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
