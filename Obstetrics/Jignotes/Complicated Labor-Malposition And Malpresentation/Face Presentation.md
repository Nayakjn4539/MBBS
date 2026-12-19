---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 184
---

# Face Presentation

Face presentation is a type of cephalic presentation characterized by extreme extension (deflexion) of the fetal head, causing the face of the fetus to be the leading part in the birth canal. 

### Key Presentation Details
*   **Presenting Part:** Fetal face (bounded by the root of the nose, the cheeks, and the chin).
*   **Denominator:** Mentum (the chin).
*   **Attitude:** Complete extension of the fetal neck and head.
*   **Engaging Diameter:** Submentobregmatic diameter (measuring approximately **9.5 cm**).
*   **Emerging Diameter (at the vulva):** Submentovertical diameter (measuring approximately **11.5 cm**).

---

### Diagnosis

#### 1. Abdominal Examination
*   **Fetal Palpation:** The fetal head is felt as a hard, globular mass that is hyper-extended. A deep groove may be felt between the fetal occiput and the fetal back.
*   **Auscultation:** The fetal heart sounds (FHS) are best heard through the **fetal chest**, as the fetal chest is thrust forward against the maternal abdominal wall due to the extreme extension of the spine.

#### 2. Vaginal Examination
In early labor, diagnosing a face presentation can be difficult because the presenting part is high and the bag of membranes may be sausage-shaped. In late labor, severe facial edema (caput formation) can make the anatomy obscure. 
*   **Palpable Structures:** The examining finger can feel the mouth, nose, malar eminences (cheekbones), supraorbital ridges, and the mentum.
*   **Precautions:** Internal examination must be conducted with extreme gentleness to avoid injury to the eyes of the fetus.

> [!warning] Diagram Alert
> algorithm differentiating face presentation from breech presentation on vaginal examination

#### Differential Diagnosis: Face vs. Breech Presentation
Because severe fetal facial edema can mimic fetal buttocks, it is commonly confused with a [[breech presentation]]. 

*Funny Mnemonic to remember Face Presentation findings on PV:* **MASH**
*   **M**outh and malar eminences form a triangle (not a line)
*   **A**lveolar margins are hard
*   **S**ucking effect on the examining finger
*   **H**ardly any meconium (absence of meconium)

| Clinical Feature | Face Presentation | Breech Presentation |
| :--- | :--- | :--- |
| **Alignment of Landmarks** | Mouth and malar eminences form a triangle. | Anus and ischial tuberosities lie in a straight line. |
| **Orifice Palpation** | Sucking effect is felt when the finger enters the mouth. | Anal sphincter grips the finger; no sucking effect. |
| **Bony Margins** | Hard alveolar margins (gums) are felt inside the mouth. | Only soft tissue is felt inside the anus. |
| **Examining Finger** | No meconium staining. | Thick meconium staining is present on the glove. |

---

### Mechanism of Labor

The mechanism of labor in a face presentation depends heavily on the orientation of the mentum (chin) relative to the [[maternal pelvis]]. 

*   **Mentoanterior position (MA):** The chin is directed towards the maternal pubic symphysis. The head descends, and the chin escapes under the symphysis pubis. In this position, the fetal head is born by **flexion** (as opposed to a normal vertex presentation, where the head is born by extension).
*   **Mentoposterior position (MP):** The chin is directed towards the maternal sacrum.
    *   *If complete anterior rotation occurs:* The mentum rotates fully to become mentoanterior, allowing for a vaginal delivery.
    *   *If no rotation occurs (Persistent Mentoposterior):* The short fetal neck cannot span the long sacral curve, leading to impaction. **Vaginal delivery is impossible** in a persistent mentoposterior position.

---

### Management Protocol

Careful assessment of the maternal pelvis is a routine prerequisite to rule out cephalic-pelvic disproportion (CPD). 

#### 1. Mentoanterior (MA) Position
*   **Expectant Management:** Successful spontaneous vaginal delivery is highly probable. 
*   **Augmentation:** Oxytocin infusion can be used for augmentation *only if* the fetal weight is average and the pelvic configuration is entirely normal.
*   **Operative Vaginal Delivery:** 
    *   **Allowed:** [[Forceps delivery]] can be performed if indicated, provided all standard prerequisites are met.
    *   **Strictly Contraindicated:** [[Vacuum extraction]] (ventouse) must **never** be applied to a fetal face.

#### 2. Mentoposterior (MP) Position
*   **Spontaneous Rotation:** Wait and watch under continuous maternal and fetal monitoring. If the chin spontaneously rotates anteriorly, proceed with normal delivery.
*   **Persistent Mentoposterior:** Immediate [[Cesarean section]] is the definitive treatment and the preferred method of delivery.
*   *Historical Note:* Manual rotation of the chin anteriorly followed by forceps extraction is extremely risky and is rarely performed in modern obstetrics. 

---

### Complications

#### Maternal Risks
*   Prolonged and [[obstructed labor]] (especially in unrecognized mentoposterior positions).
*   Increased likelihood of emergency Cesarean section.
*   Extensive perineal trauma and vaginal lacerations due to the large emerging diameters.
*   [[Postpartum hemorrhage]] (PPH).
*   [[Puerperal sepsis]] from repeated vaginal examinations and prolonged rupture of membranes.

#### Fetal & Neonatal Risks
*   **Facial Trauma:** Severe facial edema, plethoric appearance, and extensive facial bruising.
*   **Iatrogenic Injury:** Damage to the eyes or airway during vaginal examinations or forceps placement.
*   **Airway Compromise:** Laryngeal edema secondary to facial bruising may necessitate neonatal intubation or specialized resuscitation.
*   **Neurological:** Fetal hypoxia and increased perinatal morbidity due to prolonged labor.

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
