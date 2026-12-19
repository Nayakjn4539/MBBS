---
status: pending
tags: []
subject: Obstetrics
topic: Preterm Labor, Prom And Postmaturity
up: 154
---

# Prolonged Pregnancy and Postmaturity

### DEFINITION AND TERMINOLOGY

Prolonged Pregnancy (also known as Postterm Pregnancy or Postdates Pregnancy) is defined as a pregnancy that extends to or beyond 42 completed weeks (294 days) of gestation, calculated from the first day of the Last Menstrual Period (LMP). 

It is crucial to distinguish between exact terminology. "42nd week" refers to 41 weeks and 1 through 6 days, whereas the cardinal number "42 weeks" refers to precisely 42 completed weeks.

### DIAGNOSIS AND GESTATIONAL DATING

The most important parameter in evaluating suspected Postterm Pregnancy is the accurate calculation of Gestational Age. 

*   **Menstrual History:** The Last Menstrual Period (LMP) is a reliable guide if the patient remembers the exact date, has a history of regular menstrual cycles, and has no history of [[Oral Contraceptives]] intake in the 3 months prior to conception.
*   **Sonographic Evaluation:** In cases of discrepancy between LMP and clinical examination, a first-trimester Ultrasound Examination is the most accurate method for establishing gestational maturity.
*   **Radiological Assessment (Historical/Adjunct):** Straight X-ray abdomen can assess fetal maturity by checking the appearance and density of ossification centers:
    *   *Lower end of the femur:* Appears at 36–37 weeks.
    *   *Upper end of the tibia:* Appears at 38–40 weeks.

### POSTMATURITY SYNDROME

Postmaturity Syndrome refers to a specific set of fetal and neonatal physical characteristics resulting from continuing pregnancy beyond term, largely due to age-related Placental Insufficiency.

**Clinical Features of the Neonate:**
*   Loss of Subcutaneous Fat (giving a wasted, thin appearance)
*   Dry, peeling, and parchment-like skin (loss of vernix caseosa)
*   Long Fingernails
*   Increased and abundant Scalp Hair
*   Skin and umbilical cord stained with Meconium (Characteristically, **Saffron-colored meconium** or golden yellow/green is seen in postmaturity)

> **Mnemonic for Postmaturity Syndrome features: "HAIR"**
> *   **H**air on scalp is abundant
> *   **A**dvent of meconium staining (saffron/yellow-green)
> *   **I**ncreased fingernail length
> *   **R**educed subcutaneous fat (dry/peeling skin)

---

### COMPLICATIONS AND RISKS

Continuing a pregnancy beyond 42 weeks carries an increased risk of both Perinatal Morbidity and maternal complications.

| **Maternal Complications** | **Fetal and Neonatal Complications** |
| :--- | :--- |
| **[[Prolonged Labor]]** (due to a large baby and poor head moulding) | **Fetal Macrosomia** (Birth weight > 90th percentile) leading to [[Shoulder Dystocia]] |
| Increased incidence of **[[Cesarean Section]]** | **Postmaturity Syndrome** |
| Increased rate of **Instrumental Delivery** (Forceps/Vacuum) | **[[Oligohydramnios]]** (AFI < 5 cm) leading to cord compression |
| Severe **Perineal Lacerations** | **[[Meconium Aspiration Syndrome]]** (MAS) |
| **[[Postpartum Hemorrhage]]** (PPH) | **Fetal Distress** and hypoxia secondary to Placental Insufficiency |
| Increased risk of **Puerperal Infection** | Increased risk of **[[Intrauterine Fetal Death]]** (IUFD) and **[[Perinatal Mortality]]** |
| Significant parental anxiety | Neonatal asphyxia |

---

### ANTENATAL FETAL SURVEILLANCE

Because the primary risk to the fetus is Placental Insufficiency and Oligohydramnios, stringent Fetal Surveillance is initiated when a pregnancy approaches or passes the expected date of delivery.

*   **Nonstress Test (NST):** Performed twice weekly to assess fetal heart rate reactivity.
*   **[[Biophysical Assessment of foetal Wellbeing|Amniotic Fluid Index]] (AFI):** Sonographic estimation of amniotic fluid volume. An AFI < 5 cm or a single deepest pocket < 2 cm indicates significant Oligohydramnios and mandates immediate induction or delivery.
*   **Biophysical Profile (BPP):** A modified BPP (combining NST and AFI) is commonly utilized.
*   **Doppler Velocimetry:** Assessment of the Umbilical Artery and Middle Cerebral Artery waveforms to detect early signs of fetal hypoxia. Absence of umbilical artery end-diastolic velocity indicates severe fetal jeopardy.

---

### MANAGEMENT PROTOCOL

The core dilemma in managing a Prolonged Pregnancy is balancing the risks of intrauterine fetal demise against the risks of [[Indications and Contraindications of Labour#Induction of Labor|Induction of Labor]].

#### 1. Uncomplicated Group
If the pregnancy reaches 41 to 42 weeks without associated high-risk factors:
*   **Induction of Labor:** Immediate induction is the standard of care.
*   **Cervical Ripening:** Assessment via Bishop Score. If the cervix is unfavorable, pre-induction cervical ripening using [[Prostaglandins]] (e.g., PGE2 gel) is performed.
*   **Amniotomy and [[Oxytocin]]:** Once the cervix is favorable, low rupture of membranes (amniotomy) is performed followed by an Oxytocin infusion to augment uterine contractions.

#### 2. Complicated Group
If the post-term pregnancy is associated with high-risk factors that compromise Placental Perfusion or fetal reserves:
*   **Indications for Elective Cesarean Section:**
    *   Elderly Primigravida
    *   [[Preeclampsia]]
    *   Rh-Isoimmunization
    *   Fetal compromise detected on BPP/Doppler
    *   Severe Oligohydramnios
    *   Unfavorable cervix with thick meconium-stained liquor
    *   Suspected Fetal Macrosomia leading to [[Cephalopelvic Disproportion]]

#### 3. Intrapartum Care (During Labor)
*   **Analgesia:** More analgesia (e.g., Epidural Analgesia) is often required due to prolonged labor and a large fetus.
*   **Monitoring:** Continuous Electronic Fetal Monitoring (EFM) is mandatory to detect early signs of Fetal Distress.
*   **Delivery Precautions:**
    *   Be fully prepared to manage Shoulder Dystocia (e.g., McRoberts maneuver).
    *   If Fetal Distress appears, prompt delivery is executed via Cesarean Section or [[Operative Vaginal Delivery]] (forceps/ventouse) depending on the station of the head.
    *   A neonatologist should be present at birth to manage potential Meconium Aspiration Syndrome and perform immediate neonatal resuscitation.

> [!warning] Diagram Alert
> Flowchart detailing the management algorithm of post-term pregnancy comparing expectant surveillance vs. induction of labor vs. elective cesarean section based on Bishop score and fetal compromise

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
