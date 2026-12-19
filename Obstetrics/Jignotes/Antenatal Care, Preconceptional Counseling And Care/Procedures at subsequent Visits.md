---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Care, Preconceptional Counseling And Care
up: 65
---

# Procedures at subsequent Visits

### Objectives of Subsequent Antenatal Visits
The primary goals of follow-up visits during the course of pregnancy are to ensure optimal maternal and fetal health. The key objectives include:
*   Assessing fetal well being, fetal lie, fetal presentation, position, and the number of fetuses.
*   Monitoring maternal health by screening for [[Definition and Classification of Anemia|anemia]] and [[pre-eclampsia]].
*   Evaluating amniotic fluid volume and fetal growth.
*   Organizing specialist antenatal clinics for mothers with high-risk conditions such as cardiac disease or [[diabetes mellitus]].
*   Selecting the appropriate timing for targeted investigations like [[ultrasonography]], amniocentesis, or chorionic villus biopsy when clinically indicated.

> [!warning] Diagram Alert
> Flowchart illustrating the schedule of subsequent antenatal visits and corresponding trimester-specific investigations

### Schedule of Antenatal Visits
The frequency of visits depends on the national guidelines and the specific risk profile of the pregnancy. 

| Schedule Type | Frequency of Visits |
| :--- | :--- |
| **Ideal Schedule** | Up to 28 weeks: 1 visit every 4 weeks <br> 28–36 weeks: 1 visit every 2 weeks <br> >36 weeks: 1 visit per week |
| **World Health Organization (WHO)** | Minimum of 8 visits |
| **Government of India (GOI)** | Minimum of 4 visits |

### Clinical Evaluation at Subsequent Visits

#### 1. History Taking
At each return visit, a targeted history should be obtained to detect any emerging complications. 
*   Inquire about the appearance of new symptoms, particularly headache or dysuria.
*   Note the date of quickening (the mother's first perception of fetal movements).

#### 2. General Physical Examination
Mnemonic to remember the core parameters checked at every visit: **W**omen **P**refer **E**xcellent **B**abies
*   **W** - Weight
*   **P** - Pallor
*   **E** - [[Edema]] of the legs
*   **B** - [[Blood pressure]]

#### 3. Abdominal Examination
The abdominal examination is progressively modified across different trimesters to track fetal development.
*   **Inspection:** Look for abdominal enlargement, pregnancy marks such as linea nigra and striae gravidarum, and any previous surgical scars (midline or suprapubic).
*   **Palpation:**
    *   Measure the fundal height above the symphysis pubis.
    *   Measure the abdominal girth at the level of the umbilicus. Beyond 30 weeks, the girth increases by about 2.5 cm per week, reaching approximately 95–100 cm at term.
    *   *Second Trimester:* Identify the fetus via external ballottement, note fetal movements, palpate fetal parts, and auscultate fetal heart sounds.
    *   *Third Trimester:* Determine the fetal lie, fetal presentation, position, and assess the pattern of fetal growth and the volume of liquor. Palpation is critical here to check if the presenting part is engaged.
    *   Check for any uterine masses (such as a uterine fibroid) or abdominal tenderness.
*   **Auscultation:** Check and record fetal heart sounds.
*   **Fetal Activity:** Keep a strict record of fetal movements.

### Routine Investigations and Screening
Follow-up visits are utilized to perform specific laboratory tests and imaging based on the gestational age.

| Investigation / Screening | Timing & Purpose |
| :--- | :--- |
| **Ultrasonography** | A level II scan should be performed at 18–20 weeks for the detection of structural anomalies. If [[placenta previa]] (placenta crossing the internal cervical os) is suspected, a repeat scan in the third trimester is mandatory. |
| **[[Dengue Syndrome\|Hematocrit]] / [[Hemoglobin]]** | Monitored to screen for anemia. |
| **[[Glucose Tolerance Tests\|Glucose tolerance test]]** | Administered to screen for gestational diabetes. |
| **Antibody screening** | Conducted in Rh-negative women. If the woman is unsensitized, prophylactic Anti-D immunoglobulin must be offered around 28 weeks of gestation. |
| **Urine Assessment** | Regular urine analysis for [[proteinuria]] and urine culture to rule out asymptomatic bacteriuria. |

### Medical Interventions and Patient Education
*   **Supplementation:** Continue providing [[Folic Acid|folic acid]] and iron supplementation (e.g., IFA pill) to prevent [[megaloblastic anemia]] and [[iron deficiency anemia]].
*   **Deworming:** A single dose is administered during the second trimester.
*   **Patient Education:** Mothers must be thoroughly educated about the warning signs of [[preterm labor]] and normal labor.
*   **Symptom Management:** If the patient complains of vaginal discharge, reassure her and advise on local cleanliness. If signs of specific infections (e.g., Trichomonas, [[Candida Albicans|Candida]], or [[bacterial vaginosis]]) are present, specific pharmacological therapies should be applied.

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
