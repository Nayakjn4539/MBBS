---
status: pending
tags: []
subject: Obstetrics
topic: Abnormal Uterine Action
up: 173
---

# Incoordinate Uterine Action

Incoordinate uterine action is a severe form of dysfunctional labor characterized by abnormal, hypertonic uterine contractions that fail to effectively dilate the cervix or facilitate the descent of the [[Human Chorionic Gonadotropin|fetus]]. 

#### **Pathophysiology and Characteristics**
In normal labor, contractions are characterized by fundal dominance with synchronized relaxation. In incoordinate uterine action, this physiological pattern is completely lost. The hallmark features include:
*   **Loss of fundal dominance**: The pacemakers located in the uterine cornua do not work in a synchronized rhythm.
*   **Reversed polarity**: The lower uterine segment exhibits stronger contractions than the fundus.
*   **Hypertonicity**: There is inadequate relaxation of the myometrium between uterine contractions.
*   **Elevated basal tone**: The resting uterine tonus is abnormally raised above the critical level of 20 mm Hg.

> [!warning] Diagram Alert
> normal uterine contractions showing peak pressure and contraction interval versus hypertonic contractions with prolonged duration and increased frequency on a cardiotocograph

#### **Clinical Types of Hypertonic Uterine Dysfunction**
Incoordinate uterine action often manifests in several specific clinical entities:
1.  **Spastic lower segment**: The lower segment of the [[uterus]] remains hypertonic and contracts more powerfully than the upper segment.
2.  **Constriction ring**: A localized ring of spastic myometrium that grips the fetus tightly.
3.  **Generalized tonic uterine contraction**: A persistent, tetanic spasm of the entire uterus.
4.  **[[Cervical dystocia]]**: Failure of the cervix to dilate despite the presence of contractions.

#### **Clinical Features and Diagnosis**
The diagnosis of a spastic lower segment and incoordinate uterine action is primarily clinical, supported by distinct maternal and fetal signs:

**Maternal Signs:**
*   **Unrelenting pain**: The patient is typically in extreme agony with unbearable pain referred to the back. Because the basal tone remains high, pain is present *before, during, and after* the actual contractions.
*   **Premature bearing down**: The patient exhibits premature attempts to push.
*   **Metabolic compromise**: Rapid onset of maternal dehydration and [[Metabolic Acidosis|ketoacidosis]].
*   **Abdominal Palpation**: The uterus is markedly tender. Even gentle manipulation excites hardening of the uterus and provokes sharp pain. The high tone makes the palpation of fetal parts extremely difficult.
*   **Bowel and Bladder changes**: A distended [[urinary bladder]], retention of urine, and visible distension of the stomach and bowels are frequently noted.

**Vaginal Examination Findings:**
*   The cervix hangs loosely like a curtain, feels thick and edematous, and is not well-applied to the presenting part.
*   There is inappropriate or arrested cervical dilatation.
*   Absence of fetal membranes (often ruptured prematurely).
*   Presence of meconium-stained liquor amnii.

#### **Complications**
*   **Fetal Compromise**: The sustained elevation of uterine tonus restricts placental perfusion, leading to early fetal hypoxia and fetal distress. Electronic fetal monitoring often demonstrates reduced baseline variability and late decelerations.
*   **Maternal Morbidity**: Extreme exhaustion, severe ketoacidosis, and a high likelihood of operative interventions.

#### **Management**
The management is centered on relieving maternal distress, improving uteroplacental blood flow, and ensuring safe delivery. 

*Mnemonic for Management Steps: **H.A.L.T.***
*   **H — Hydration**: Correct maternal dehydration and ketoacidosis with aggressive intravenous fluids.
*   **A — Analgesia**: Provide profound pain relief. Epidural analgesia is highly effective in relieving pain, reducing anxiety, and occasionally improving the coordination of uterine contractions.
*   **L — Left lateral position**: Nurse the patient in the left lateral decubitus position to maximize uteroplacental perfusion and alleviate fetal hypoxia. 
*   **T — Terminate/Tocolysis**: Immediately stop the infusion of any exogenous [[oxytocics]] (like [[oxytocin]] or [[prostaglandins]]) if they are being administered, as they cause uterine hyperstimulation. 

**Definitive Delivery:**
If the conservative measures fail to correct the abnormal contraction pattern, or if there is any evidence of fetal distress or underlying [[cephalopelvic disproportion]], immediate delivery via [[cesarean section]] is mandatory.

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
