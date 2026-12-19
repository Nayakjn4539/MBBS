---
status: pending
tags: []
subject: Obstetrics
topic: Prolonged Labor, Obstructed Labor, Dystocia Caused By Fetal Anomalies
up: 190
---

# Prolonged Labor

**Definition**
Prolonged labor is a clinical manifestation of an underlying abnormality where the progression of labor is slower than normal. A normal labor (eutocia) should progress steadily without undue prolongation. 

**Etiology and Risk Factors**
The successful progression of labor depends on the complex interaction of three major variables, often remembered as the **"Three Ps"**: Power (uterine contractions), Passenger (the fetus), and Passage (the maternal pelvis). 

* **Fault in the Power (Abnormal Uterine Action):**
  - **Inadequate uterine contractions** (Hypotonic uterine dysfunction): This is the most common cause of primary dysfunctional labor in a primigravida.
  - **[[Incoordinate uterine action]]**: Includes spastic lower segment and generalized tonic contractions.
  - **Associated Clinical Conditions:** First birth (especially in elderly women), prolonged pregnancy, overdistension of the uterus (due to twins, polyhydramnios, or fibroids), emotional factors (anxiety, stress), constitutional factors (obesity), contracted pelvis, malpresentation, injudicious administration of [[sedatives]], [[Teratology and prescribing in pregnancy#Analgesics|analgesics]], or [[oxytocics]], and premature attempts at instrumental vaginal delivery under light anesthesia.

* **Fault in the Passenger (Fetal Factors):**
  - **Malposition:** Such as occipitoposterior position.
  - **Malpresentation:** Such as breech, brow, or face presentation. Poor adaptation of the presenting part to the cervix causes poor progress of labor.
  - **Fetal macrosomia** (Big baby).
  - **Congenital malformation of the baby:** Examples include [[hydrocephalus]], [[neural tube defects]], or massive enlargement of fetal abdomen.

* **Fault in the Passage (Maternal Pelvis):**
  - **[[Cephalopelvic disproportion]] (CPD):** This is the most common cause of prolonged labor in a multigravida.
  - **[[Contracted pelvis]]:** Contraction of the pelvic inlet, midpelvic plane, or outlet.
  - Pelvic tumors obstructing the birth canal.

**Classification of Abnormal Labor Patterns**
Abnormal labor patterns generally fall into two main categories: protraction disorders (progressing slowly) and arrest disorders (progress stops).

| Pattern Type | Definition | Clinical Features and Notes |
| :--- | :--- | :--- |
| **Primary dysfunctional labor** (Protraction disorder) | Cervix dilates at a rate of `< 1 cm/hour` following a normal latent phase of labor. | The most common abnormality. It is generally caused by malposition (e.g., occipitoposterior position) or inadequate uterine contractions. |
| **Secondary arrest** (Arrest disorder) | Cervical dilatation completely stops or slows down significantly after the active phase of labor has started normally. | Often indicates cephalopelvic disproportion or mechanical obstruction. |

**Diagnosis and Assessment**
Prolonged labor is a manifestation of an abnormality, not a final diagnosis. The exact cause must be evaluated through comprehensive examination.

* **Clinical Examination:** 
  - A thorough [[Clinical Assessment of foetal Wellbeing#Abdominal Examination|abdominal examination]] and [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]] are required. 
  - During vaginal examination, if a finger can be accommodated between the cervix and the fetal head during a uterine contraction, pelvic adequacy can be reasonably established.
* **[[Partograph]] Monitoring:**
  - Essential for the early detection of prolonged labor in both the first and second stages.
  - In the active phase of labor, the cervix should dilate at a minimum rate of 1 cm per hour.
  - Labor is considered abnormal when the cervicograph crosses the alert line and falls into zone 2.
  - Active obstetric intervention is strictly required when the cervicograph crosses the action line and falls into zone 3.
* **Intranatal Imaging:** 
  - Modalities like radiography, CT, or MRI can help determine the fetal station, fetal position, and assess pelvic shape and capacity.
* **Assessment of Uterine Activity:**
  - Assessed by noting the basal tone, active peak pressure, and contraction frequency. 
  - Methods include clinical palpation, tocodynamometer with an external transducer, or the highly accurate intrauterine pressure catheter. Normal baseline tonus is between 5 and 20 mm Hg, and peak pressure is around 60 mm Hg.

**Dangers and Complications**
Prolonged labor poses severe risks to both the mother and the fetus.

* **Maternal Complications:**
  - Maternal exhaustion.
  - Severe dehydration and [[Metabolic Acidosis|ketoacidosis]].
  - Increased risk of [[maternal morbidity]] and [[puerperal sepsis]].
  - Higher rates of operative interference, including instrumental vaginal deliveries and emergency [[cesarean section]].
  - Risk of [[uterine rupture]], especially in multigravidae with obstructed labor.

* **Fetal Complications:**
  - Fetal hypoxia and fetal acidosis due to prolonged uterine contractions and placental insufficiency.
  - Fetal anoxia leading to early intrapartum fetal death.
  - Increased risk of birth trauma.
  - Stress-induced [[meconium aspiration syndrome]].

**Management Principles**
The primary aim of management is the **prevention, early detection, and appropriate intervention**.

* **General and Supportive Care:**
  - Avoid the maternal supine position to prevent aortocaval compression.
  - Prevent and correct dehydration with adequate intravenous fluids.
  - Provide adequate pain relief, such as epidural analgesia, to ensure maternal comfort and reduce anxiety.
* **Active Intervention:**
  - Map the progress of labor using a partograph to detect abnormalities early.
  - **Correction of Power:** Primary dysfunctional labor is mostly corrected by performing an amniotomy (artificial rupture of membranes) and/or initiating oxytocin augmentation to stimulate adequate uterine contractions.
  - **Delivery Decision:** Arrest of labor ([[obstructed labor]]) despite good uterine contractions indicates a mechanical obstruction. In such cases, or if severe fetal distress appears, prompt delivery via cesarean section or appropriate instrumental delivery is mandatory.

> [!warning] Diagram Alert
> Flowchart depicting the management algorithm for prolonged labor based on partograph findings (Alert line vs. Action line) and subsequent decision-making between oxytocin augmentation and cesarean section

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
