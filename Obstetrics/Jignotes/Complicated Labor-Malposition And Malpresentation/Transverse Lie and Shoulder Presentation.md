---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 186
---

# Transverse Lie and Shoulder Presentation

### Definition and Basic Concepts
In a transverse lie, the long axis of the [[Human Chorionic Gonadotropin|fetus]] is perpendicular to the long axis of the mother. When the fetus is in a transverse lie, the presenting part at the pelvic brim is the shoulder, leading to a shoulder presentation.

*   **Incidence:** Occurs in approximately 0.5% of deliveries.
*   **Presenting Part:** Shoulder, arm, or trunk.
*   **Denominator:** Acromion or scapula.
*   **Vaginal Delivery:** Spontaneous vaginal delivery of a full-term living fetus is impossible.

### Etiology and Risk Factors
The causes of a transverse lie can be remembered using the mnemonic **"PREP MUM"**:
*   **P**rematurity (Most common overall cause)
*   **R**estricted pelvis ([[contracted pelvis]])
*   **E**xtra fluid ([[polyhydramnios]])
*   **P**lacenta previa (Most common cause at term)
*   **M**ultiparity (especially grand multiparas with a lax abdominal wall)
*   **U**terine anomalies (e.g., bicornuate uterus, septate uterus)
*   **M**ultiple gestation (twin pregnancy)

*Also associated with pelvic tumors such as uterine fibroids blocking the pelvic inlet.*

### Diagnosis

#### 1. Abdominal Examination (Leopold maneuvers)
*   **Inspection:** The abdomen appears disproportionately wider rather than longer. The fundal height is less than expected for the gestational age.
*   **Fundal Grip (First Maneuver):** Feels empty because neither the fetal head nor the breech is occupying the uterine fundus.
*   **Lateral Grips (Second Maneuver):** The hard, round fetal head is palpable on one maternal flank, while the softer, broader fetal breech is felt on the opposite side.
*   **Pelvic Grip (Third/Fourth Maneuvers):** The pelvic brim is empty.

> [!warning] Diagram Alert
> abdominal palpation findings highlighting an empty fundus and laterally positioned fetal head and breech in transverse lie

#### 2. Vaginal Examination
*   **Early Labor:** The presenting part is very high and often cannot be reached. The bag of membranes may be elongated (sausage-shaped).
*   **Active Labor / Ruptured Membranes:** The examiner may feel the ribs ("grid-iron" feel), the scapula, the clavicle, or the axilla. 
*   **Determining Fetal Position:** The position of the axilla points to the direction of the fetal head. The location of the scapula determines whether the back is positioned anteriorly or posteriorly. 
*   *Note:* A prolapsed hand may be felt in the vagina.

#### 3. Imaging
*   **[[Ultrasonography]]:** The gold standard to confirm the diagnosis, evaluate fetal well-being, estimate fetal weight, detect any fetal anomalies, and rule out [[placenta previa]] or pelvic masses.

### Complications

#### Maternal Complications
*   **[[Obstructed labor]]:** Leads to severe maternal exhaustion, dehydration, and ketoacidosis.
*   **[[Uterine rupture]]:** Usually occurs in the lower uterine segment due to excessive thinning (pathological retraction ring of Bandl) from neglected obstructed labor.
*   **[[Postpartum hemorrhage]] (PPH):** Secondary to uterine atony or trauma.
*   **Increased Operative Morbidity:** High risks associated with emergency [[cesarean section]] or complex destructive procedures.
*   **Infection:** Prolonged rupture of membranes increases the risk of chorioamnionitis and [[puerperal sepsis]].

#### Fetal Complications
*   **Cord prolapse:** Transverse lie carries the highest risk for umbilical cord prolapse among all presentations because the presenting part does not neatly fill the pelvic inlet.
*   **Fetal hypoxia and Asphyxia:** Due to cord compression, placental separation, or tetanic uterine contractions.
*   **Fetal Trauma:** If vaginal manipulation is poorly executed.
*   **Fetal Death:** High perinatal mortality rate, especially in neglected shoulder presentations.

### Obstetric Management

Management strictly depends on the gestational age, the onset of labor, and the status of the fetal membranes.

#### 1. Antenatal Period (Late Pregnancy)
*   If diagnosed before 36 weeks, conservative expectant management is followed as spontaneous version to a longitudinal lie often occurs.
*   **External cephalic version (ECV):** If the transverse lie persists at or after 36-37 weeks, ECV can be attempted to manually turn the fetus to a cephalic presentation, provided there are no contraindications (e.g., placenta previa, ruptured membranes, severe [[preeclampsia]], or prior classical cesarean scar). 
*   If ECV is successful, a stabilizing induction of labor with an oxytocin infusion and early amniotomy can be performed if the patient is at term and the head becomes fixed in the pelvis.

#### 2. During Labor (Intrapartum Management)
Spontaneous vaginal delivery is impossible; immediate intervention is critical.

| Clinical Scenario | Management Strategy |
| :--- | :--- |
| **Early Labor / Intact Membranes** | An immediate **cesarean section** is the treatment of choice to prevent membrane rupture and subsequent cord prolapse. |
| **Advanced Labor / Ruptured Membranes** | Proceed directly to **cesarean section**. A classical (vertical) uterine incision may occasionally be necessary if the lower uterine segment is poorly formed or if the fetus is tightly impacted (e.g., a back-down transverse lie). |
| **Second Twin in Transverse Lie** | If the first twin delivers and the second twin is transverse, **internal podalic version (IPV)** followed by breech extraction can be performed by a skilled obstetrician, or a cesarean section can be done. |

#### 3. Neglected Shoulder Presentation / Dead Fetus
A neglected shoulder presentation occurs when the condition goes undiagnosed or mismanaged, leading to obstructed labor, a prolapsed arm, drained amniotic fluid, and often a dead fetus.
*   **Modern Management:** **Cesarean section** remains the safest and preferred method of delivery even if the fetus is dead. This approach prevents catastrophic maternal trauma, such as uterine rupture, which is highly likely if complex vaginal manipulations are attempted on a thinned-out lower uterine segment.
*   **Historical Management:** Destructive procedures like **decapitation** (using a Blond-Heidler saw) or **[[evisceration]]** were previously taught for a dead impacted fetus but are largely obsolete in modern obstetrics due to the extremely high risk of maternal morbidity.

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
