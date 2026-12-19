---
status: pending
tags: []
subject: Obstetrics
topic: Induction Of Labor
up: 254
---

# Surgical Methods of Induction of Labour

Surgical methods of induction of labor involve mechanical or operative interventions to initiate uterine contractions and facilitate cervical dilatation. These methods are typically utilized when the cervix is favorable (ripe) or in combination with medical methods like oxytocin infusion.

#### 1. Stripping of Membranes (Sweeping of the Membranes)
This is a simple, frequently used outpatient surgical procedure to promote the onset of labor.

*   **Mechanism of Action:** Digital separation of the chorioamniotic membrane from the wall of the lower uterine segment stimulates the local synthesis and release of endogenous [[prostaglandins]] (like PGE2 and PGF2α) from the decidua and amnion.
*   **Procedure:** During a vaginal examination, the clinician's gloved finger is introduced through the internal cervical os and swept in a 360-degree circular motion to detach the fetal membranes from the lower uterine segment.
*   **Contraindications:** It should **not** be performed in patients with a previous lower segment cesarean section (LSCS), [[placenta previa]], or unexplained [[antepartum hemorrhage]].

#### 2. Amniotomy (Artificial Rupture of Membranes - ARM / Low Rupture of Membranes - LRM)
Amniotomy is the most common surgical method for induction of labor and augmentation of labor. It involves the deliberate artificial rupturing of the fetal membranes to release [[amniotic fluid]].

**Prerequisites for Amniotomy**
Before performing an amniotomy, the following conditions must be met:
*   The cervical canal must be at least one finger dilated and partially effaced.
*   The fetal head (vertex) should preferably be engaged and fixed in the pelvis.
*   A firm decision must have been made to deliver the fetus within 12 to 24 hours.

**Mnemonic for Amniotomy Prerequisites: "HEAD"**
*   **H** - **H**ead engaged and fixed in the pelvis
*   **E** - **E**ffaced and dilated cervix (at least one finger)
*   **A** - **A**bsence of placenta previa or [[Indeterminate Bleeding and Vasa Previa#Vasa Previa|vasa previa]]
*   **D** - **D**ecision to deliver within 12–24 hours

**Procedure of Amniotomy**
1.  **Patient Positioning:** The patient is placed in the lithotomy position.
2.  **Asepsis:** Complete surgical aseptic precautions are maintained.
3.  **Head Stabilization:** The fetal head must be stabilized using the abdominal hand by an assistant to prevent upward displacement and minimize the risk of umbilical cord prolapse.
4.  **Vaginal Examination:** The index and middle fingers of the clinician's gloved right hand (smeared with antiseptic) are introduced into the [[vagina]].
5.  **Membrane Sweeping:** The index finger passes through the cervical canal beyond the internal os. The fetal membranes are swept free from the lower uterine segment as far as the fingers can reach.
6.  **Membrane Rupture:** An amniotic hook or a Kocher's forceps is guided along the palmar surface of the examining fingers to hook and selectively rupture the forewaters. 
7.  **Assessment:** The escaping liquor is observed for meconium staining or blood.
8.  **Re-evaluation:** An internal vaginal examination is mandatorily repeated *immediately after* the procedure to rule out an occult cord prolapse or overt cord prolapse.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step procedure of Artificial Rupture of Membranes (ARM) along with proper patient positioning and manual stabilization of the fetal head

**Advantages and Special Benefits of Amniotomy**
*   **Shortens Labor:** Significantly reduces the overall duration of labor.
*   **Direct Observation:** Allows direct visualization of the amniotic fluid to detect meconium stained liquor or bleeding, aiding in the early diagnosis of fetal distress.
*   **Access for Internal Monitoring:** Opens access to the uterine cavity for the application of a fetal scalp electrode (for continuous electronic fetal heart rate monitoring), [[Intrapartum Fetal Evaluation#Fetal Scalp Blood Sampling|fetal scalp blood sampling]] (for pH/biochemical assessment), and insertion of an intrauterine pressure catheter (IUPC).
*   **Synergy with Medical Induction:** If amniotomy fails to initiate effective labor within 4 hours, it can be easily and highly effectively supplemented with an oxytocin infusion.

**Complications and Hazards of Amniotomy**
*   **Cord Accidents:** Risk of umbilical cord prolapse (especially if the fetal head is mobile or unengaged).
*   **Infection:** Increased risk of chorioamnionitis and subsequent neonatal infection if the interval between membrane rupture and delivery is prolonged.
*   **Fetal Injury:** Accidental scratching or injury to the fetal scalp or presenting part by the amniotic hook.
*   **Bleeding:** Potential for severe fetal bleeding if an unrecognized vasa previa is torn, or maternal bleeding from sudden decompression leading to placental abruption.

#### 3. Mechanical Methods of Cervical Ripening and Induction
Often grouped under surgical/mechanical approaches, these methods mechanically dilate the cervix without the use of pharmacological agents. They are particularly useful when medical induction is contraindicated.
*   **Transcervical balloon catheter:** A Foley catheter is passed through the cervical canal into the extra-amniotic space and inflated with sterile saline. The mechanical pressure on the internal os and lower segment promotes localized prostaglandin release and cervical ripening.
*   **Osmotic dilators:** Includes natural dilators like the Laminaria tent or synthetic hydrogel tents. They are inserted into the cervical canal where they absorb moisture, slowly expanding and gradually dilating the cervix over 12–24 hours.

### Summary Table: Amniotomy (LRM) vs Oxytocin Infusion 

| Feature | Amniotomy (Low Rupture of Membranes) | Oxytocin Infusion |
| :--- | :--- | :--- |
| **Primary Prerequisites** | Cervix must be at least one finger dilated; Head preferably engaged. | Can be employed irrespective of the state of the cervix and the station of the head (though more effective with a ripe cervix). |
| **Major Exclusive Indications** | Hydramnios, Severe [[pre-eclampsia]]/[[eclampsia]]. | Intrauterine death (IUD), Antepartum hemorrhage (APH). |
| **Special Benefits** | Allows observation of liquor for meconium/blood; permits internal fetal monitoring. | Can be repeated at intervals; dosage can be precisely titrated. |
| **Reversibility** | Irreversible (once membranes are ruptured, delivery is mandatory). | High reversibility of decision (infusion can be stopped immediately). |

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
