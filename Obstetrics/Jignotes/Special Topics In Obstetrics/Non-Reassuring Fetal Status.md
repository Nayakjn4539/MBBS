---
status: pending
tags: []
subject: Obstetrics
topic: Special Topics In Obstetrics
up: 294
---

# Non-Reassuring Fetal Status 

Non-reassuring fetal status, historically termed fetal distress, implies that the physiological condition of the [[Human Chorionic Gonadotropin|fetus]] is compromised, usually due to fetal hypoxia and [[metabolic acidosis]] occurring during labor or the antepartum period. The primary aim of intrapartum fetal surveillance is the timely detection of this state to prevent severe adverse perinatal outcomes, such as neonatal encephalopathy and long-term neurological sequelae.

## Pathophysiology

The cascade of fetal distress often stems from inadequate oxygen exchange. Chronic or acute conditions can trigger a vicious cycle detrimental to fetal well-being:
*   Placental insufficiency leads to [[oligohydramnios]].
*   Decreased [[amniotic fluid]] increases the risk of umbilical cord compression.
*   This triggers fetal hypoxia, causing an increased vagal response.
*   Vagal stimulation leads to increased fetal intestinal peristalsis and relaxation of the anal sphincter, resulting in the passage of meconium into the liquor amnii.
*   Severe hypoxia can induce gasping fetal breaths, carrying a high risk of [[meconium aspiration syndrome]].

> [!warning] Diagram Alert
> Flowchart detailing the cascade of events from uteroplacental insufficiency and fetal hypoxia to metabolic acidosis, neonatal encephalopathy, and long term sequelae

## Clinical Evidences and Diagnosis

### 1. Meconium-Stained Liquor
The presence of meconium in the amniotic fluid is a potential sign of fetal hypoxia. While thin meconium with a reassuring fetal heart rate pattern can be managed expectantly, the combination of thick meconium and a non-reassuring fetal heart rate pattern necessitates urgent intervention.

### 2. Electronic Fetal Monitoring (EFM)
Electronic Fetal Monitoring via cardiotocography tracks the fetal heart rate (FHR) alongside uterine contractions. Patterns highly suggestive of fetal hypoxia include:
*   Persistent fetal bradycardia or fetal tachycardia.
*   Decreased or absent baseline FHR variability.
*   Recurrent late decelerations or severe variable decelerations (dropping to <70 bpm).

### 3. Three-Tiered FHR Interpretation System
The National Institute of Child Health and Human Development (NICHD) and ACOG define FHR tracings in three categories:

| Category | Classification | Clinical Description & Criteria |
| :--- | :--- | :--- |
| **Category I** | **Reassuring** | Normal baseline rate and variability. Indicates a normal fetus tolerating labor well without fetal acidemia. |
| **Category II** | **Indeterminate** | Tracings not categorized as Category I or III. Requires continuous surveillance and clinical re-evaluation. |
| **Category III** | **Abnormal (Non-reassuring)** | Absent baseline FHR variability **AND** any of the following: recurrent late decelerations, recurrent variable decelerations, or [[bradycardia]]. Also includes a sinusoidal heart rate pattern. |

### 4. Fetal Scalp Blood Sampling
When Cardiotocography is abnormal, biochemical assessment via [[Intrapartum Fetal Evaluation#Fetal Scalp Blood Sampling|fetal scalp blood sampling]] helps directly measure fetal hypoxia and metabolic acidosis. Blood is collected using a capillary tube through an illuminated plastic cone inserted against the fetal scalp. 

| Fetal Scalp Blood pH | Clinical Status | Recommended Action |
| :--- | :--- | :--- |
| **> 7.25** | Normal | Reassuring; continue labor. |
| **7.20 – 7.25** | Pre-acidosis | Repeat the test in 30 minutes. |
| **< 7.20** | Acidosis | Immediate delivery indicated. |

*(Note: Normal mean values for umbilical artery blood gas at birth are pH 7.27, PCO2 50, HCO3 23, and Base Excess -3.6).*

## Management: In Utero Resuscitation

The fundamental goal of management is to correct the underlying problem and rapidly improve fetal oxygenation. 

*Easy mnemonic to remember immediate steps for non-surgical resuscitation:* **POSH**
*   **P**osition: Institute lateral maternal positioning (typically left lateral). This relieves aortocaval compression caused by the gravid uterus, thereby increasing venous return, [[cardiac output]], and uterine blood flow.
*   **O**xytocin Off: Immediately stop [[oxytocics]] to halt uterine contractions and relieve fetal stress. 
*   **S**upplemental Oxygen: Administer oxygen via a face mask at 8–10 L/min to treat maternal and fetal hypoxemia.
*   **H**ydration: Administer rapid intravenous fluid expansion (crystalloids) to resolve maternal hypotension and improve tissue perfusion.

### Adjunctive Interventions
*   **[[Oligohydramnios#Amnioinfusion|Amnioinfusion]]**: Instillation of normal saline into the amniotic cavity to increase fluid volume. This is primarily indicated to relieve umbilical cord compression (treating recurrent variable decelerations) and to wash out or dilute thick meconium. 
*   **Fetal scalp stimulation test**: Used to assess fetal reserve and signs of [[acidosis]] when CTG abnormalities are noted.

### Operative Intervention
If non-surgical resuscitative measures fail to convert a Category III tracing into a reassuring status, urgent delivery is indicated:
*   **Instrumental vaginal delivery**: Using obstetric forceps or [[vacuum extraction]] if the cervix is fully dilated, the fetal head is engaged, and the maternal pelvis is adequate.
*   **Emergency cesarean section**: Indicated if vaginal delivery is not imminent or conditions for instrumental delivery are not met.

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
