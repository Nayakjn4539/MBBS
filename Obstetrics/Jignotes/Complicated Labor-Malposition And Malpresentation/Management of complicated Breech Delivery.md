---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 183
---

# Management of complicated Breech Delivery

### Complicated Breech Delivery: Diagnosis and Management 

The management of a complicated [[breech presentation]] during advanced labor requires prompt decision-making, high clinical skill, and often emergency surgical intervention. If a woman presents in advanced labor and the breech is not visible at the perineum, a [[cesarean section]] is often the most ideal and safest mode of delivery. Simulated training using mannequins and a model pelvis is highly recommended to improve the performance of obstetric maneuvers.

---

### Delay in Descent of the Breech

The fetal breech may be arrested at different levels of the [[maternal pelvis]]: at the brim, in the pelvic cavity, or at the pelvic outlet.

#### Arrest at the Pelvic Outlet
The failure of the breech to descend through the pelvic outlet is one of the most common complications. 

**Causes of Outlet Arrest**
You can remember the main causes using the mnemonic **CORE**:
*   **C**ontractions: Weak uterine contractions.
*   **O**utlet: Outlet contraction (narrow pelvic outlet).
*   **R**igid perineum: Lack of yielding of the perineal tissues.
*   **E**xtended legs: A large-sized baby presenting with extended legs (this is the most common cause).

**Management Protocol**
| Clinical Scenario | Management Approach |
| :--- | :--- |
| **Presence of outlet contraction or macrosomia (big baby)** | Cesarean section is the absolute method of choice, even at this advanced stage of labor. |
| **Absence of feto-pelvic disproportion and normal outlet** | Perform a liberal [[episiotomy]]. Apply fundal pressure combined with groin traction (using the index finger in one or both groin folds). *Note: Groin traction carries a risk of femur fracture and is generally not advocated in modern obstetrics*. |

---

### Entrapment of the Aftercoming Head

The delivery of the aftercoming head is the most crucial and dangerous phase of a vaginal breech delivery. Delay or entrapment can lead to severe fetal asphyxia and requires immediate intervention.

**Causes of Entrapment**
*   Hasty delivery of the fetal trunk before the cervix is fully dilated.
*   Footling presentation slipping through an incompletely dilated cervix.
*   Delivery of a macerated baby.

**Management of Entrapment**
1.  **For a Living Fetus:**
    *   **Cervical displacement:** Push the cervix up manually while simultaneously applying downward traction on the fetal trunk.
    *   **Shoe-horn method:** Apply the malar flexion and shoulder traction maneuver to facilitate descent.
    *   **Surgical intervention:** If manual displacement fails, a Duhrssen’s incision can be made at the 2 o'clock and 10 o'clock positions on the cervix to relieve the constriction.
2.  **For a Dead Fetus:**
    *   If the baby is confirmed dead, a [[craniotomy]] (perforation of the fetal head) is the safest procedure to decompress the head and allow vaginal extraction. Watchful expectancy hoping for the cervix to dilate further is contraindicated.

> [!warning] Diagram Alert
> Algorithm flowchart showing the step-by-step management of an entrapped aftercoming head in a living versus a dead fetus, including the locations of Duhrssen's incisions.

---

### Occipitoposterior Position of the Aftercoming Head

Usually, the fetal back rotates anteriorly during a spontaneous breech delivery. However, malrotation can result in an occipitoposterior position of the head.

**Management of Malrotation**
*   **Manual Rotation:** The obstetrician must grasp the fetal trunk and head (using hands positioned as in the malar flexion and shoulder traction maneuver) and rotate them manually to bring the occiput anteriorly.
*   **Face-to-Pubis Delivery:** In the case of a premature baby, the head might be delivered in the face-to-pubis position. This is accomplished using the reversed malar flexion and shoulder traction (also known as the Prague method) or by applying obstetric forceps to the aftercoming head.

---

### Breech Presentation Complicated by Fetal Hydrocephalus

A breech presentation combined with fetal [[hydrocephalus]] presents a unique challenge due to the massive enlargement of the fetal head.

**Management Strategies**
*   **Preferred Route:** A cesarean section is the preferred and safest method of delivery in modern obstetrics for a hydrocephalic fetus. 
*   **Decompression Methods (Cephalocentesis):** If vaginal delivery is attempted or necessary, the enlarged head must be decompressed to allow passage through the birth canal. 
    *   *Transabdominal Decompression:* A wide-bore needle is guided via ultrasound through the maternal abdomen into the fetal ventricles.
    *   *Pervaginal Decompression:* The arrested head can be decompressed by perforating the suboccipital region using a large needle or sharp scissors. The anterior vaginal wall must be protected by the operator's fingers during this procedure.
*   **Destructive Operations:** If the fetus is dead, a craniotomy of the aftercoming head is indicated to evacuate the [[cerebrospinal fluid]] and brain matter, collapsing the skull for extraction. 

---

### Total Breech Extraction

Breech extraction involves the obstetrician manually extracting the entire body of the fetus from the uterine cavity. Due to the high risk of maternal and fetal trauma, it is rarely performed in contemporary obstetrics.

**Indications for Breech Extraction:**
*   Delivery of a retained second twin following an internal podalic version.
*   Emergency delivery due to cord prolapse complicating a breech presentation.
*   Arrest of a breech with extended legs in the pelvic cavity or at the outlet, provided all prerequisites for safe extraction are met.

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
