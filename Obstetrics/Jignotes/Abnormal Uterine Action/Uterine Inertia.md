---
status: pending
tags: []
subject: Obstetrics
topic: Abnormal Uterine Action
up: 172
---

# Uterine Inertia

### Definition
Uterine inertia (also known as hypotonic uterine dysfunction) is a type of abnormal uterine action characterized by uterine contractions that are infrequent, weak, and of short duration, leading to a delay in the normal progress of labor. In this condition, the basal uterine tonus remains normal or low, but the active contractions lack the necessary force to cause progressive cervical dilatation and descent of the presenting part.

### Classification
*   **Primary uterine inertia**: The uterine contractions are weak, inefficient, and infrequent right from the onset of labor.
*   **Secondary uterine inertia**: The uterine contractions are initially normal and effective but subsequently become weak, infrequent, and ineffective. This is often a result of maternal exhaustion, [[cephalopelvic disproportion]], or obstruction.

### Etiology
The exact physiology of normal uterine contraction is not fully understood, rendering the exact cause of its disordered action somewhat obscure. However, several clinical conditions and risk factors are frequently associated with uterine inertia:
*   **Parity and Age**: More prevalent in the first birth (primigravidae), especially in elderly women.
*   **Gestational age**: Associated with prolonged pregnancy.
*   **Overdistension of the uterus**: Due to conditions like twins and fibroids.
*   **Psychological factors**: An emotional factor such as extreme anxiety and stress can inhibit uterine contractility.
*   **Constitutional factor**: Maternal obesity and poor maternal built.
*   **Mechanical Factors**: A [[contracted pelvis]] and malpresentation prevent the presenting part from exerting adequate pressure on the cervix.
*   **Iatrogenic Factors**: 
    *   Injudicious administration of [[sedatives]], [[Teratology and prescribing in pregnancy#Analgesics|analgesics]], and [[oxytocics]].
    *   Premature attempt at vaginal delivery or attempted instrumental vaginal delivery under light anesthesia.

> **Mnemonic for Etiology: "PEO-COMP"**
> *   **P**rolonged pregnancy
> *   **E**lderly primigravidae / Emotional factors (anxiety, stress)
> *   **O**verdistension (twins/fibroids) / Obesity
> *   **C**ontracted pelvis
> *   **O**xytocics (injudicious administration)
> *   **M**alpresentation
> *   **P**remature attempts at delivery

### Clinical Features & Diagnosis
*   **Contraction Pattern**: The frequency of contractions is decreased (less than 3 per 10 minutes), the duration is short, and the intensity is mild (the [[uterus]] is easily indentable at the peak of contraction).
*   **Basal Tone**: The resting uterine tonus in between contractions is normal or abnormally low.
*   **Maternal State**: The mother is usually not in severe agony during contractions but may develop signs of maternal exhaustion, dehydration, and [[tachycardia]] if the labor is excessively prolonged.
*   **Labor Progress**: There is an arrest or slow rate of cervical dilatation and failure of descent of the presenting part.
*   **[[Partograph]]**: The cervical dilatation graph falls to the right of the alert line and may cross the action line, indicating delayed progress.

> [!warning] Diagram Alert
> Partograph showing a delayed cervical dilatation curve crossing the alert and action lines typical of hypotonic uterine dysfunction

### Complications
**Maternal Complications**:
*   [[Prolonged labor]] and severe maternal exhaustion.
*   Increased risk of intrapartum infection and [[puerperal sepsis]].
*   [[Retained placenta]] and [[postpartum hemorrhage]] (PPH) due to continuation of uterine inertia into the third stage of labor.
*   Increased need for [[operative vaginal delivery]] or [[cesarean section]].

**Fetal Complications**:
*   Fetal hypoxia and fetal distress.
*   Neonatal infection.
*   Increased perinatal morbidity and mortality.

### Management
The core principle in managing uterine inertia is to correct the primary cause if possible, provide supportive care, and augment the uterine contractions to achieve a safe vaginal delivery, provided there is no mechanical obstruction.

#### 1. Initial Assessment and Supportive Care
*   **Rule out Disproportion**: A meticulous [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]] must be performed to ensure that the presentation is cephalic and to rule out absolute obstruction or cephalopelvic disproportion. If CPD is present, augmentation is contraindicated.
*   **Hydration and Nutrition**: Correct dehydration and ketoacidosis with intravenous fluids.
*   **Pain relief**: Administer appropriate [[analgesia]] to relieve maternal anxiety and stress.
*   **Bladder and Bowel Care**: Ensure the bladder is empty, as a full bladder can inhibit uterine contractions and hinder descent.

#### 2. Active Augmentation of Labor
If the pelvis is adequate and the presenting part is favorable, labor should be actively augmented.
*   **Amniotomy (Artificial Rupture of Membranes)**: If the fetal membranes are intact, artificial rupture of membranes is done, taking care to avoid cord prolapse. This stimulates endogenous [[prostaglandins]] release and enhances uterine contractility.
*   **Oxytocin infusion**: 
    *   This is the most effective and widely practiced method for correcting uterine inertia.
    *   Oxytocin infusion is started with 5 units of [[oxytocin]] in normal saline via a controlled intravenous drip.
    *   The infusion rate is gradually escalated (titrated) until a normal physiological contraction pattern is established.
    *   Oxytocin infusion is continued and the labor is managed accordingly.

#### 3. Monitoring and Delivery
*   **Partograph Monitoring**: The progress of labor, including cervical dilatation, descent of the head, uterine contractions, and fetal heart rate must be meticulously recorded at regular intervals on a partograph.
*   **Instrumental Delivery**: Once the cervix is fully dilated and the head is low down in the pelvic cavity, obstetric forceps or a vacuum extractor can be applied to cut short the [[Clinical Course of Labor#Second Stage of Labor|second stage of labor]].
*   **Cesarean Section**: Indicated if there is a failure of augmentation, if fetal distress appears, or if previously unrecognized cephalopelvic disproportion is identified.
*   **Active Management of Third Stage of Labor (AMTSL)**: Mandatory to prevent postpartum hemorrhage, as these patients are at a higher risk of retained placenta and PPH.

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
