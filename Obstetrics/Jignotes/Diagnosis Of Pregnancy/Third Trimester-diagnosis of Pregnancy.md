---
status: pending
tags: []
subject: Obstetrics
topic: Diagnosis Of Pregnancy
up: 52
---

# Third Trimester-diagnosis of Pregnancy

### Diagnosis of Pregnancy in the Third Trimester

The diagnosis of pregnancy in the third trimester (from 29 weeks to 42 weeks) relies heavily on observing the progressive anatomical and physiological changes in the mother, palpating the growing fetus, and utilizing advanced imaging modalities to assess fetal well-being, presentation, and maturity. 

#### Symptoms in the Third Trimester
During the third trimester, the minor ailments of pregnancy often become exaggerated due to the undue enlargement of the gravid uterus and its pressure on surrounding maternal organs. 
*   **[[Amenorrhea]]**: Continues throughout the duration of the pregnancy.
*   **Progressive Abdominal Enlargement**: The mother observes a rapid and continuous increase in the size of her abdomen.
*   **Fetal Movements**: The mother distinctly feels strong fetal kicks and movements. Monitoring the daily fetal movement count becomes an important parameter for assessing fetal well-being.
*   **Respiratory Discomfort (Breathlessness)**: As the gravid uterus increases in height, it pushes the diaphragm upwards, reducing the maternal inspiratory capacity and causing physiological shortness of breath.
*   **Palpitations**: Often experienced due to the normal physiological increase in [[cardiac output]] and displacement of the heart.
*   **[[Minor Ailments During Pregnancy#Pedal Edema|Pedal Edema]]**: Dependent swelling of the legs is extremely common due to the pressure of the enlarged uterus on the inferior vena cava, impeding venous return. 
*   **Frequency of Micturition**: Reappears in the later weeks of the third trimester. As the fetal head descends and engages into the maternal pelvis, it directly irritates and compresses the [[urinary bladder]].
*   **Backache**: The altered center of gravity and the weight of the uterus lead to increased lumbar lordosis, manifesting as lower back pain.
*   **Lightening**: Around 38 weeks in primigravidae, the presenting part descends into the true pelvis. The mother experiences a subjective feeling of relief from upper abdominal pressure and respiratory discomfort, often described as a "falling" or "dropping" of the baby.

#### Clinical Signs
The clinical signs in the third trimester are unmistakable and primarily localized to the abdomen.

*   **Cutaneous Changes**: Striae gravidarum (stretch marks) and the linea nigra (midline abdominal pigmentation) become markedly prominent.
*   **Uterine Shape**: The shape of the [[uterus]] changes from a globular shape to a more cylindrical or longitudinal ovoid shape. 

#### Abdominal Examination
An exhaustive [[Clinical Assessment of foetal Wellbeing#Abdominal Examination|abdominal examination]] is mandatory during the third trimester to gather vital information about fetal growth and lie.

**1. Inspection**
*   The abdomen is markedly distended.
*   The contour of the uterus is typically longitudinal. A transverse contour might suggest a transverse lie or [[polyhydramnios]].
*   The umbilicus becomes flat or everted.

**2. Palpation**
*   **Symphysis-Fundal Height**: Measured in centimeters from the upper border of the symphysis pubis to the highest point of the uterine fundus.
*   **Abdominal Girth**: Measured at the level of the umbilicus. The girth increases by approximately 2.5 cm per week beyond 30 weeks of gestation. At term, the abdominal girth measures about 95–100 cm. 

| Gestational Age | Location of the Uterine Fundus |
| :--- | :--- |
| **28 weeks** | Junction of the lower 1/3rd and upper 2/3rd of the distance between the umbilicus and the xiphisternum. |
| **32 weeks** | Junction of the upper 1/3rd and lower 2/3rd of the distance between the umbilicus and the xiphisternum. |
| **36 weeks** | Reaches the level of the xiphisternum (highest point). |
| **40 weeks** | Descends back to the 32-week level due to engagement of the presenting part (Lightening), but the abdomen appears much broader. |

*   **Obstetric Grips (Leopold Maneuvers)**: Used systematically to identify fetal lie, presentation, position, and engagement.
    *   **Fundal Grip**: Palpating the upper pole of the uterus to determine which fetal pole (head or breech) occupies the fundus. 
    *   **Lateral Grip**: Palpating the sides of the uterus to locate the firm, broad, continuous fetal back on one side and the small, irregular nodular fetal limbs on the other.
    *   **Pawlik's Grip (First Pelvic Grip)**: Grasping the lower uterine pole just above the symphysis pubis with the thumb and fingers of one hand to assess the presenting part and its mobility (ballottement).
    *   **Deep Pelvic Grip (Second Pelvic Grip)**: Facing the patient's feet, the examiner uses both hands to press deeply into the pelvis to confirm the presenting part and determine its degree of engagement.

> [!warning] Diagram Alert
> Systematic flowchart depicting the four Leopold Maneuvers (Fundal, Lateral, Pawlik's, and Deep Pelvic grips) demonstrating hand placement and fetal position inside the gravid uterus

**3. Auscultation**
*   **Fetal Heart Sounds (FHS)**: Auscultated distinctively using a Pinard's stethoscope or a Doppler ultrasound device. The maximum intensity of the FHS is usually located over the fetal back (e.g., the left scapular region in a vertex presentation).

#### Imaging and Investigations in the Third Trimester

**[[Ultrasonography]]**
Ultrasound in the third trimester is primarily targeted toward evaluating fetal well-being, growth, and the intra-amniotic environment.
*   **[[Ultrasonography#Fetal Biometry|Fetal Biometry]]**: Fetal weight and gestational age are estimated by measuring parameters such as the biparietal diameter (BPD), head circumference (HC), abdominal circumference (AC), and femur length (FL).
*   **Amniotic Fluid Volume**: Measured using the [[Biophysical Assessment of foetal Wellbeing|amniotic fluid index]] (AFI) or the single deepest pocket (SDP) to rule out [[oligohydramnios]] or polyhydramnios.
*   **Placental Localization**: Confirms the location and assesses the placental grading (maturation). It is critical to rule out [[placenta previa]].
*   **Fetal Well-being**: Assessed using a Biophysical Profile (BPP), which includes evaluation of fetal breathing, gross body movements, fetal tone, amniotic fluid volume, and a nonstress test (NST). Doppler velocimetry of the umbilical artery and middle cerebral artery may be utilized in compromised pregnancies (e.g., intrauterine growth restriction).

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
