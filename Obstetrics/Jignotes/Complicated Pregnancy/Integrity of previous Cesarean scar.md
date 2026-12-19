---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Pregnancy
up: 159
---

# Integrity of previous Cesarean scar

### Evaluation of Previous Cesarean Scar Integrity

The assessment of uterine scar integrity is paramount in managing a subsequent pregnancy, primarily to prevent the catastrophic complication of [[uterine rupture]]. The type of prior incision, healing complications, and current clinical parameters heavily influence the decision between a trial of labor after cesarean (TOLAC) and an elective repeat cesarean section (ERCS).

#### 1. Types of Uterine Scars and Rupture Risk

The integrity of the uterine scar depends largely on the anatomical site of the previous surgical incision. The lower segment cesarean scar heals more perfectly and is mechanically sounder than a classical cesarean scar.

| Parameter | Lower Segment Cesarean Scar | Classical Cesarean Scar / Hysterotomy Scar |
| :--- | :--- | :--- |
| **Integrity** | Mechanically sound | Weak and prone to giving way |
| **Incidence of Rupture** | 0.2% – 1.5% (approx. 0.8% - 1% for 1 prior) | 4% – 9% |
| **Timing of Rupture** | Usually occurs only during active labor | Can occur during late pregnancy *or* labor |
| **Maternal Mortality (post-rupture)** | Less frequent | High (approx. 5%) |
| **Perinatal Mortality (post-rupture)** | 1 in 8 | 6 in 8 |
| **Delivery Plan** | Suitable candidate for [[vaginal birth after cesarean]] (VBAC) | Absolute indication for elective cesarean section |

#### 2. Factors Influencing Scar Integrity

A weakened uterine scar is predisposed to dehiscence or rupture. Detailed evaluation of previous operative notes is mandatory to identify high-risk factors.

*   **Indication for Previous Surgery:** 
    *   *Repetitive vs. Non-repetitive:* A non-repetitive cause (e.g., [[breech presentation]], fetal distress) is favorable for future vaginal delivery, whereas repetitive causes (e.g., [[cephalopelvic disproportion]]) increase the risk of recurrent obstructed labor and strain on the scar.
    *   [[Placenta previa]] in the previous pregnancy makes the scar weak due to imperfect tissue apposition and thrombosis of placental sinuses.
*   **Intraoperative Complications:** Technical difficulties during the primary operation, such as lateral extension of the incision or tears involving branches of the uterine vessels, significantly compromise scar integrity.
*   **Postoperative Healing:** Prolonged labor prior to the primary cesarean increases the chance of [[puerperal sepsis]], which interferes with normal wound healing and severely weakens the scar. A history of postoperative fever > 38°C often points to wound infection and subsequent poor scar formation.

*Mnemonic for History Taking in Previous CS:* **C-S-S-C-A-R**
*   **C** – **C**ause (Indication: Repetitive vs. Non-repetitive)
*   **S** – **S**ite of incision (Lower segment vs. Classical)
*   **S** – **S**epsis (Postoperative infection history)
*   **C** – **C**omplications (Tears, extensions, hemorrhage)
*   **A** – **A**mount of time (Inter-delivery interval)
*   **R** – **R**adiological thickness (Ultrasound evaluation of the lower uterine segment)

#### 3. Assessment and Investigations

Determining the true strength of a uterine scar prior to labor involves a combination of historical review and imaging.

*   **[[Ultrasonography]]:** Transvaginal sonography (TVS) and transabdominal sonography are utilized in the late third trimester to assess lower uterine segment thickness. Thinning of the lower uterine segment can predict a higher risk of scar defect or uterine rupture.
*   **Hysterography:** If performed during the interconceptional period (at least 6 months post-operation), a wedge depression of more than 5 mm at the scar site indicates a significant scar defect. 

#### 4. Scar Dehiscence vs. Scar Rupture

Differentiating between these two entities is critical during a [[trial of labor]].
*   **Scar Dehiscence:** The uterine muscle separates, but the overlying visceral peritoneum remains intact. It is often asymptomatic, without significant hemorrhage or immediate fetal compromise, and is frequently an incidental finding during a repeat [[cesarean section]].
*   **Complete Uterine Rupture:** Disruption of all uterine layers including the serosa, leading to direct communication between the uterine cavity and the peritoneal cavity. This results in severe maternal hemorrhage, extrusion of the fetus into the abdomen, and catastrophic fetal hypoxia.

#### 5. Clinical Features of Impending Scar Rupture

Diagnosis of scar rupture during labor is predominantly clinical. Continuous monitoring is essential for early detection. Warning signs include:
1.  **Fetal Compromise:** Non-reassuring fetal heart rate tracing (e.g., severe variable or late decelerations, fetal bradycardia) is often the first and most reliable sign of impending rupture.
2.  **Loss of Station:** A sudden loss of station of the presenting part upon vaginal examination.
3.  **Uterine Activity Changes:** Sudden cessation of uterine contractions or loss of baseline uterine tone.
4.  **Maternal Hemodynamics:** Development of maternal [[tachycardia]], hypotension, or features of [[hypovolemic shock]].
5.  **Pain:** Severe, constant abdominal pain breaking through epidural analgesia, or extreme suprapubic tenderness over the scar site.
6.  **Vaginal Bleeding:** Sudden onset of fresh bleeding per vaginum.

> [!warning] Diagram Alert
> flowchart comparing the management pathway of a patient attempting VBAC vs. Elective Repeat Cesarean Section based on scar integrity assessment

#### 6. Management Guidelines: TOLAC vs. ERCS

All women with a prior cesarean delivery must be carefully counseled regarding the risks and benefits of a planned vaginal birth versus an elective repeat cesarean section.

**Prerequisites for TOLAC (Trial of Labor After Cesarean):**
*   Only one previous lower segment cesarean section with an uncomplicated recovery.
*   Clinically adequate pelvis and absence of cephalopelvic disproportion.
*   Continuous electronic fetal monitoring.
*   Immediate availability of an experienced obstetrician, anesthesiologist, pediatrician, and a functioning operating theater and blood bank.

**Absolute Contraindications to TOLAC:**
*   Previous classical cesarean section or hysterotomy.
*   Previous inverted T incision or vertical extension of a lower segment scar.
*   Previous myomectomy scar that entered the endometrial cavity.
*   Presence of contracted pelvis or active maternal genital herpes infection. 

**Intrapartum Precautions:**
If TOLAC is attempted, judicious use of [[oxytocin]] is required. Overzealous labor augmentation or the use of [[prostaglandins]] for cervical ripening significantly increases the risk of uterine rupture and should be avoided in scarred uteri.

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
