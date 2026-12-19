---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 187
---

# Unstable Lie

An unstable lie is a clinical condition where the fetal lie (the relationship between the long axis of the fetus and the long axis of the mother) constantly changes between longitudinal, transverse, and oblique presentations, typically observed after 36 weeks of gestation. *(Note: The explicit definition and specific diagnostic criteria of an unstable lie are drawn from general medical knowledge outside the provided sources and should be independently verified.)* 

#### Etiology and Mechanism
The primary mechanism behind an unstable lie is either an excess of intrauterine space allowing undue mobility of the fetus, or a mechanical obstruction at the pelvic brim that prevents the fetal head from properly engaging into the pelvis. 

Here are the major contributing factors categorized by origin:

| Category | Associated Conditions |
| :--- | :--- |
| **Maternal/Uterine Factors** | • Multiparae with a lax abdominal wall (allows undue mobility of the fetus). <br> • Uterine anomaly. <br> • Pelvic tumour (prevents engagement). <br> • [[Contracted pelvis]]. |
| **Placental Factors** | • [[Placenta previa]] (placenta located in the lower uterine segment prevents head engagement). |
| **Fetal Factors** | • [[Polyhydramnios]] (creates excessive fluid space, allowing the fetus to float freely). <br> • [[Oligohydramnios]]. |

**Easy-to-Remember Mnemonic for Causes:** 
Think **PUMP** for a fetus "pumping" around the uterus:
*   **P** - Placenta previa / Pelvic tumour
*   **U** - Uterine anomaly 
*   **M** - Multiparae (lax abdominal wall)
*   **P** - Polyhydramnios

#### Diagnosis
*(Note: Diagnostic steps are supplemented with general medical knowledge outside the provided sources).*
*   **Clinical Examination:** Repeated abdominal examinations (Leopold's maneuvers) across different antenatal visits in the late third trimester reveal varying presentations (e.g., cephalic one week, transverse the next). 
*   **Imaging:** [[Ultrasonography]] is mandatory to accurately determine the current fetal lie, locate the placenta (to rule out placenta previa), assess amniotic fluid volume, and check for any fetal or uterine anomalies.

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for a changing fetal lie leading to the confirmation of an unstable lie via ultrasonography

#### Complications
If left unmanaged, an unstable lie carries significant risks, primarily during the onset of labor or membrane rupture:
*   **Cord prolapse:** This is the most dangerous complication. If the membranes rupture while the presenting part is not engaged (e.g., in a transverse or oblique lie), the umbilical cord can easily slip past the fetus.
*   **Premature rupture of membranes:** Can lead to an obstetric emergency due to the unengaged presenting part.
*   **Fetal distress:** Unexplained fetal distress during labor can be an indicator of an occult cord prolapse or cord presentation resulting from the unstable positioning.

#### Management 
The management of an unstable lie requires careful timing and must occur under strict medical supervision.

**1. Elective Cesarean Section**
*   **Indications:** A [[cesarean section]] is the preferred method of delivery in the majority of cases, especially when associated with high-risk complicating factors. 
*   **Associated Factors:** It is absolutely indicated if the patient has concurrent [[pre-eclampsia]], placenta previa, or a contracted pelvis.

**2. Stabilizing Induction of Labor**
If there are no contraindications for a vaginal delivery, a specialized induction protocol can be attempted. This is done to manually align the fetus and stimulate labor before the lie can change again.
*   **Step 1:** An External cephalic version (ECV) is performed (if not contraindicated) after 37 weeks to manually turn the fetus into a longitudinal/cephalic lie. 
*   **Step 2:** Once the lie is longitudinal, an oxytocin infusion is started to initiate effective uterine contractions, which helps push the presenting part down to become fixed in the maternal pelvis.
*   **Step 3:** This is followed by a low rupture of the membranes, known as amniotomy. If the head is not fully engaged prior to the amniotomy, oxytocin should be used first to drive the head down.
*   **Step 4:** The labor is then closely monitored for a successful vaginal delivery. 

**Critical Precautions During Stabilizing Induction:**
*   **Location:** Surgical induction must be conducted in the operation theatre with everything prepared for an immediate cesarean section in case of failure or emergency.
*   **Vaginal Examinations:** Internal vaginal examinations must be strictly carried out both *before* and *after* the amniotomy to immediately identify any accidental cord prolapse or cord presentation.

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
