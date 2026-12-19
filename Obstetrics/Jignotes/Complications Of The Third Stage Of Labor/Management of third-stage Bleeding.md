---
status: pending
tags: []
subject: Obstetrics
topic: Complications Of The Third Stage Of Labor
up: 200
---

# Management of third-stage Bleeding

### Principles of Management
The management of third-stage bleeding primarily focuses on three core principles:
*   To empty the [[uterus]] of its contents and stimulate effective uterine contractions.
*   To replace lost blood volume and manage the patient for [[hypovolemic shock]] if present.
*   To ensure effective hemostasis in cases of traumatic bleeding.

### Initial Assessment and Resuscitation
Evaluation, resuscitation, and procedures to arrest bleeding must proceed simultaneously. 
*   **Fundal Palpation:** Control the fundus and note the feel of the uterus. 
    *   **Flabby uterus:** Indicates that the bleeding is likely from an atonic uterus.
    *   **Firm and contracted uterus:** Indicates that the bleeding is likely of traumatic origin.
*   **Intravenous Access:** Insert a large-bore intravenous cannula (start two lines if the bleeding is severe).
*   **Fluid Resuscitation:** Start an intravenous infusion of crystalloids (like normal saline or Ringer's lactate) to maintain hydration and restore volume.
*   **Investigations:** Send blood samples for [[hemoglobin]] and hematocrit estimation, [[blood grouping]], and [[Cross Matching and Principles of Blood Transfusion#Cross-Matching|cross-matching]].
*   **Catheterization:** Insert a Foley catheter to keep the [[urinary bladder]] empty (which aids in uterine contraction) and to monitor urine output.
*   **Vitals Monitoring:** Continuously monitor the maternal pulse rate, [[blood pressure]], and respiratory rate.

### Management of Atonic Uterus
If the uterus is found to be flabby, a step-wise approach is initiated to restore uterine tone and arrest bleeding.

#### Step I: Medical Management and Uterine Massage
*   **Uterine massage:** Massage the uterus abdominally to make it hard and to express any accumulated blood clots.
*   **Administer Uterotonics:**
    *   Give injection Methergin (0.2 mg) intravenously.
    *   Start an oxytocin infusion (10 to 20 units dissolved in 500 mL of normal saline) at a rate of 40–60 drops per minute.
*   **Examine the Placenta:** Carefully inspect the expelled placenta and fetal membranes for any missing cotyledons or retained pieces of membranes that might be preventing complete uterine contraction.

#### Step II: Advanced Non-Surgical Measures
If the uterus fails to contract despite medical therapy:
*   Perform bimanual uterine compression or aortic compression.
*   Employ uterine balloon tamponade to apply direct pressure to the bleeding endometrial surface.

#### Step III: Surgical Intervention
If bleeding continues and becomes refractory to the above measures:
*   Apply uterine compression sutures (e.g., B-Lynch suture).
*   Perform systemic pelvic devascularization, such as uterine artery ligation or internal iliac artery ligation.
*   As a last resort and life-saving measure, proceed with obstetric hysterectomy.

### Management of Traumatic Bleeding
If the uterus is firm and well-contracted, the bleeding is likely due to injuries in the birth canal.
*   **Positioning:** Place the patient in the lithotomy position under adequate lighting.
*   **Exposure:** Use two Sims speculums to adequately retract the anterior and posterior vaginal walls.
*   **Inspection:** Apply two sponge holding forceps on the lips of the cervix (about 2 cm apart) and systematically inspect the cervical canal and vaginal fornices for tears.
*   **Repair:** Perform prompt surgical repair and suturing of any [[Cervical and Vaginal Tears#Cervical Tears|cervical tears]] or vaginal lacerations to secure hemostasis.

### Management of Retained Placenta
If bleeding is due to a [[retained placenta]] or morbidly adherent placenta:
*   **Manual removal of placenta:** 
    *   The procedure is performed under general anesthesia or regional anesthesia.
    *   The patient is placed in the lithotomy position.
    *   The umbilical cord is held taut with the left hand.
    *   Under strict aseptic precautions, the right hand (shaped as an accoucheur's hand) is introduced into the uterine cavity by following the stretched cord.
    *   The left hand is placed on the abdomen over the uterine fundus to provide counter-support.
    *   The placental margins are identified, and the placenta is gently sheared off the uterine wall and extracted.

> [!warning] Diagram Alert
> Flowchart illustrating the step-wise management of third-stage bleeding, from initial resuscitation and medical management to advanced surgical interventions based on etiology (atony vs. trauma vs. retained tissue).

### Mnemonic for Management of Postpartum Hemorrhage
A helpful step-wise management algorithm for PPH can be remembered using the mnemonic **HEMOSTASIS**:

| Letter | Action / Step |
| :--- | :--- |
| **H** | **Ask for Help** and place hands on the uterus. |
| **E** | **Establish etiology**, ensure ABCs, and ensure availability of blood and **Ecobolics** (uterotonic drugs). |
| **M** | **Massage** of the uterus. |
| **O** | **Oxytocin infusion** and/or [[prostaglandins]]. |
| **S** | **Shift to theatre** – apply aortic pressure or antishock garment. |
| **T** | **Tamponade balloon** or uterine packing (consider [[tranexamic acid]] 1 gm). |
| **A** | **Apply** uterine compression sutures. |
| **S** | **Systemic pelvic devascularization** – uterine artery ligation or internal iliac artery ligation. |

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
