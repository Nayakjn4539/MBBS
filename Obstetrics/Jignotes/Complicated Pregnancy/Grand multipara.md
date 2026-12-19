---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Pregnancy
up: 162
---

# Grand multipara

### Definition
A pregnant woman is classified as a **grand multipara** based on her previous obstetric history. Two commonly accepted criteria exist:
*   A woman with a previous history of **four births or more**.
*   A woman who has had **five or more previous viable pregnancies** (Para 5, 6, or more).

These women are universally categorized under **[[high-risk pregnancy]]** due to the physiological exhaustion of the reproductive system and the significantly increased risk of maternal and fetal complications.

### Pathophysiological Changes
Repeated pregnancies lead to structural and functional alterations in the maternal body:
*   **Myometrial Weakness:** Repeated stretching and contracting lead to a weakened myometrium with increased fibrous tissue.
*   **Abdominal Wall Laxity:** Frequent distension results in a lax abdominal wall and a pendulous abdomen.
*   **Pelvic Floor Relaxation:** Repeated deliveries cause stretching and laxity of the pelvic floor muscles and ligaments.

---

### Complications of Grand Multiparity

| Phase | Associated Complications |
| :--- | :--- |
| **Antenatal** | <ul><li>**[[Definition and Classification of Anemia\|Anemia]]**: High prevalence due to depleted iron and folate stores from frequent, closely spaced pregnancies.</li><li>**[[Placenta Previa]]**: Multiparity is a major high-risk factor for low placental implantation due to defective decidualization from prior pregnancies.</li><li>**Placental Abruption**: Increased parity is a recognized predisposing factor.</li><li>**Malpresentations**: A lax abdominal wall and excessive amniotic fluid lead to undue mobility of the fetus, predisposing to [[breech presentation]], transverse lie, and unstable lie.</li><li>**Multiple Pregnancy**: The natural incidence of twinning increases with advancing parity.</li><li>**Medical Disorders**: Higher risk of gestational diabetes mellitus and hypertensive disorders, often compounded by advancing maternal age.</li></ul> |
| **Intrapartum** | <ul><li>**Abnormal Labor**: Can manifest as precipitate labor (due to low pelvic tissue resistance) or [[uterine inertia]] / [[prolonged labor]] (due to a weakened myometrium).</li><li>**Malposition and Malpresentation**: High incidence of [[face presentation]], [[brow presentation]], and [[compound presentation]].</li><li>**Cord Prolapse**: Secondary to a high, unengaged presenting part or malpresentations.</li><li>**[[Uterine Rupture]]**: A life-threatening complication. The weakened myometrium is highly susceptible to rupture, particularly in the presence of [[obstructed labor]], [[cephalopelvic disproportion]], or injudicious use of [[oxytocics]].</li><li>**Operative Interference**: Increased likelihood of needing [[cesarean section]] or instrumental delivery.</li></ul> |
| **Postpartum** | <ul><li>**[[Postpartum Hemorrhage]] (PPH)**: The risk of atonic postpartum hemorrhage is drastically increased due to the overstretched, exhausted myometrium failing to retract effectively.</li><li>**[[Retained Placenta]]**: Higher incidence of placental adherence abnormalities (such as placenta accreta).</li><li>**[[Subinvolution]]**: Delayed return of the uterus to its pre-pregnant state.</li><li>**Thromboembolism**: Increased risk of [[deep vein thrombosis]] and pulmonary embolism associated with high parity.</li></ul> |
| **Fetal** | <ul><li>**Macrosomia**: Fetal birth weight tends to increase with successive pregnancies, raising the risk of [[shoulder dystocia]] and birth trauma.</li><li>**Fetal Distress**: Arising from complications like cord prolapse, placental abruption, or prolonged labor.</li><li>**[[Perinatal Mortality]]**: Increased risk of stillbirths and neonatal deaths.</li></ul> |

---

### Management Protocol

#### Antenatal Care
*   **Mandatory Booking:** Early registration and regular [[antenatal visits]] at a well-equipped center.
*   **Nutritional Support:** Aggressive correction of anemia with iron, folic acid, and calcium supplementation.
*   **Screening:** Early screening for gestational diabetes mellitus and careful blood pressure monitoring.
*   **Ultrasound Surveillance:** To confirm fetal growth, rule out placenta previa, and assess fetal presentation in the third trimester.

#### Intrapartum Care
*   **Institutional Delivery:** Delivery must be conducted in an equipped maternity unit with facilities for emergency cesarean section and blood transfusion.
*   **Labor Monitoring:** Strict vigilance of labor progress using a **[[partograph]]** to detect early signs of prolongation or obstruction.
*   **Judicious Use of Oxytocin:** [[Oxytocin]] augmentation must be used with extreme caution (or avoided completely) due to the highly elevated risk of uterine rupture.
*   **Fetal Surveillance:** Continuous or intermittent electronic fetal monitoring to quickly detect fetal distress.

#### Postpartum Care
*   **[[Active Management of Third Stage of Labor]] (AMTSL):** Absolutely critical to prevent atonic postpartum hemorrhage. Prophylactic oxytocics (e.g., oxytocin, methylergometrine, or misoprostol) should be administered immediately after the delivery of the baby.
*   **Vigilant Observation:** Close monitoring of vital signs and vaginal bleeding in the immediate postpartum period.
*   **Contraceptive Counseling:** Patients must be counseled for permanent contraception (e.g., tubal sterilization or [[vasectomy]] for the partner) or highly effective long-acting reversible contraceptives (e.g., IUCDs) to prevent further high-risk pregnancies.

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
