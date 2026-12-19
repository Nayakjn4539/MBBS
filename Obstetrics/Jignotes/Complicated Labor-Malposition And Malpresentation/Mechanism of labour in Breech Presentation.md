---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 179
---

# Mechanism of labour in Breech Presentation

### Basics of [[Breech Presentation]]
A breech presentation is a type of longitudinal lie where the podalic pole (buttocks or lower extremities) occupies the lower uterine pole and presents at the pelvic brim. It occurs in approximately 3% of all deliveries at term. 

*   **Denominator:** The arbitrary bony fixed point on the presenting part used to determine position is the sacrum.
*   **Presenting Part:** The buttocks, feet, or knees, depending on the specific type of breech.

> [!warning] Diagram Alert
> illustration showing the different varieties of breech presentations including complete, frank, and footling attitudes

### Types of Breech Presentation
The specific type of breech is determined by the fetal attitude (the relationship of the fetal head and limbs to the fetal body).

| Type of Breech | Fetal Attitude | Presenting Part |
| :--- | :--- | :--- |
| **Complete Breech** | Flexed hips and flexed knees. | Buttocks |
| **Frank Breech** (most common) | Flexed hips and extended knees. | Buttocks |
| **Footling Breech** | Extended hips and extended knees. | Feet or Knees |
*(Data compiled from,)*

### Positions in Breech Presentation
The sacrum interacts with various quadrants of the [[maternal pelvis]] to create four primary positions,:
1.  **Left sacro-anterior (LSA):** The sacrum is directed towards the left iliopubic eminence. This is the most common position.
2.  **Right sacro-anterior (RSA):** The sacrum is directed towards the right iliopubic eminence.
3.  **Right sacro-posterior (RSP):** The sacrum is directed towards the right sacroiliac joint.
4.  **Left sacro-posterior (LSP):** The sacrum is directed towards the left sacroiliac joint.

### Core Principles of the Mechanism of Labor
The mechanism of labor in a breech presentation progresses through three distinct phases: delivery of the buttocks, delivery of the shoulders, and delivery of the after-coming head.

A fundamental physiological difference in the breech mechanism compared to a vertex presentation is how the head negotiates the birth canal:
*   In a vertex delivery, the baby's head is born by **extension**.
*   In a breech delivery, the baby's head is born by **flexion**. 

> **Mnemonic to remember the sequence of breech delivery:**
> **BASH** 
> **B**uttocks $\rightarrow$ **A**rms $\rightarrow$ **S**houlders $\rightarrow$ **H**ead

### Stages of Assisted Breech Delivery
Since spontaneous expulsion of the entire fetus is rare and carries risks, an assisted breech delivery is usually employed by a skilled obstetrician. 

**1. Delivery of the Buttocks and Legs**
*   The baby is allowed to deliver spontaneously up to the umbilicus.
*   A liberal [[episiotomy]] (usually mediolateral) is performed when the breech is distending or climbing the [[perineum]]. 
*   If the legs are extended (as in a frank breech), they are delivered by abduction at the fetal knee.
*   The baby's trunk is wrapped in a sterile towel to prevent slipping and to facilitate manipulation.

**2. Delivery of the Arms and Shoulders**
*   An assistant places a hand over the uterine fundus to exert steady pressure during uterine contractions; this prevents the dangerous extension of the fetal arms.
*   The arms are delivered one after the other once the axilla becomes visible. 
*   If the arms are flexed, they are delivered by hooking down each fetal elbow with a finger.
*   If the arms are extended above the head, specialized rotational maneuvers, such as Løvset's maneuver, are utilized.

**3. Delivery of the After-coming Head**
This is the most crucial stage. The time interval from the delivery of the umbilicus to the delivery of the fetal mouth should optimally be 5 to 10 minutes. The head must be delivered slowly (over approximately 1 minute) to prevent intracranial hemorrhage caused by sudden decompression.

### Techniques for Delivering the After-coming Head

#### Burns-Marshall Method
1. The baby is allowed to hang by its own weight.
2. An assistant applies suprapubic pressure downwards and backwards to promote flexion of the fetal head.
3. Once the nape of the neck is visible under the pubic arch, the baby is grasped by the ankles (with a finger in between them).
4. Maintaining steady traction, the fetal trunk is swung in a wide arc upward and forward over the mother's abdomen.
5. The forehead, nose, mouth, and chin are born successively over the stretched perineum. 

#### Mauriceau-Smellie-Veit Technique
*   Also known as the **malar flexion and shoulder traction method**.
*   This technique uses the operator's fingers placed on the fetal maxilla (malar bones) to maintain cervical flexion, while the other hand rests over the fetal shoulders to apply downward traction.

#### Forceps Delivery
*   Obstetric forceps (specifically Piper's forceps) are the technique of choice to protect the fetal head from sudden compression and decompression forces.
*   Forceps assist in maintaining crucial head flexion, which reduces the presenting cranial diameter and aids descent.

### Management of Complicated Breech Delivery

#### Arrest of the Breech
*   **At the outlet:** Most commonly caused by a large baby with extended legs, weak contractions, or a rigid perineum. Managed by a liberal episiotomy and groin traction, though [[cesarean section]] is the method of choice if there is feto-pelvic disproportion.

#### Arrest of the After-coming Head
*   **At the brim:** Caused by a deflexed head, contracted pelvis, or [[hydrocephalus]]. Managed by malar flexion and shoulder traction combined with suprapubic pressure. In cases of hydrocephalus, decompression of the head (e.g., cephalocentesis or [[craniotomy]]) may be required.
*   **Entrapment behind an incompletely dilated cervix:** An aggressive pull on the trunk can cause the head to deflex and become trapped. If the baby is living, the cervix is pushed up while applying the shoe-horn method. If required, a Duhrssen's incision can be made at the 2 and 10 O'clock positions on the cervix. Alternatively, the Zavanelli maneuver (pushing the fetus back into the uterus followed by emergency cesarean) can be employed.

#### Occipitoposterior Position of the Head
*   Occasionally, the fetal head rotates posteriorly during a spontaneous breech delivery. 
*   The fetal trunk and head must be rotated anteriorly. 
*   In premature infants, if the head remains posterior, it may be delivered face-to-pubis using the reversed malar flexion technique (Prague maneuver) or forceps.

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
