---
status: pending
tags: []
subject: Obstetrics
topic: Operative Obstetrics
up: 271
---

# Vacuum Extraction

### Vacuum Extraction (Ventouse Delivery)

Vacuum extraction, also known as ventouse delivery, is an instrumental procedure in Operative Obstetrics designed to assist in the vaginal delivery of a fetus by applying a vacuum device to the fetal scalp. The pulling force generated creates traction to augment maternal expulsive efforts and facilitates the delivery of the fetal cranium.

#### Components of the Vacuum Device
Modern vacuum extractors generally consist of three main components:
*   **Suction Cup**: Can be rigid (metal or hard plastic, e.g., Malmström device) or soft (silastic/pliable bell-shaped). Rigid posterior cups have a flatter profile, which is advantageous for placement in an occipitoposterior position.
*   **Vacuum Generator**: A hand-pump or mechanical suction machine.
*   **Traction Tubing Device**: Connects the cup to the vacuum source and incorporates a traction handle.

#### Prerequisites for Application 
Before attempting a vacuum extraction, specific criteria must be met to ensure maternal and fetal safety. 
*Mnemonic to remember prerequisites and steps: **A to J***
*   **A** – **A**nesthesia (adequate pain relief) and **A**sepsis.
*   **B** – **B**ladder emptied (to prevent lower urinary tract injury).
*   **C** – **C**ervix completely dilated and effaced; membranes ruptured.
*   **D** – **D**etermine exact fetal position, station, and attitude. Head must be engaged (ideally at or below the ischial spines).
*   **E** – **E**quipment checked to ensure adequate suction.
*   **F** – **F**lexion point identified for proper cup placement.
*   **G** – **G**entle traction applied synchronously with contractions.
*   **H** – **H**alt the procedure if there is no progress.
*   **I** – **I**ncision ([[episiotomy]]) performed if perineal resistance is encountered.
*   **J** – **J**aw visible; remove the vacuum cup when the fetal jaw is reachable.

#### Contraindications
The use of a vacuum extractor is absolutely or relatively contraindicated in the following scenarios:
*   Malpresentations (e.g., [[breech presentation]], [[face presentation]], [[brow presentation]]).
*   [[Cephalopelvic disproportion]] (CPD).
*   Fetal bleeding disorders (e.g., [[hemophilia]], alloimmune thrombocytopenia).
*   Maternal HIV infection (due to increased risk of vertical transmission from fetal scalp abrasions).
*   Extreme fetal prematurity (due to high susceptibility to intracranial hemorrhage).

#### Procedure and Technique
1. **Preparation**: Place the patient in the lithotomy position. Clean and drape the perineum under strict aseptic precautions. Ensure the maternal bladder is empty.
2. **Cup Placement**: The center of the vacuum cup must be placed over the flexion point on the fetal head. 
   *   *Location of Flexion Point*: Situated over the sagittal suture, approximately 3 cm anterior to the posterior fontanel and 6 cm posterior to the anterior fontanel. Proper placement here maximizes traction force, promotes fetal head flexion, and minimizes cup detachment.
3. **Applying Vacuum**: The negative pressure is raised rapidly to **0.8 kg/cm²**. This creates an artificial caput succedaneum called a chignon, which allows the cup to firmly adhere to the fetal scalp.
4. **Traction**:
   *   Traction must be applied at a right angle to the cup surface.
   *   It must be synchronized with uterine contractions and maternal bearing-down efforts.
   *   The operator uses one hand to pull along the pelvic axis, while the fingers of the other hand are placed against the cup and fetal scalp to monitor the angle of traction, head descent, and to prevent the cup from slipping.
   *   Traction is released or minimized between contractions.
5. **Completion**: The cup is released and removed once the fetal jaw is reachable, and the head is delivered using a modified Ritgen maneuver. 

> [!warning] Diagram Alert
> Illustration showing the correct placement of the vacuum cup at the flexion point on the fetal head, detailing the distances from the anterior and posterior fontanelles.

#### Criteria for Abandoning the Procedure
A vacuum extraction should be considered a "trial" and must be immediately abandoned if:
*   There is no progressive descent of the fetal head with each traction attempt.
*   The cup dislodges (pops off) more than 3 times during traction.
*   The procedure exceeds the safe time limit (typically 15-20 minutes of total application time). 
*Note: In cases of failure, the delivery is typically completed via emergency [[cesarean section]].*

#### Advantages of Vacuum over Forceps
*   Requires less space in the maternal pelvis (no blades occupying the vaginal walls).
*   Promotes **autorotation** of the fetal head, making it highly useful in unrotated or malrotated positions like deep transverse arrest (if the pelvis is adequate).
*   Associated with significantly less maternal soft tissue trauma (fewer [[perineal tears]] and vaginal lacerations).

#### Complications

| Maternal Complications | Fetal/Neonatal Complications |
| :--- | :--- |
| **Soft tissue injuries:** Lacerations to the cervix, vagina, vulva, and paraurethral tissues. | **Most Common:** Retinal hemorrhage and [[neonatal jaundice]] (due to resorption of scalp hematomas). |
| **Cervical tear:** Including rare annular detachment of the cervix. | **Scalp Injuries:** Scalp lacerations, bruising, and the obligatory chignon (usually resolves spontaneously in days). |
| **Hemorrhage:** Traumatic postpartum hemorrhage (though generally less severe than with forceps). | **Extracranial/Intracranial Bleeding:** Cephalhematoma, subgaleal hemorrhage (can be life-threatening), and intracranial hemorrhage. |
| **Psychological trauma:** Anxiety or distress following instrumental intervention. | **Nerve/Musculoskeletal Injuries:** [[Shoulder dystocia]], Erb's palsy, injury to 6th and 7th cranial nerves, and clavicular fracture. |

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
