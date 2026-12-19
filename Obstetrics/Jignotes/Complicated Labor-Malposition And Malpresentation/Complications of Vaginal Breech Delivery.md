---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 181
---

# Complications of Vaginal Breech Delivery

Vaginal delivery in a [[breech presentation]] poses significant risks to both the mother and the fetus due to the abnormal mechanism of labor and the frequent need for obstetrical maneuvers to assist the birth. The complications are broadly classified into maternal and fetal/neonatal complications.

#### **1. Fetal and Neonatal Complications**
The vast majority of complications in vaginal breech delivery affect the fetus. These can occur due to the mechanics of the delivery, the risk of asphyxia, or direct trauma during manipulative maneuvers.

*   **Birth Asphyxia and Hypoxia**
    *   **Umbilical cord prolapse**: The irregular shape of the breech (especially in footling breech and complete breech presentations) does not occlude the pelvic inlet effectively, leading to a much higher incidence of cord prolapse when the membranes rupture.
    *   **Cord compression**: During the delivery of the aftercoming head, the umbilical cord is invariably compressed between the hard fetal skull and the maternal bony pelvis, compromising fetal oxygenation.
    *   **Delay in delivery**: Any delay in the delivery of the aftercoming head beyond 5 to 10 minutes can lead to severe fetal hypoxia and asphyxia.
    *   **[[Premature Rupture of Membranes#Premature Rupture of Membranes|Premature rupture of membranes]]**: Associated with an increased risk of [[oligohydramnios]] and subsequent cord compression.

*   **Intracranial Hemorrhage**
    *   Unlike cephalic presentations where the head molds gradually over hours, the aftercoming head in a breech delivery passes through the pelvis rapidly.
    *   This rapid compression and decompression of the fetal skull can cause tears in the tentorium cerebelli and the great vein of Galen, resulting in fatal intracranial hemorrhage.

*   **Birth Trauma (Skeletal and Soft Tissue Injuries)**
    *   **Fractures**: 
        *   Fracture of the femur can occur during the extraction of extended legs.
        *   Fracture of the humerus or fracture of the clavicle may occur during the delivery of extended arms (e.g., using Løvset's maneuver).
    *   **Muscle Injuries**: 
        *   Sternocleidomastoid hematoma can occur due to excessive traction on the neck, subsequently leading to [[torticollis]] (wry neck).
    *   **Visceral Injuries**: 
        *   Improper handling of the fetal abdomen (grasping the soft parts instead of the bony pelvis) can cause crushing injuries, leading to the rupture of the liver, [[spleen]], or [[Adrenal Glands - Anatomy and Physiology|adrenal glands]].
    *   **Oropharyngeal Trauma**: 
        *   The obstetrician's fingers placed in the fetal mouth for flexion of the head (during the Mauriceau-Smellie-Veit maneuver) can cause trauma to the [[pharynx]], soft palate, or jaw.
    *   **Genital Trauma**: Severe bruising and edema of the scrotum or labia are common but usually resolve spontaneously.

*   **Neurological Injuries**
    *   **Spinal Cord Injuries**: Excessive traction or extreme hyperextension of the fetal neck (stargazer posture) can lead to atlantoaxial dislocation, fracture of the odontoid process, or complete transection of the spinal cord, causing instantaneous death due to medullary compression.
    *   **Brachial plexus injury**: Lateral traction on the fetal neck during the delivery of the shoulders can cause stretch injuries to the brachial plexus, leading to Erb's palsy (C5-C6 nerve roots) or Klumpke's palsy (C8-T1 nerve roots).

#### **2. Maternal Complications**
Maternal complications are largely iatrogenic or related to the need for rapid operative interventions and manipulations.

*   **Trauma to the Birth Canal**
    *   Manipulative procedures (like breech extraction) and the rapid delivery of the fetal head through an incompletely dilated cervix can cause extensive lacerations of the cervix, [[vagina]], and [[perineum]].
    *   Extension of the [[episiotomy]] into a third-degree or fourth-degree perineal tear may occur.
    *   Increased risk of [[uterine rupture]], especially if manipulative procedures (like internal podalic version) are attempted in a thin lower uterine segment or an improperly relaxed uterus.

*   **[[Postpartum Hemorrhage]] (PPH)**
    *   **Traumatic PPH**: Secondary to deep lacerations of the genital tract.
    *   **Atonic PPH**: Prolonged labor, uterine overdistension, or the use of deep anesthesia (halogenated agents) for uterine relaxation can lead to uterine atony.

*   **Puerperal Sepsis**
    *   Increased risk of puerperal infection due to premature rupture of membranes, frequent vaginal examinations, tissue trauma, and extensive intrauterine obstetrical manipulations.

*   **Increased Operative Interference**
    *   Higher rates of instrumental delivery (e.g., application of Piper's forceps for the aftercoming head).
    *   Increased likelihood of emergency [[cesarean section]] if the breech is arrested at the brim or cavity, or if fetal distress occurs.

---
> [!warning] Diagram Alert
> Flowchart summarizing the cascade of complications in vaginal breech delivery, divided into Maternal (Trauma, PPH, Infection) and Fetal (Asphyxia, Hemorrhage, Trauma, Nerve Injury)

### **Mnemonic for Fetal Complications of Breech Delivery**
To remember the major fetal complications, use the mnemonic **"CHHART"**:
*   **C** - **C**ord prolapse / **C**ompression
*   **H** - **H**emorrhage (Intracranial due to rapid decompression)
*   **H** - **H**ypoxia / Asphyxia
*   **A** - **A**bdominal organ injury (Liver, spleen, adrenal rupture)
*   **R** - **R**upture of spine / Spinal cord transection (atlantoaxial dislocation)
*   **T** - **T**rauma to bones (Femur, humerus, clavicle) & Nerves (Brachial plexus)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
