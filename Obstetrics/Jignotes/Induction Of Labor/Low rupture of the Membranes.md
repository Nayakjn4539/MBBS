---
status: pending
tags: []
subject: Obstetrics
topic: Induction Of Labor
up: 255
---

# Low rupture of the Membranes

### Low rupture of the membranes (LRM) / Amniotomy

Low rupture of the membranes (LRM), commonly referred to as Amniotomy or Artificial rupture of the membranes (ARM), is a widely practiced surgical method for the induction or augmentation of labor. It involves the deliberate artificial tearing of the fetal membranes (amnion and chorion) below the fetal presenting part directly over the internal cervical os to drain a portion of the [[amniotic fluid]]. 

#### Mechanism of Action
The exact initiation of labor following LRM is mediated by several physiological changes:
1. **Release of Mediators:** The stretching and tearing of the fetal membranes cause the local release of endogenous [[prostaglandins]] (such as Prostaglandin F2α) and phospholipase A2, which stimulate myometrial contractions.
2. **Mechanical Pressure:** The escape of amniotic fluid reduces the total volume of liquor, causing uterine decompression. This allows the fetal presenting part to descend and apply direct hydrostatic and mechanical pressure onto the lower uterine segment and cervix, promoting further dilation and effacement.

#### Prerequisites and Contraindications

| Parameter | Clinical Conditions |
| :--- | :--- |
| **Prerequisites** | • The cervical canal must be favorable and at least one finger dilated. <br> • The fetal head should preferably be engaged. <br> • Must only be done when the decision to deliver within 12–24 hours has been firmly made. |
| **Contraindications** | • Unengaged fetal head or unstable lie due to the high risk of cord prolapse. <br> • [[Indeterminate Bleeding and Vasa Previa#Vasa Previa\|Vasa previa]], which risks fatal fetal exsanguination. <br> • Chronic hydramnios or [[Polyhydramnios]] (sudden uterine decompression may precipitate placental abruption or cord prolapse; a controlled ARM using a needle puncture is indicated instead). <br> • Active maternal [[HIV  AIDS\|HIV infection]] or active [[genital herpes]] (to prevent vertical transmission). |

#### Advantages & Special Benefits
Compared to medical induction alone, LRM offers several unique diagnostic and therapeutic advantages:
* **Direct Observation:** Allows immediate visualization of the amniotic fluid to detect meconium staining or blood.
* **Access for Monitoring:** Opens the uterine cavity to allow the placement of a fetal scalp electrode (for continuous electronic fetal monitoring) and an intrauterine pressure catheter.
* **Fetal Assessment:** Grants access for [[Intrapartum Fetal Evaluation#Fetal Scalp Blood Sampling|fetal scalp blood sampling]] to assess fetal pH/lactate if fetal distress is suspected.
* **Duration:** Significantly reduces the overall duration of labor.

#### Step-by-Step Procedure
> [!warning] Diagram Alert
> flowchart showing the step-by-step procedure of low rupture of the membranes using an amnion hook

1. **Preparation:** Ensure the patient's bladder is empty and place her in the lithotomy position or dorsal position.
2. **Fetal Head Stabilization:** An assistant or the clinician's abdominal hand must stabilize and firmly push the fetal head downward into the pelvis to minimize the space for cord prolapse.
3. **Asepsis:** Complete surgical asepsis is mandatory to prevent ascending infections.
4. **Digital Examination:** Introduce the index and middle fingers of the gloved hand (smeared with an antiseptic) into the vagina, passing the index finger through the cervical canal and beyond the internal os.
5. **Membrane Sweeping:** Sweep the fetal membranes free from the lower uterine segment as far as the fingers can reach.
6. **Rupture:** Guide an amnion hook or Kocher's forceps along the palmar surface of the examining fingers to hook and tear the bulging forewaters. 
7. **Monitoring:** Escape of amniotic fluid should be controlled by the clinician's palm. Check the fetal heart rate immediately before and after the procedure to quickly detect any decelerations indicating cord compression or prolapse.

#### Complications
Although generally safe, LRM carries significant risks if precautions are not strictly followed. 

*Mnemonic to remember the complications of LRM/Amniotomy:* **"PANIC"**
* **P** - Prolapse of cord (Occult or overt, especially if the head is high/unengaged).
* **A** - Abruption of placenta (Due to sudden decompression of a highly distended uterus).
* **N** - Neonatal infection / Chorioamnionitis (Risk increases significantly if labor fails to start within 24 hours of rupture).
* **I** - Injury to fetus (Minor lacerations to the fetal scalp or bleeding from disrupted fetal vessels).
* **C** - Compression of cord (Loss of the protective amniotic fluid cushion can lead to variable fetal heart rate decelerations).
* *Rarely:* [[Amniotic fluid embolism]].

#### Post-Procedure Management
The effectiveness of LRM heavily depends on the favorability of the cervix and the station of the presenting part. If the procedure fails to successfully initiate strong, regular uterine contractions within 4 hours, it must be supplemented with an oxytocin infusion to augment labor and avoid prolonged rupture of membranes.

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
