---
status: pending
tags: []
subject: Obstetrics
topic: Normal Puerperium
up: 95
---

# Postnatal Care

### Objectives of Postnatal Care
Postnatal care involves the systematic examination of the mother and the newborn baby, along with the provision of appropriate health advice during the puerperium. The core principles and objectives of managing a normal puerperium include:
1. **Restoring Health:** Facilitating the physical and emotional recovery of the mother.
2. **Infection Prevention:** Taking adequate measures to prevent [[puerperal sepsis]].
3. **Breast Care:** Managing the breasts appropriately and actively promoting breastfeeding.
4. **Family Planning:** Motivating and counseling the mother for [[Human Immunodeficiency Virus#Contraception|contraception]].

### Timing of Postnatal Visits
To ensure optimal maternal and neonatal outcomes, postnatal check-ups are strategically scheduled:
*   **First Postnatal Examination:** Conducted at the time of hospital discharge (usually after 48 hours for a normal vaginal delivery).
*   **Second Routine Postnatal Care:** Conducted at the end of the 6th week postpartum.

> [!warning] Diagram Alert
> flowchart illustrating the timeline of postnatal visits from immediate postpartum care to the 6-week routine checkup

### Components of the 6-Week Postnatal Check-up
During the 6-week visit, a comprehensive clinical evaluation is performed to monitor the physiological reversal of pregnancy changes and detect any abnormalities.

#### 1. History Taking
*   Inquire about any abnormal vaginal bleeding or prolonged [[lochia]].
*   Assess the status of breastfeeding and check for any nursing difficulties.
*   Provide emotional support, assessing for signs of postpartum blues, maternal stress, or difficulty coping with the newborn's needs. 

#### 2. Clinical Examinations
Routine physical examination is critical, while pelvic examinations are reserved for specific indications.

| Examination Type | Clinical Parameters Assessed |
| :--- | :--- |
| **General Examination** | Record weight, assess for pallor (anemia), and measure [[blood pressure]]. |
| **Breast Examination** | Inspect for [[Breast feeding problems#Breast Engorgement\|breast engorgement]], cracked nipples, or signs of mastitis. |
| **Abdominal Examination** | Evaluate the involution of uterus and assess the tone of the abdominal muscles. |
| **Pelvic Examination** | *Done only when indicated.* Assess healing of [[episiotomy]] or lacerations, character of lochia, and uterine size. |

#### 3. Laboratory Investigations and Interventions
*   **Hematology:** Hemoglobin estimation is advised depending on clinical needs to rule out postpartum anemia.
*   **Endocrine:** An oral glucose tolerance test (OGTT) should be performed if the mother had gestational diabetes mellitus during pregnancy.
*   **Screening:** A cervical smear (Pap smear) may be collected for exfoliative cytological examination if it has not been done previously.
*   **Procedures:** Insertion of an intrauterine contraceptive device (IUCD) can be performed during this pelvic exam if the patient desires.
*   **Neonatal Evaluation:** A thorough examination of the baby should be conducted by a pediatrician at a well-baby clinic.

### Postnatal Advice and Counseling
Proper education before discharge and at the postnatal clinic is paramount for maternal recovery and neonatal health.

**Mnemonic to remember Postnatal Advice: "ABCDE"**
*   **A** - Activity & Exercises
*   **B** - Breastfeeding & Baby Care
*   **C** - Contraception
*   **D** - Diet
*   **E** - Emotional Support

#### Activity and Postpartum Exercises
*   **Objectives:** Improve the tone of abdominal muscles and perineal muscles that were stretched during pregnancy and labor.
*   **Timing:** Can be initiated after a week in cases of normal vaginal delivery.
*   **Education:** Teach the mother the correct posture for getting out of bed, as well as proper lifting and working positions for day-to-day activities to prevent backache and injuries.

#### Diet and Nutrition
*   Advise the mother to consume a normal, well-balanced diet.
*   An additional 500 kcal per day is recommended specifically to support the metabolic demands of [[Physiology of Lactation|lactation]].
*   Encourage adequate fluid intake to promote optimal milk production.

#### Breastfeeding and Baby Care
*   Promote early and exclusive breastfeeding as part of the Baby Friendly Hospital Initiative. 
*   Educate the mother on proper hygiene and newborn care, including umbilical cord care and prevention of [[hypothermia]].
*   Ensure the newborn receives necessary immunizations, such as the [[BCG vaccine]], before hospital discharge.

#### Contraception and Sexual Activity
*   Counsel the mother on family planning services to prevent unplanned pregnancies and ensure adequate birth spacing.
*   Discuss the safe resumption of sexual activity and provide appropriate contraceptive prescriptions based on maternal choice and lactation status.

#### Emotional and Psychological Support
*   Immediately following delivery, emotional support is crucial as mothers experience a mix of happiness and relief, but are also vulnerable to stress.
*   Provide counseling and reassurance if the mother suffers from postpartum blues, or if the newborn is facing issues like prematurity, illness, or congenital malformations.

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
