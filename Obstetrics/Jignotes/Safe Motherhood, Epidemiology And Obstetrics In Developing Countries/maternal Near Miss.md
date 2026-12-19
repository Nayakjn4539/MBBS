---
status: pending
tags: []
subject: Obstetrics
topic: Safe Motherhood, Epidemiology And Obstetrics In Developing Countries
up: 282
---

# maternal Near Miss

### Maternal Near Miss and Severe Maternal Morbidity

#### Concept and Definitions
The concept of a maternal near miss (also referred to as close calls) has evolved as a crucial surrogate marker to audit and improve the quality of obstetrical care and perinatal care. Because actual maternal deaths are becoming less frequent in some regions, tracking near misses provides a larger dataset to evaluate system errors and substandard care. 

According to the Joint Commission and the Institution for Safe Medication and Practices, these are defined as unplanned events, often caused by error, that do not result in patient injury or death but have the severe potential to do so. In the broader context of obstetrics, a maternal near miss refers to a woman who survives a life-threatening complication during pregnancy, childbirth, or the puerperium. Analyzing these cases accurately reflects maternal death rates and helps formulate preventative strategies.

#### Epidemiology in Developing Countries
The sensitive index of the quality of a country's [[health care delivery system]] is reflected by its maternal mortality ratio and severe morbidity rates. 
*   **Global Burden**: Approximately 86% of all maternal deaths and severe morbidities occur in sub-Saharan Africa and South Asia.
*   **Preventability**: It is estimated that up to 80% of these severe adverse events and deaths are preventable through actions that are effective and affordable in developing country settings.
*   **Surveillance Systems**: To track these events, coding indicators and statistical data systems are utilized globally. Prominent examples include:
    *   The [[World Health Organization#World Health Organization|World Health Organization]] system (validated in Brazil).
    *   The UK Obstetric Surveillance System (UKOSS) in Britain.
    *   The Australasian Maternity Outcomes Surveillance System (AMOSS) in Australia and New Zealand.

#### Etiology of Maternal Near Miss
The causes of a maternal near miss mirror the causes of [[maternal mortality]], as a near miss is essentially a successfully resuscitated or surviving maternal death candidate. They are broadly classified into direct and indirect causes.

**1. Direct Obstetric Causes (75%)**
These result directly from complications of the pregnancy itself, delivery, or their management.
*   **Obstetric Hemorrhage**: The single most important cause of severe morbidity, accounting for 20-25% of cases (e.g., atonic postpartum hemorrhage, [[placenta previa]], [[abruptio placentae]]).
*   **Hypertensive Disorders**: Accounting for 20-25% of cases, including severe preeclampsia and [[eclampsia]] leading to [[cerebral edema]] or [[HELLP syndrome]].
*   **[[Puerperal Sepsis]]**: Accounts for 15-20% of severe complications.
*   **Unsafe Abortion**: Contributes to 10-13% of cases, often presenting as [[septic shock]] or hemorrhagic shock.
*   **[[Obstructed Labor]]**: Accounts for about 8% of cases, heavily associated with [[uterine rupture]] and [[cephalopelvic disproportion]].

*Mnemonic to remember the major Direct Causes of Maternal Near Misses:*
> **HOPES**
> **H** - Hemorrhage (Antepartum and Postpartum)
> **O** - Obstructed labor
> **P** - [[Preeclampsia]] and Eclampsia
> **E** - Ectopic gestation and Embolism
> **S** - [[Hospital Infection Control|Sepsis]] (Puerperal and Post-abortal)

**2. Indirect Obstetric Causes (25%)**
These result from pre-existing diseases or diseases that developed during pregnancy, aggravated by the physiological effects of gestation.
*   **[[Definition and Classification of Anemia|Anemia]]**: Accounts for 15-20% of cases, severely reducing the patient's tolerance to physiological blood loss.
*   **Viral Hepatitis**: Endemic in countries like India, often leading to hepatic coma and coagulation failure in the third trimester.
*   **Heart Disease**: Includes rheumatic valvular disease and cardiomyopathies exacerbated by the hemodynamic changes of pregnancy.
*   **[[Malaria]] and [[HIV  AIDS|HIV]]**: Significantly increase the risk of severe maternal and fetal morbidity.

> [!warning] Diagram Alert
> flowchart illustrating the progression from a normal pregnancy complication to a maternal near miss and the intervention of emergency obstetric care

#### Indicators of Severe Maternal Morbidity
When auditing hospital data for near misses, specific clinical interventions and severe organ dysfunctions are tracked as defining indicators.

| Organ System / Intervention | Monitored Clinical Indicator |
| :--- | :--- |
| **Cardiovascular** | [[Cardiac arrest]], [[Heart failure]], Hemorrhagic shock |
| **Respiratory** | [[Hemodynamic Pulmonary Edema\|Pulmonary edema]], [[Respiratory distress syndrome]], need for Mechanical ventilation |
| **Renal** | [[Acute renal failure]], requirement for dialysis |
| **Hematological** | [[Clotting Factors\|Coagulopathy]] (e.g., Disseminated intravascular coagulation), massive Blood transfusions |
| **Neurological** | Eclampsia, Cerebrovascular disorders |
| **Surgical / Operative** | Obstetric hysterectomy, Cardiac surgery, Anesthesia complications |
| **Infectious** | [[Sepsis\|Septicemia]], severe Puerperal infections |

#### Prevention and [[Safe Motherhood]]
Mitigating the rate of near misses and maternal deaths requires a multidisciplinary, locoregional approach focusing on the pillars of the Safe Motherhood Initiative. 

*   **Emergency Obstetric Care (EmOC)**: Facilities must be equipped with comprehensive EmOC at [[Levels of Health Care\|First Referral Units]] (FRUs). This includes 24-hour access to anesthetic service, blood transfusion facilities, cesarean delivery, vacuum delivery, and safe abortion services.
*   **[[Grand multipara#Antenatal Care|Antenatal Care]]**: Early identification of high-risk factors such as severe anemia (admit when Hb ≤ 7 g/dL) or [[chronic hypertension]].
*   **Skilled Birth Attendants**: Ensuring 100% of deliveries are conducted by trained personnel capable of active management of the third stage of labor and newborn resuscitation.
*   **Family Planning Services**: Providing access to contraception to prevent unwanted pregnancies and subsequent unsafe abortions.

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
