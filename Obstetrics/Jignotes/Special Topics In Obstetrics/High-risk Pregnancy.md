---
status: pending
tags: []
subject: Obstetrics
topic: Special Topics In Obstetrics
up: 288
---

# High-risk Pregnancy

### Classification of High-Risk Pregnancy

A high-risk pregnancy is broadly identified when the presence of maternal, fetal, or placental factors adversely affects the maternal well-being and/or fetal well-being. The initial and ongoing evaluation of a woman’s risk status is a crucial aspect of [[antenatal care]]. Pregnancies can be categorized into four distinct risk groups:

*   **Low-risk mother with a low-risk fetus**: Represents a normal, uncomplicated pregnancy where both mother and baby are well.
*   **Low-risk mother with a high-risk fetus**: The mother is healthy, but the fetus is unexpectedly compromised (e.g., [[fetal growth restriction]], congenital malformations, or Rh-isoimmunization).
*   **High-risk mother with a low-risk fetus**: The mother has an underlying medical condition (e.g., maternal asthma, controlled [[diabetes mellitus]]), but the fetus is developing normally.
*   **High-risk mother with a high-risk infant**: Both mother and fetus face significant compromise (e.g., severe hypertension with fetal growth restriction).

### Screening and Risk Assessment

Identifying a high-risk pregnancy requires a systematic approach to screening, beginning at the first antenatal visit and continuing throughout gestation. 

*   **Risk Scoring Systems**: Some health systems use a specific numerical scoring system for high-risk screening, though attaching a specific score to every abnormality is not strictly essential. Local factors and the experience of previous management are heavily considered when assessing risk.
*   **Primary Screening**: Community health workers and midwives stationed at primary health centers utilize simple checklists to identify high-risk cases in rural and semi-urban areas early in pregnancy.

> [!warning] Diagram Alert
> Flowchart showing the primary screening of a pregnant patient using a checklist, leading to categorization of risk and the subsequent referral pathway to a specialized tertiary care center

### Clinical Examination Findings Indicating High Risk

During the antenatal evaluation, specific signs detected on physical and pelvic examination immediately flag a pregnancy as high risk.

#### General Physical Examination
*   **Maternal Height**: A short stature below 150 cm (and particularly below 145 cm) indicates a higher risk for [[cephalopelvic disproportion]].
*   **Maternal Weight**: Both underweight status and obesity (having a Body mass index significantly outside the normal 20–24 range) present increased risks.
*   **Vitals & Systemic Signs**: Presence of high blood pressure, pallor indicative of [[Definition and Classification of Anemia|anemia]], or clinical signs of cardiac disease or pulmonary disease.
*   **Orthopedic abnormalities**: Any skeletal or orthopedic problems that may distort the [[maternal pelvis]].

#### Pelvic Examination
*   **Uterine Discrepancy**: A uterine size that is disproportionately smaller or bigger than the calculated period of amenorrhea.
*   **Cervical Abnormalities**: Findings of cervical lacerations or premature dilatation of the cervix.
*   **Pelvic Organ Prolapse**: Presence of genital prolapse.
*   **Pelvic Masses**: Coexisting pelvic tumors such as ovarian cysts or uterine fibroids.

### Major Risk Factors in Obstetrics

A thorough history is vital to uncover underlying etiologies that complicate the pregnancy. 

| **Category** | **Specific High-Risk Factors** |
| :--- | :--- |
| **Demographic Factors** | Elderly primigravida (> 35 years), teenage pregnancies, and [[grand multipara]]. |
| **Past Obstetric History** | Bad obstetric history (BOH) comprising previous recurrent miscarriages, [[Still births and Neonatal deaths#Stillbirths\|stillbirths]], [[Still births and Neonatal deaths#Neonatal Deaths\|neonatal deaths]], or previous cesarean delivery. |
| **Current Pregnancy Complications** | Multifetal pregnancy (twins/triplets), hydramnios (polyhydramnios/oligohydramnios), [[antepartum hemorrhage]] ([[placenta previa]], [[abruptio placentae]]), [[pre-eclampsia]], and [[eclampsia]]. |
| **Fetal Complications** | Fetal compromise, intrauterine growth restriction (IUGR), malpresentations (e.g., [[breech presentation]]), and Rh-incompatibility. |
| **Medical Illnesses** | Diabetes mellitus, thyroid dysfunction, [[epilepsy]], [[bronchial asthma]], [[tuberculosis]], [[systemic lupus erythematosus]] (SLE), and inherited thrombophilias. |

> **Mnemonic for Medical Complications in High-Risk Pregnancies:** 
> Remember **BAD HEARTS**:
> **B** - Bad obstetric history
> **A** - Anemia / [[Asthma]]
> **D** - Diabetes mellitus
> **H** - Hypertensive disorders (e.g., [[preeclampsia]])
> **E** - Epilepsy / Endocrine disorders
> **A** - Autoimmune conditions (e.g., SLE, APLA)
> **R** - Rh-isoimmunization
> **T** - Tuberculosis / Thyroid dysfunction
> **S** - Systemic infections (e.g., HIV, Syphilis)

### Management and Organizational Approach

The overarching objective in managing a high-risk pregnancy is to provide optimal antenatal care, intranatal care, and neonatal care to minimize [[maternal morbidity]] and [[perinatal mortality]]. 

#### 1. Organizational Care Pathway
*   **Triage and Coverage**: All expectant mothers must be covered by a regional obstetric service. Uncomplicated cases can be safely managed by trained medical officers at primary health centers. 
*   **Referral to Specialized Centers**: Cases with a significantly higher risk profile must be promptly referred to a specialized referral center or a teaching hospital equipped with advanced diagnostic and therapeutic modalities.
*   **Maternity Waiting Homes**: For patients residing in remote or rural areas, accommodation in maternity waiting homes located close to the referral center is highly recommended to prevent delays during obstetrical emergencies.

#### 2. Advanced Fetal Surveillance
*   **Antenatal Monitoring**: Rigorous assessment of fetal well-being using [[ultrasonography]], umbilical artery Doppler velocimetry, and the Biophysical profile. 
*   **Intrapartum Monitoring**: High-risk labors demand careful surveillance, ideally utilizing continuous Electronic Fetal Monitoring (EFM) to detect early signs of fetal hypoxia or nonreassuring fetal status.

#### 3. Critical Care Integration
*   **Obstetric ICU Admission**: Critically ill mothers (e.g., those with massive obstetric hemorrhage, [[acute renal failure]], or severe eclampsia) require management in an Obstetric Intensive Care Unit (ICU).
*   **Multidisciplinary Team**: High-risk cases necessitate a collaborative approach involving obstetricians, intensivists, cardiologists, anesthetists, and neonatologists. 
*   **Neonatal Transfer**: Instead of a post-delivery neonatal transfer, an **antenatal transfer** of the mother with the fetus *in utero* to a center equipped with a Neonatal Intensive Care Unit (NICU) is always preferred for anticipated high-risk deliveries (like [[preterm labor]]).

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
