---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 272
---

# Version

### External Cephalic Version (ECV)

External Cephalic Version (ECV) is a manipulative procedure performed through the maternal abdomen to change a non-cephalic fetal presentation (such as breech or transverse lie) into a cephalic presentation, thereby facilitating a normal vaginal delivery.

**Indications and Timing**
* **[[Breech presentation]]**: Attempted to turn the fetus to a cephalic presentation.
* **Transverse lie**: 
  * If the patient presents in the antenatal period with a palpable transverse lie, ECV is typically performed at or beyond **36 weeks**.
  * If the patient presents in the **latent phase** of labor with a transverse lie, ECV can still be attempted. 
  * *(Note: If the patient is in the active phase of labor with a transverse lie, ECV is not appropriate, and a [[Cesarean section]] is indicated)*.
* **Stabilizing induction of labor**: ECV can be performed after 37 weeks (if not contraindicated). Once the lie is made longitudinal and stable, an [[oxytocin]] infusion is started to initiate effective uterine contractions, followed by low rupture of the membranes (amniotomy).

**Contraindications**
The absolute contraindications for performing an External Cephalic Version include:
* [[Placenta previa]]
* Multiple pregnancies
* History of [[antepartum hemorrhage]]
* Intrauterine Growth Restriction (IUGR)
* Severe [[preeclampsia]] and [[Systemic hypertension|hypertension]]
* Rupture of membranes

*Crucial Clinical Point*: A previous lower uterine scar (from a prior Cesarean delivery) is **not** an absolute contraindication. However, ECV in such patients must be performed with extreme caution and without applying undue force.

**Complications and Precautions**
* **[[Uterine rupture]]**: Forcible external version, especially when performed under general anesthesia, is a known cause of iatrogenic/traumatic uterine rupture during pregnancy.
* **Fetomaternal Hemorrhage**: The manipulation involved in ECV carries a risk of fetomaternal hemorrhage. In Rh-negative women, administration of **300 mcg (1500 IU)** of Anti-D immunoglobulin is mandatory following the procedure to prevent Rh alloimmunization.

> [!warning] Diagram Alert
> Flowchart detailing the patient selection, contraindications, and step-by-step procedure of External Cephalic Version (ECV) including post-procedure fetal monitoring and administration of Anti-D

---

### Internal Podalic Version (IPV)

Internal Podalic Version (IPV) is an obstetric maneuver in which the physician's hand is introduced into the uterine cavity to grasp the fetal feet and turn the fetus to a footling presentation. It is typically followed by breech extraction (partial or total).

**Indications**
* The most common modern indication for IPV is the delivery of a retained **second twin** (when the fetus is in a non-longitudinal lie).

**Prerequisites (Conditions to be Fulfilled)**
Before attempting IPV, the following criteria must be met:
1. The **cervix** must be fully dilated.
2. The **liquor amnii** (amniotic fluid) volume must be adequate to allow for safe intrauterine fetal manipulation.
3. The fetus must be living.

**Contraindications**
* IPV must **never** be attempted in cases of neglected **[[obstructed labor]]**, even if the baby is alive, due to the prohibitively high risk of maternal and fetal morbidity.

**Procedural Steps**
* **Assessment**: An experienced obstetrician must carefully assess the fetal lie, presentation, and fetal heart rate (FHR) using abdominal palpation, [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]], and/or transabdominal [[ultrasonography]].
* **Monitoring**: Close and continuous FHR monitoring is essential throughout the procedure.
* **Anesthesia**: The procedure should be performed under general anesthesia (to provide adequate uterine relaxation) or epidural anesthesia.

**Complications**
* **Uterine rupture**: IPV is a highly manipulative intra-uterine procedure. It is a recognized cause of iatrogenic/traumatic uterine rupture during labor, especially if performed following obstructed labor.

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
