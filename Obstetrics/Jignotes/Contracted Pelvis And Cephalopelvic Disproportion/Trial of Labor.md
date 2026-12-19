---
status: pending
tags: []
subject: Obstetrics
topic: Contracted Pelvis And Cephalopelvic Disproportion
up: 170
---

# Trial of Labor

### Trial of Labor in [[Contracted Pelvis]] and [[Cephalopelvic Disproportion]]

**Definition**
A trial of labor is the conduction of spontaneous labor under continuous and strict clinical supervision in a pregnant woman with a borderline or mild degree of contracted pelvis or cephalopelvic disproportion (CPD). The aim is to carefully assess whether the fetal head can safely pass through the pelvic cavity via natural mechanisms like moulding and adaptation.

**Objectives**
*   To avoid an unnecessary [[cesarean section]] in cases where the [[maternal pelvis]] might safely allow a vaginal delivery.
*   To evaluate the *"give" of the pelvis* and the ability of the fetal head to undergo safe moulding.
*   To deliver a healthy baby vaginally without causing [[maternal morbidity]] or perinatal morbidity.

> [!warning] Diagram Alert
> flowchart illustrating the decision-making pathway and outcomes for a trial of labor in borderline cephalopelvic disproportion

**Prerequisites and Patient Selection**
For a safe and effective trial of labor, stringent criteria must be met. Strict watchful expectancy is required. 
*   **Degree of Disproportion:** Must be limited to *minor or borderline* contracted pelvis. 
*   **Fetal Presentation:** Must be a vertex presentation.
*   **Fetal Size:** The fetus should be of average size (no fetal macrosomia).
*   **Pelvic Shape:** Favorable pelvic shapes (e.g., gynecoid pelvis) perform better than unfavorable ones (e.g., android pelvis).
*   **Associated Complications:** Absence of any other obstetric complications (e.g., [[placenta previa]], [[preeclampsia]], fetal distress).
*   **Facility Requirements:** Must be conducted in an equipped institution with 24-hour availability of an operating theater, an anesthetist, a pediatrician, and cross-matched blood for an emergency cesarean section.

> **Mnemonic for Prerequisites of a Trial of Labor:**
> **FAVOR**
> **F** - Facility for emergency cesarean section is ready
> **A** - Average sized [[Human Chorionic Gonadotropin|fetus]]
> **V** - Vertex presentation ONLY
> **O** - Only mild/borderline cephalopelvic disproportion
> **R** - Reassuring fetal heart rate

**Contraindications**
*   Absolute or severe cephalopelvic disproportion.
*   Malpresentations (e.g., [[breech presentation]], [[face presentation]], transverse lie).
*   Presence of a compromised uterine scar (e.g., prior classical cesarean section). *Note: A trial of labor after cesarean (TOLAC) for a lower segment scar is a separate entity with its own specific protocols.*
*   Signs of existing fetal distress or maternal distress.
*   Postterm pregnancy or elderly primigravida with associated high-risk factors.

**Conduction and Monitoring**
The core of a trial of labor relies on **watchful expectancy** and the meticulous plotting of labor events.

*   **Use of Partograph:** Labor progress *must* be mapped with a [[partograph]]. This provides a visual and quantitative graphical record of cervical dilatation and fetal descent against time, allowing for the early diagnosis of dysfunctional labor due to disproportion.
*   **Maternal Monitoring:** 
    *   Regular assessment of maternal pulse, blood pressure, temperature, and hydration status.
    *   Watch for signs of maternal exhaustion or [[Metabolic Acidosis|ketoacidosis]].
*   **Fetal Monitoring:**
    *   Continuous electronic fetal monitoring (EFM) or frequent intermittent auscultation to ensure a reassuring fetal heart rate.
    *   Observe the amniotic fluid for meconium staining.
*   **Uterine Contractions:**
    *   Assess frequency, intensity, and duration.
    *   *Role of Oxytocin:* [[Oxytocin]] may be used cautiously to augment labor if uterine contractions are inadequate, but hyperstimulation must be strictly avoided as it can precipitate [[uterine rupture]] or fetal hypoxia.
*   **Progress of Labor (Vaginal Examination):**
    *   Assess the degree of cervical dilatation and effacement.
    *   Evaluate the descent of the fetal head (station).
    *   Assess the degree of moulding and the formation of caput succedaneum. Severe moulding or a rapidly enlarging caput without head descent indicates impending [[obstructed labor]].

**Outcomes and Management**

| Outcome | Clinical Indicators | Management Strategy |
| :--- | :--- | :--- |
| **Successful Trial** | Progressive cervical dilatation; adequate descent of the fetal head; reassuring fetal heart rate; acceptable moulding. | Allow vaginal delivery. May require assisted delivery using obstetric forceps or [[vacuum extraction]] (ventouse) combined with a deep [[episiotomy]] to overcome perineal resistance and prevent injuries. |
| **Failed Trial** | Arrest of cervical dilatation or fetal descent (crossing the action line on the partograph); severe moulding; signs of maternal distress; nonreassuring fetal heart rate; formation of a retraction ring. | Terminate the trial immediately. Perform an emergency cesarean section to prevent obstructed labor, uterine rupture, or [[perinatal mortality]]. |

**Complications of a Failed or Prolonged Trial**
If the trial is prolonged inappropriately beyond safe parameters, it can lead to:
*   **Maternal:** Obstructed labor, uterine rupture, [[postpartum hemorrhage]], [[puerperal sepsis]], and subsequent fistulas (e.g., vesicovaginal fistula).
*   **Fetal:** [[Perinatal asphyxia]], intracranial hemorrhage (due to excessive head compression and supermoulding), birth trauma, and [[Congenital Toxoplasmosis|fetal death]].

> [!warning] Diagram Alert
> visual guide to assessing the degree of moulding and caput succedaneum during a vaginal examination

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
