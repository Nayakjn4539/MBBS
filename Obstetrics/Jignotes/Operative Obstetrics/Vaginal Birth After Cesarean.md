---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 275
---

# Vaginal Birth After Cesarean

### Definitions and Terminology
*   **Trial of Labor After Cesarean (TOLAC):** The planned attempt to deliver vaginally by a woman who has had a previous cesarean delivery. 
*   **Vaginal Birth After Cesarean (VBAC):** A successful vaginal delivery in a woman who has previously undergone a [[cesarean section]].
*   **Elective Repeat Cesarean Section (ERCS):** A planned, scheduled cesarean delivery in a woman with a previous cesarean, without attempting a trial of labor.

### Counseling and Success Rates
All women with a history of a prior cesarean delivery should be thoroughly counseled regarding the maternal and perinatal risks and benefits of both TOLAC and ERCS. 
*   The chance of a successful planned VBAC is approximately 70% in appropriately selected candidates.
*   When successful, VBAC avoids the morbidities associated with multiple cesarean deliveries, such as placenta accreta spectrum, pelvic adhesions, and cesarean hysterectomy. 

### Risk of Uterine Rupture
The most significant and dreaded complication of TOLAC is [[uterine rupture]]. 
*   The risk of uterine rupture during a trial of labor is approximately 7 per 1,000 (0.7%), compared to 0.2 per 1,000 in an unscarred uterus.
*   In comparison, the risk of rupture during an ERCS is around 1 per 10,000. 
*   The integrity of the previous uterine scar is the primary determinant of rupture risk.

| Feature | Lower Segment Scar | Classical Scar / Hysterotomy Scar |
| :--- | :--- | :--- |
| **Integrity** | Sound and strong | Weak |
| **Timing of Rupture** | May occur only during active labor | May occur during late pregnancy *and* active labor |
| **Incidence of Rupture** | 0.2% – 1.5% | 4% – 9% |
| **Maternal Death Risk** | Less | ~5% |
| **Perinatal Death Risk**| 1 in 8 cases of rupture | 6 in 8 cases of rupture |

### Prerequisites for TOLAC
Before permitting a Trial of Labor After Cesarean, rigorous criteria must be fulfilled to optimize maternal and fetal safety:
*   A history of only one prior transverse low-segment cesarean delivery.
*   An adequate [[maternal pelvis]] (no evidence of [[cephalopelvic disproportion]]).
*   The delivery must occur in a hospital equipped to perform a timely emergency cesarean section (typically within a 30-minute timeframe).
*   Readily available blood transfusion facilities and an experienced anesthesiologist.
*   Proper informed consent clearly documenting the discussion of risks and benefits.

> [!warning] Diagram Alert
> Flowchart detailing the decision-making algorithm for a pregnant woman with a prior cesarean scar, branching into ERCS and TOLAC based on prior incision type, maternal pelvis adequacy, and obstetric complications

### Contraindications to TOLAC
A trial of labor is absolutely contraindicated in certain clinical scenarios where the risk of scar dehiscence or rupture is unacceptably high.

**Mnemonic to remember absolute contraindications for VBAC: CRASH**
*   **C**lassical scar or prior inverted T incision.
*   **R**upture history (prior uterine rupture).
*   **A**bnormal pelvis or cephalopelvic disproportion.
*   **S**car from prior [[Myomectomy#Myomectomy|myomectomy]] that entered the endometrial cavity.
*   **H**igh-risk obstetric factors (e.g., active [[genital herpes]], [[placenta previa]], or malpresentations).

*Note:* Fetal macrosomia (especially estimated fetal weight > 4000 g in women with maternal diabetes) requires cautious consideration, as it increases the risk of failed trial of labor and [[shoulder dystocia]].

### Intrapartum Management of TOLAC

#### Monitoring and Labor Care
*   **Fetal Surveillance:** Continuous electronic fetal monitoring (EFM) is mandatory, as nonreassuring fetal heart rate patterns (such as fetal bradycardia or recurrent variable decelerations) are often the first signs of uterine rupture.
*   **Pain Management:** Epidural analgesia is safe, highly effective, and recommended. It does not mask the signs of uterine rupture, as the pain of rupture often breaks through the epidural block.
*   **Vaginal Examination:** Progress of labor should be closely tracked using a [[partograph]] to detect dysfunctional labor early.

#### Induction and Augmentation of Labor
*   Spontaneous onset of labor offers the highest success rates for VBAC.
*   **Safe Methods:** Amniotomy and the use of a Foley catheter for cervical ripening are considered safe.
*   **[[Oxytocin]] Use:** Oxytocin infusion may be used judiciously for induction or augmentation of labor, but high maximum doses are associated with an unacceptably high risk of uterine rupture.
*   **Contraindicated Methods:** [[Prostaglandins]] (such as [[misoprostol]] and dinoprostone) should **not** be used for cervical ripening or induction in women with a prior cesarean scar due to a substantially increased risk of uterine rupture.

### Diagnosis of Uterine Rupture during TOLAC
Vigilance is required to detect impending or actual uterine rupture. Clinical manifestations may be sudden and catastrophic:
*   Abrupt onset of abnormal fetal heart rate patterns (most common and earliest sign).
*   Severe lower [[Chronic abdominal pain|abdominal pain]] or a tearing sensation, potentially breaking through epidural analgesia.
*   Sudden cessation of uterine contractions.
*   Loss of fetal station (the presenting part recedes upwards into the maternal abdomen).
*   Vaginal bleeding or [[hematuria]].
*   Signs of maternal [[hypovolemic shock]] (tachycardia, hypotension).

If uterine rupture is suspected, immediate [[Septic Abortion#Laparotomy|laparotomy]] and cesarean delivery are life-saving interventions, followed by repair of the defect or obstetric hysterectomy if bleeding cannot be controlled.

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
