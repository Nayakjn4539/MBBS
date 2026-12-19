---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Care, Preconceptional Counseling And Care
up: 66
Date: 2026-10-28
Time: 13:50
video link:
---

# Aims and Objectives of Antenatal Care

**Definition**: Systematic supervision, including examination and advice, provided to a woman during pregnancy is called [[antenatal care]] (or prenatal care). 

The primary goal of antenatal care is to ensure a normal pregnancy that culminates in the delivery of a healthy infant from a healthy mother, utilizing minimal medical intervention while being prepared for potential complications.

#### 1. Assessment of Maternal Health
Continuous and periodic supervision aims to monitor, maintain, and optimize the physiological health of the mother. 
*   **Screening for Complications**: A major objective is the early detection and management of pregnancy-induced or preexisting conditions. This includes active screening for [[Definition and Classification of Anemia|anemia]], [[pre-eclampsia]], and hypertensive disorders.
*   **Baseline Health Status**: Establishing the mother's baseline health to rapidly identify any deviations from normal physiological adaptations of pregnancy.

#### 2. Fetal Surveillance and Growth Monitoring
*   **Evaluating Fetal Well-Being**: Regular assessments are conducted to ensure the fetus is thriving in the intrauterine environment.
*   **Monitoring Fetal Growth**: Tracking the progressive growth of the fetus and the amniotic fluid volume to rule out conditions like intrauterine growth restriction (IUGR), [[oligohydramnios]], or [[polyhydramnios]].

#### 3. Obstetric Evaluation
As the pregnancy progresses, antenatal care involves meticulous physical and abdominal examinations to determine key obstetric parameters before the onset of labor:
*   **Number of Fetuses**: Identifying multiple gestations early in pregnancy.
*   **Fetal Lie**: Determining the relationship between the long axis of the fetus and the mother.
*   **Fetal Presentation and Fetal Position**: Assessing which part of the fetus is occupying the lower uterine segment to plan for a safe vaginal delivery or anticipate the need for a [[cesarean section]].

#### 4. Risk Categorization and Specialist Care
*   **Triage and Categorization**: Classifying the pregnant woman into a low-risk or high-risk group based on her history, physical examination, and laboratory tests. 
*   **Specialist Referrals**: Organizing specialist antenatal clinics for patients identified with high-risk problems such as cardiac disease, [[diabetes mellitus]], or previous bad obstetric history.

#### 5. Diagnostic and Investigative Planning
*   **Scheduling Procedures**: Selecting the appropriate time for imaging and invasive diagnostic procedures when indicated.
*   **Targeted Testing**: Organizing specific tests such as [[ultrasonography]] (for anomaly screening or growth), amniocentesis, or chorionic villus biopsy (for genetic and chromosomal evaluation) based on the mother's risk profile.

#### 6. Patient Education and Communication
*   **Counseling**: Providing the mother with essential education regarding diet, nutrition, and the use of hematinics (such as iron supplements and [[Folic Acid|folic acid]]).
*   **Lifestyle Modifications**: Offering guidance on [[Glycogenesis|exercise]], travel, and sexual intercourse during pregnancy.
*   **Symptom Management**: Educating the patient on the management of common signs and symptoms of pregnancy, and warning signs that require immediate medical attention.

#### 7. Reduction of Morbidity and Mortality
*   **Preventive Intervention**: Timely recognition and appropriate intervention for complications to prevent or minimize [[maternal morbidity]] and perinatal morbidity.
*   **Addressing Global Factors**: Ensuring adequate antenatal care directly combats factors responsible for high [[maternal mortality]] and [[perinatal mortality]], effectively reducing the hazards of delivery.

> [!warning] Diagram Alert
> Flowchart illustrating the components of routine antenatal care, starting from initial risk categorization to targeted interventions and patient education

***

**Mnemonic for the Objectives of Antenatal Care: "S-C-R-E-E-N"**
*   **S**urveillance of fetal growth and fetal well-being.
*   **C**ategorize into high-risk or low-risk pregnancy.
*   **R**ecognize and manage complications (e.g., pre-eclampsia, anemia).
*   **E**ducate on nutrition, hematinics, and lifestyle.
*   **E**valuate obstetric parameters (fetal lie, fetal presentation, fetal position).
*   **N**avigate diagnostic tests (ultrasonography, amniocentesis).
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
