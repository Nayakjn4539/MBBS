---
status: pending
tags: []
subject: Obstetrics
topic: Diagnosis Of Pregnancy
up: 51
---

# Second Trimester-diagnosis of Pregnancy

### Diagnosis of Pregnancy in the Second Trimester (13–28 Weeks)

The second trimester is a crucial period where subjective symptoms of early pregnancy stabilize, and definitive clinical signs and investigations confirm the presence, growth, and viability of the fetus. 

#### 1. Symptoms
The subjective symptoms during this period are highly indicative of ongoing gestation:
*   **Subsidence of Nausea and Vomiting**: The morning sickness typically experienced in the first trimester resolves by the 12th to 14th week.
*   **Amenorrhea**: Absence of menstruation continues.
*   **Quickening**: The first perception of active fetal movements by the mother. This is a very reliable symptom of fetal life. It is usually perceived at 18–20 weeks in primigravidae and 16–18 weeks in multiparae.
*   **Progressive Abdominal Enlargement**: The mother notices a steady increase in the size of her lower abdomen.

#### 2. Clinical Signs

##### General Physical and Breast Examination
*   **Weight Gain**: There is steady maternal weight gain corresponding to fetal and placental growth.
*   **Breast Changes**: The breasts enlarge further. There is increased pigmentation of the primary areola, appearance of the secondary areola, and prominence of Montgomery's tubercles. [[Colostrum]] can usually be expressed by the 16th week.

##### Abdominal Examination: Inspection
Inspection of the maternal abdomen reveals characteristic physiological skin and anatomical changes:
*   **Linea nigra**: A brownish-black pigmented midline extending from the symphysis pubis to the umbilicus (and sometimes above) becomes highly visible.
*   **Striae gravidarum**: Pinkish or purplish stretch marks appear on the lower abdomen and flanks.
*   **Position of the Umbilicus**: The umbilicus slowly becomes flush with the skin and may eventually protrude in the later weeks.
*   **Flanks**: Usually appear empty or not full during the second trimester. 

##### Abdominal Examination: Palpation
Palpation provides direct evidence of the growing fetus:
*   **Fundal height**: The uterus becomes an abdominal organ. The height of the uterine fundus increases progressively and serves as a rough guide to gestational age.

| Gestational Age | Corresponding Anatomical Landmark for Fundal Height |
| :--- | :--- |
| 16 weeks | Midway between the symphysis pubis and the umbilicus |
| 20 weeks | Lower border of the umbilicus |
| 24 weeks | Upper border of the umbilicus |
| 28 weeks | Lower one-third of the distance between the umbilicus and the xiphisternum |

*   **Braxton-Hicks contractions**: These are irregular, painless, and sporadic uterine contractions that can be felt by the examiner's hand when placed over the uterus.
*   **Palpation of Fetal parts**: The fetal head, back, and limbs can be distinctly palpated through the abdominal wall by the 20th week. 
*   **External ballottement**: Elicited around the 20th week. A gentle, sharp push given to the fetus through the abdominal wall makes the fetus float away in the [[amniotic fluid]] and rebound back against the examining fingers.
*   **Fetal movements**: Active kicks or thrusts from the fetus can be clearly felt by the examiner's palpating hand.

##### Abdominal Examination: Auscultation
*   **Fetal heart sounds (FHS)**: Distinctly audible using a Pinard's stethoscope or conventional stethoscope between 18 and 20 weeks of gestation. Maximum intensity varies depending on fetal presentation and position. 
*   **Funic souffle**: A soft, blowing murmur synchronous with the fetal heart rate, caused by the rush of blood through the umbilical arteries.

#### 3. Pelvic Examination
Though vaginal examinations are less frequently performed in the second trimester unless indicated, specific signs can be noted:
*   **Jacquemier's sign / Chadwick's sign**: The dusky, bluish discoloration of the vestibule and anterior vaginal wall persists and deepens.
*   **Internal ballottement**: Elicited between 16 and 28 weeks. A sharp tap given by the vaginal fingers on the anterior fornix causes the fetus to bounce upwards in the amniotic fluid and fall back, producing a tapping sensation on the examining fingers.

#### 4. Diagnostic Investigations

##### Ultrasonography
A mid-pregnancy or second-trimester ultrasound examination (typically performed between 18 and 22 weeks) is the gold standard for evaluation:
*   **[[Ultrasonography#Fetal Biometry|Fetal biometry]]**: Accurate estimation of gestational age using parameters such as Biparietal diameter (BPD), Head circumference (HC), Abdominal circumference (AC), and Femur length (FL).
*   **Detailed Anatomical Survey**: A targeted scan to screen for congenital anomalies (e.g., [[neural tube defects]], cardiac anomalies).
*   **Placental localization**: To rule out [[placenta previa]].
*   **Assessment of Amniotic fluid volume**: Usually measured using the [[Biophysical Assessment of foetal Wellbeing|Amniotic fluid index]] (AFI) or single deepest pocket.

> [!warning] Diagram Alert
> visual flowchart demonstrating the proper hand placement for eliciting external and internal ballottement in a pregnant uterus

#### Mnemonic for Second Trimester Diagnosis

Remember the acronym **QUICK FAF** to recall the major clinical signs and symptoms of the second trimester:
*   **Q**uickening (mother feels movements)
*   **U**ltrasound confirmation (Anatomy scan, Biometry)
*   **I**nternal & External ballottement 
*   **C**ontractions (Braxton-Hicks)
*   **K**icks felt by the examiner
*   **F**undal height progressively increasing
*   **A**uscultation of Fetal Heart Sounds
*   **F**etal parts distinctly palpable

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
