---
status: pending
tags: []
subject: Obstetrics
topic: Prolonged Labor, Obstructed Labor, Dystocia Caused By Fetal Anomalies
up: 192
---

# Shoulder Dystocia

**Definition**
Shoulder Dystocia is an unpredictable and severe obstetric emergency defined as the delay in the delivery of the fetal shoulders by $\ge$ 1 minute after the complete emergence of the fetal head during a vaginal delivery. In this condition, the anterior fetal shoulder becomes wedged or impacted behind the maternal symphysis pubis, preventing spontaneous delivery despite normal downward traction and maternal pushing efforts.

**Clinical Diagnosis**
Diagnosis is primarily clinical and relies on continuous observation during the [[Clinical Course of Labor#Second Stage of Labor|second stage of labor]]:
*   **Turtle-neck sign (or Turtle sign):** The most classic sign, characterized by the definite recoil of the fetal head back against the maternal perineum after it has delivered.
*   Inadequate or absent spontaneous restitution of the fetal head.
*   The fetal face becomes rapidly plethoric and cyanotic due to compromised venous return and neck compression.

> [!warning] Diagram Alert
> illustration showing the anterior fetal shoulder impacted behind the maternal symphysis pubis with the fetal head recoiled against the perineum (turtle sign)

### Risk Factors
Although many cases occur without warning, several prelabor and intrapartum risk factors strongly predispose a pregnancy to Shoulder Dystocia.

| Category | Risk Factors |
| :--- | :--- |
| **Prelabor / Antepartum Factors** | - Macrosomia (Fetal weight > 4.5 kg or $\ge$ 4500 g)<br>- Maternal [[Diabetes Mellitus]] ([[Diabetes Mellitus in Pregnancy\|Gestational Diabetes]] or overt)<br>- Maternal Obesity<br>- Previous history of Shoulder Dystocia<br>- Postterm pregnancy<br>- Multiparity |
| **Intrapartum Factors** | - Prolonged second stage of labor<br>- [[Operative vaginal delivery]] ([[Forceps delivery]] or [[Vacuum extraction]])<br>- Precipitate labor |

### Associated Complications
Because the umbilical cord is compressed within the birth canal while the body remains undelivered, rapid resolution is required to prevent severe perinatal morbidity and mortality.

*   **Fetal/Neonatal Complications:**
    *   **Brachial Plexus Injury:** Specifically Erb's palsy (involving nerve roots C5, C6), which is the most common fetal complication.
    *   **Fracture of Clavicle** or **Fracture of Humerus**.
    *   Fetal hypoxia, asphyxia neonatorum, and ultimately [[Congenital Toxoplasmosis|fetal death]].
*   **Maternal Complications:**
    *   **[[Postpartum Hemorrhage]] (PPH):** Typically from uterine atony or trauma.
    *   Extensive **perineal lacerations**, [[Cervical and Vaginal Tears#Vaginal Tears|vaginal tears]], or [[Cervical and Vaginal Tears#Cervical Tears|cervical tears]].
    *   **[[Uterine rupture]]**.

### Principles of Management
The management requires a coordinated, multidisciplinary team approach. The primary goal is to release the impacted anterior shoulder without causing permanent nerve injury or fetal asphyxia.

**What NOT to Do (The "Don'ts"):**
*   **NO Fundal Pressure:** Applying pressure to the uterine fundus pushes the anterior shoulder firmer against the symphysis pubis, worsening the impaction and increasing the risk of uterine rupture.
*   **NO Undue Traction:** Do not pull aggressively on the fetal head or neck, as this directly stretches the brachial plexus and causes irreversible neurological damage.
*   **NO Pushing:** Instruct the mother to immediately stop pushing until a maneuver successfully dislodges the shoulder.

### The "HELPERR" Mnemonic for Shoulder Dystocia Drill
The **HELPERR** algorithm provides a standardized sequence of maneuvers to relieve the impaction.

*   **H - Call for Help:** Immediately activate the obstetric emergency response. Involve an experienced obstetrician, anesthesiologist, and neonatologist or pediatric resuscitation team.
*   **E - Evaluate for [[Episiotomy]]:** Perform a generous mediolateral episiotomy. This does not release the bony obstruction but provides more room posteriorly for the clinician's hands to perform internal maneuvers.
*   **L - Legs (McRoberts maneuver):**
    *   This is the most common and first-line maneuver.
    *   Action: Sharply flex and abduct the maternal thighs onto her abdomen.
    *   Mechanism: This flattens the lumbosacral angle and rotates the maternal symphysis pubis cephalad, freeing the impacted anterior shoulder.
*   **P - Suprapubic Pressure:**
    *   Action: An assistant applies firm, downward, and lateral pressure over the maternal suprapubic region (acting on the posterior aspect of the fetal anterior shoulder).
    *   Mechanism: Reduces the bisacromial diameter and rotates the anterior shoulder into the wider oblique diameter of the pelvis. *Coupled with the McRoberts maneuver, this resolves the majority of cases.*
*   **E - Enter Maneuvers (Internal Rotation Maneuvers):**
    *   **Rubin II maneuver:** Insert fingers into the vagina behind the anterior shoulder and push it toward the fetal chest to adduct the shoulder, reducing the bisacromial diameter.
    *   **Wood's corkscrew maneuver:** Place fingers on the anterior aspect of the posterior shoulder and apply pressure to rotate the fetus 180 degrees, allowing the impacted anterior shoulder to release.
    *   **Reverse Wood's corkscrew maneuver:** If the above fails, rotate the fetus in the opposite direction.
*   **R - Remove the Posterior Arm:**
    *   Action: Follow the posterior arm down to the elbow. Sweep the fetal forearm across the chest and deliver the posterior arm and hand.
    *   Mechanism: This drops the posterior shoulder into the pelvis, providing significant room to dislodge the anterior shoulder.
*   **R - Roll the Patient (All-fours maneuver / Gaskin maneuver):**
    *   Action: Roll the mother onto her hands and knees.
    *   Mechanism: Increases pelvic diameters and shifts gravitational forces, which can dislodge the impaction.

> [!warning] Diagram Alert
> flowchart showing the step-by-step sequential algorithm of the HELPERR drill from initial recognition to the execution of internal rotation maneuvers

### Last Resort Maneuvers (Heroic Measures)
If the standard HELPERR sequence fails, life-saving extreme procedures must be initiated to prevent imminent fetal death:
*   **[[Cleidotomy]]:** Intentional division or deliberate fracture of the fetal clavicle to collapse the shoulder girdle and reduce the bisacromial diameter.
*   **[[Symphysiotomy]]:** Surgical division of the maternal symphysis pubis cartilage (arcuate ligament) to instantly widen the pelvic ring. Rare in modern developed settings but a vital tool in resource-poor areas.
*   **Zavanelli maneuver:** Cephalic replacement. The fetal head is actively flexed and pushed back up into the vaginal canal and uterine cavity, followed immediately by an emergency [[cesarean section]]. Administer a tocolytic agent to relax the uterus before attempting replacement.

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
