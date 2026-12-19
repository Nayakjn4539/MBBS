---
status: pending
tags: []
subject: Obstetrics
topic: Prolonged Labor, Obstructed Labor, Dystocia Caused By Fetal Anomalies
up: 193
---

# Fetal Anomalies Causing Dystocia

Dystocia (abnormal or difficult labor) can be caused by abnormalities in the "passenger" (fetus), which includes malposition, malpresentation, excessive fetal size, or congenital [[Obstetric Specimens#Fetal Malformations|fetal malformations]]. Gross structural abnormalities can cause mechanical obstruction in the birth canal, leading to [[prolonged labor]], [[obstructed labor]], or [[uterine rupture]] if not managed appropriately. 

#### Hydrocephalus
[[Hydrocephalus]] is characterized by the excessive accumulation of [[cerebrospinal fluid]] in the ventricles of the brain, causing massive enlargement of the fetal head. 

*   **Diagnosis:**
    *   **Clinical:** Abdominal palpation reveals a large, broad, and firm mass above the symphysis pubis (in cephalic presentation) or at the fundus (in breech presentation).
    *   **Imaging:** [[Ultrasonography]] confirms the diagnosis (lateral ventricles are dilated, biparietal diameter > 10 cm, head circumference > 36 cm). 
    *   Associated signs may include "setting sun eyes" and cleft lip.
*   **Mechanism of Dystocia:** The pathologically enlarged head cannot engage or pass through the maternal pelvis, resulting in absolute [[cephalopelvic disproportion]].
*   **Management:**
    *   **[[Cesarean section]]:** The ideal and safest mode of delivery in modern obstetrics. 
    *   **Cephalocentesis:** Decompression of the fetal head by aspirating the excess fluid using a wide-bore needle. This can be done transabdominally or transvaginally (once the cervix is 3-4 cm dilated). 
    *   **[[Craniotomy]]:** Performed on the aftercoming head in a [[breech presentation]] if the fetus is dead or has lethal anomalies.

#### Anencephaly and Neural Tube Defects (NTDs)
[[Anencephaly]] is the absence of the cranial vault and cerebral hemispheres. It accounts for the majority of [[neural tube defects]] alongside spina bifida.

*   **Diagnosis:** Elevated maternal serum [[Alpha Fetoprotein|alpha-fetoprotein]] and amniotic fluid acetylcholinesterase. Ultrasonography shows the absence of the calvarium. It is frequently associated with [[polyhydramnios]].
*   **Mechanism of Dystocia:** 
    *   Because the cranial vault is absent, the face often presents.
    *   The small, malformed head descends rapidly but fails to adequately dilate the cervix. When the normal-sized or broad shoulders reach the incompletely dilated cervix, [[shoulder dystocia]] occurs.
*   **Management:** Usually delivered vaginally. If severe shoulder impaction occurs with a dead fetus, destructive procedures such as [[cleidotomy]] (fracturing the clavicles) may be required.

#### Fetal Abdominal Enlargement
Pathological distension of the fetal abdomen can prevent the descent and delivery of the fetal trunk.

*   **Causes:** 
    *   Fetal ascites (often secondary to hydrops fetalis)
    *   Distended bladder (due to posterior urethral valves)
    *   Polycystic kidneys
    *   Severe hepatic or splenic enlargement.
*   **Mechanism of Dystocia:** The fetal head (or breech) is delivered, but the disproportionately large abdomen arrests further descent.
*   **Management:** 
    *   Intrauterine paracentesis or [[thoracocentesis]] under ultrasound guidance to drain the fluid prior to delivery. 
    *   Cesarean section is performed if the underlying cause necessitates it or if decompression is not feasible.

#### Fetal Neck and Sacral Tumors
Large localized fetal masses can alter fetal posture and mechanically obstruct the birth canal. 

*   **Causes:** Congenital goiter, cystic hygroma, and sacrococcygeal teratoma.
*   **Mechanism of Dystocia:** 
    *   **Neck tumors:** Cause extreme deflexion (extension) of the fetal head, converting a vertex presentation into a [[face presentation]] or [[brow presentation]].
    *   **Sacral tumors:** Obstruct the descent and delivery of the fetal pelvis in a breech presentation.
*   **Management:** Cesarean section is the delivery method of choice to avoid trauma to the tumor and prevent obstructed labor. Large anterior neck masses may require an ex-utero intrapartum treatment (EXIT) procedure to secure the fetal airway before the umbilical cord is clamped.

#### Conjoined Twins (Monsters)
[[Conjoined twins]] result from the incomplete division of a monozygotic embryonic disc.

*   **Diagnosis:** Careful antenatal ultrasonography mapping the shared organs and connection sites (e.g., thoracopagus, craniopagus).
*   **Mechanism of Dystocia:** The joined fetal bodies become inextricably impacted in the maternal pelvis, making vaginal delivery impossible without causing massive maternal trauma.
*   **Management:** Planned, elective Cesarean section is mandatory.

#### Fetal Macrosomia (Big Baby)
Fetal macrosomia is generally defined as an estimated fetal weight greater than 4000 g or 4500 g, often seen in pregnancies complicated by gestational diabetes mellitus or post-term gestation.

*   **Mechanism of Dystocia:** Leads to relative cephalopelvic disproportion, secondary arrest of cervical dilatation, and a high risk of shoulder dystocia due to an increased bisacromial diameter.
*   **Management:** 
    *   Trial of labor with careful [[partograph]] monitoring. 
    *   Avoid mid-pelvic instrumental delivery. 
    *   Elective Cesarean section if absolute disproportion is suspected or if the estimated weight is >4500 g in a diabetic mother.

> [!warning] Diagram Alert
> Flowchart illustrating the decision-making process for managing obstructed labor caused by different fetal anomalies

### Summary of Fetal Anomalies Causing Dystocia

| Fetal Anomaly | Primary Presentation / Dystocia Mechanism | Preferred Management |
| :--- | :--- | :--- |
| **Hydrocephalus** | Absolute CPD; enlarged head fails to engage | Cesarean section, Cephalocentesis |
| **Anencephaly** | Face presentation; poor cervical dilatation leading to shoulder dystocia | Vaginal delivery; cleidotomy if impacted |
| **Fetal ascites** | Head delivers but trunk is arrested | Intrauterine paracentesis, Cesarean section |
| **Cystic hygroma / Goiter** | Neck extension causing brow/face presentation | Cesarean section, EXIT procedure |
| **Sacrococcygeal teratoma** | Arrest of descent in breech presentation | Cesarean section |
| **Conjoined twins** | Impaction of dual bodies in the pelvis | Elective Cesarean section |

### Mnemonic for Fetal Causes of Dystocia
To remember the major fetal anomalies and passenger-related factors causing dystocia, use the mnemonic **HEADS**:
*   **H**ydrocephalus
*   **E**nlarged abdomen (Ascites / Kidneys)
*   **A**nencephaly
*   **D**ouble monsters (Conjoined twins)
*   **S**ize / Swellings (Fetal macrosomia, Sacrococcygeal teratoma, Cystic hygroma)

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
