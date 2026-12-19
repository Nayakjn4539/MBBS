---
status: pending
tags: []
subject: Obstetrics
topic: Special Topics In Obstetrics
up: 287
---

# Intrapartum Fetal Evaluation

The primary aim of intrapartum fetal surveillance is to prevent adverse perinatal outcomes arising from fetal metabolic acidosis related to labor, and to prevent long-term neurological sequelae such as hypoxic brain injury. Monitoring the fetal heart rate is an integral part of assessing the fetal response to the stress of uterine contractions. 

### Methods of Fetal Monitoring
Fetal well-being during labor is continually assessed using a combination of clinical and electronic methods.

#### 1. Intermittent Auscultation (IA)
This is a standard clinical method for low-risk pregnancies.
*   **Instruments used:** Pinard fetoscope, Stethoscope, or Handheld Doppler device.
*   **Protocol for Low-Risk Pregnancies:** 
    *   **First stage of labor:** Fetal heart rate should be checked after a contraction every 30 minutes.
    *   **Second stage of labor:** Monitoring should be done every 15 minutes.
*   **Protocol for High-Risk Pregnancies:** 
    *   **First stage of labor:** Auscultation at least every 15 minutes.
    *   **Second stage of labor:** Auscultation at least every 5 minutes.

#### 2. Electronic Fetal Monitoring (EFM) / Cardiotocography (CTG)
Electronic Fetal Monitoring is indicated for continuous surveillance, specifically in high-risk cases. It provides a graphical record of the fetal heart rate alongside uterine contractions.
*   **Admission Test:** Upon admission to the labor room, all pregnancies are monitored by electronic fetal monitoring for 20 minutes. Based on this initial trace, a decision is made regarding the necessity for continuous monitoring throughout labor.
*   **Advantages over clinical monitoring:** 
    *   Accurate tracking of uterine contractions.
    *   Early detection of fetal hypoxia.
    *   Provides an important medicolegal record.

> [!warning] Diagram Alert
> Normal cardiotocography trace showing fetal heart rate baseline, variability, and concurrent uterine contractions

### Categorization of Fetal Heart Rate Tracings
Based on the NICHD workshop guidelines, fetal heart rate patterns during labor are classified into three categories to guide clinical management:

| Category | Description | Clinical Significance |
| :--- | :--- | :--- |
| **Category I** | Normal baseline rate (110-160 bpm), moderate baseline variability, absent late or variable decelerations. Early decelerations and accelerations may be present or absent. | Reassuring. Indicates normal fetal acid-base status. |
| **Category II** | Indeterminate tracings. Includes all patterns not classified as Category I or III (e.g., minimal variability, absent accelerations after stimulation, recurrent variable decelerations with minimal/moderate variability). | Requires continued surveillance, evaluation, and intrauterine resuscitative measures. |
| **Category III** | Abnormal tracings. Either absent baseline variability with recurrent late decelerations, recurrent variable decelerations, bradycardia; or a sinusoidal pattern. | Non-reassuring. Predictive of abnormal fetal acid-base status and necessitates prompt resolution or immediate delivery. |

### Adjunct Fetal Assessment Techniques

#### Fetal Scalp Blood Sampling
When Cardiotocography reveals indeterminate or abnormal tracings, a biochemical assessment of fetal hypoxia can be performed.
*   **Procedure:** The mother is placed in the left lateral position. An illuminated plastic cone is inserted through the dilated cervix against the fetal head. An incision of 2 mm depth is made, and about 100 µL of blood is collected using a capillary tube for pH and PCO2 estimation.
*   **Contraindications:**
    *   When spontaneous delivery is imminent or delivery is urgently indicated.
    *   Maternal infections with a high risk of vertical transmission, such as [[HIV  AIDS|HIV infection]], [[Hepatitis B]], or active [[genital herpes]].
    *   Fetal bleeding disorders.

**Interpretation of Fetal Scalp Blood pH**
| Scalp Blood pH | Clinical Status | Recommended Action |
| :--- | :--- | :--- |
| **> 7.25** | Normal | Reassuring; continue monitoring |
| **7.20 - 7.25** | Pre-acidosis | Repeat sampling in 30 minutes |
| **< 7.20** | Acidosis | Immediate delivery |

#### Fetal Scalp Stimulation Test
This test is utilized to determine fetal reserve and signs of [[acidosis]]. Stimulating the fetal scalp via digital vaginal examination should induce heart rate accelerations; the presence of accelerations reliably excludes fetal acidosis.

#### Evaluation of Amniotic Fluid
*   **Meconium-Stained Liquor:** Presence of meconium in the [[amniotic fluid]] is a potential sign of fetal hypoxia. Hypoxia stimulates a vagal response, leading to increased peristaltic activity and relaxation of the fetal anal sphincter, passing meconium. 
*   **Vicious Cycle:** Placental insufficiency $\rightarrow$ [[oligohydramnios]] $\rightarrow$ cord compression $\rightarrow$ hypoxia $\rightarrow$ thick meconium $\rightarrow$ gasping breath $\rightarrow$ [[meconium aspiration syndrome]].
*   Meconium staining coupled with a non-reassuring fetal heart rate pattern necessitates urgent intervention.

### Management of Nonreassuring Fetal Status (Fetal Distress)
When fetal distress is identified (Category II or III tracings), immediate non-surgical interventions, often termed "intrauterine resuscitation", must be executed to improve fetal oxygenation:

1.  **Maternal Repositioning:** Turn the mother to the left lateral decubitus position. This avoids compression of the vena cava and aorta by the gravid uterus, increasing venous return and uteroplacental perfusion.
2.  **Administer Oxygen:** Provide oxygen by face mask or nasal prongs (8–10 L/min) to increase maternal and fetal oxygenation.
3.  **Decrease Uterine Activity:** Stop [[oxytocin]] infusion immediately to prevent uterine hyperstimulation.
4.  **Administer IV Fluids:** Expand maternal intravascular volume by administering a rapid intravenous infusion of crystalloids.
5.  **Relieve Cord Compression:** In cases of severe variable decelerations due to oligohydramnios or cord compression, perform an [[Oligohydramnios#Amnioinfusion|amnioinfusion]]. 
6.  **Delivery:** If the tracing remains Category III despite resuscitative measures, prepare for immediate operative intervention ([[cesarean section]] or instrumental vaginal delivery).

> **Mnemonic for Intrauterine Resuscitation: POISON**
> **P** - **P**osition change (Left lateral)
> **O** - **O**xytocin off
> **I** - **I**V fluids (hydration)
> **S** - **S**terile vaginal exam (to rule out cord prolapse or assess progress)
> **O** - **O**xygen administration
> **N** - **N**otify physician / Prepare for delivery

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
