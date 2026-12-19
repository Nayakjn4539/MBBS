---
status: pending
tags: []
subject: Physiology
topic: Artificial Ventilation And Cardiopulmonary Resuscitation
up: 595
---

# Cardiopulmonary Resuscitation

### Definition and Objectives of CPR

Cardiopulmonary resuscitation (CPR) is the immediate, specific, and supportive life-saving treatment administered to patients who have experienced sudden cardiorespiratory arrest. The procedure requires a well-trained team to restore spontaneous ventilation and circulation.

**Primary Objectives:**
1. Provide adequate pulmonary ventilation to maintain the partial pressure of oxygen in the arterial blood.
2. Initiate and facilitate artificial pumping of the heart to maintain effective blood circulation.

### Features and Signs of Cardiac Arrest
The sudden cessation of heart functions typically results from cardiac asystole or ventricular fibrillation. Clinical signs identifying [[cardiac arrest]] include:
* Absence of heartbeats and pulsation of large arteries
* Pallor and cyanosis
* Gasping movements followed by total arrest of respiration
* Dilated pupils 

---

### Indications for CPR
CPR is indicated in any condition leading to sudden cardiorespiratory arrest. 

| Category | Specific Conditions |
| :--- | :--- |
| **Cardiac Pathologies** | Primary [[cardiac arrhythmias]], acute and healed [[Myocardial Infarction)\|myocardial infarction]], [[myocarditis]], cardiomyopathy (dilated and hypertrophied), cardiac tamponade, cardiac surgery. |
| **Respiratory/Pulmonary** | Airway obstruction, [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]], acute [[Hemodynamic Pulmonary Edema\|pulmonary edema]], [[drowning]], chronic lung disease (rare). |
| **Trauma & Environmental** | Electric shock, [[poisoning]], acute psychological trauma, head injury, general accidents. |
| **Iatrogenic / Medical** | Muscular relaxation during surgery, anaphylactic shock. |

---

### Stages of Cardiopulmonary Resuscitation

The execution of CPR is strictly divided into three sequential steps:

#### 1. Initial Evaluation and Basic Life Support (BLS)
Unless an adequate airway and ventilation are achieved, attempts to restore circulation are futile.

*   **Initial Evaluation:** Assess the state of consciousness, respiratory movements, skin color, and arterial pulses. If the arrest is due to foreign body impaction in the respiratory tract, immediately perform the Heimlich maneuver to dislodge it.
*   **Basic Life Support Procedure:**
    1. **Assess responsiveness:** Gently shake the patient.
    2. **Positioning:** Place the patient on a firm, flat surface. 
    3. **Clear airway:** Open the mouth and remove any vomitus, blood, mucus, or debris.
    4. **Extend the neck:** Perform the **head tilt-chin lift maneuver**. Place the palm of one hand on the patient's forehead to tilt the head backward, and use the other hand under the chin to lift it. This raises the tongue away from the spine and opens the airway.
    5. **Ventilate the lungs:** 
        *   *Mouth-to-mouth respiration* (preferred in adults): Pinch the patient's nostrils, take a deep breath, and forcefully exhale into the patient's mouth. Look for chest expansion and abdominal distension. Repeat at a rate of **10–15 breaths per minute**.
        *   *Mouth-to-nose respiration:* Preferred for infants and children.
        *   *Holger-Nielson method (back pressure-arm lift):* Used mainly when facial/oral injuries are present or in specific drowning scenarios. The patient is placed prone, arms abducted and elbows flexed. The rescuer lifts the patient's arms until resistance is felt (causing inspiration), then drops them and presses on the mid-axillary back (causing expiration). Repeat 10–12 times per minute.
    6. **Palpate pulse:** Check the carotid pulse for at least 10 seconds to ensure weak or slow pulses are not missed.
    7. **External cardiac massage (Chest Compressions):** If the carotid pulse is absent, place a hard board under the patient. Position the heel of the hand roughly 3 cm above the xiphoid process (slightly to the left), with shoulders vertically above the chest. Compress the sternum straight down by **4–5 cm**. 
        *   **Compression rate:** 80–100 compressions per minute.
        *   **Ratio:** The compression-to-ventilation ratio is **5:1** (Note: adhere strictly to these textbook parameters during your exams).

> **Mnemonic for BLS Steps:** **A P C E M P C**  
> **A**lways **P**osition **C**arefully, **E**xtend **N**eck, **M**ake **P**roper **C**ompressions!  
> *(**A**ssess, **P**osition, **C**lear mouth, **E**xtend neck, **M**outh-to-mouth, **P**ulse check, **C**ompressions)*

> [!warning] Diagram Alert
> Illustration showing the head tilt-chin lift maneuver and proper hand placement 3 cm above the xiphoid process for external cardiac massage

#### 2. Advanced Life Support (ALS)
Once basic life support is established, advanced interventions are required to restore spontaneous cardiac rhythm. 
*   **Defibrillation:** The most common mechanism of cardiac arrest is ventricular fibrillation, where uncoordinated contractions prevent effective pumping. A strong electrical current (e.g., 1000 volts via a DC defibrillator) applied for a few thousandths of a second depolarizes all myocardial cells simultaneously, converting the fibrillation into a flutter or normal sinus rhythm.
*   **Pharmacological Support:** 
    *   Intravenous adrenaline (epinephrine).
    *   [[Sodium bicarbonate]] (1 mEq/kg IV every 10 minutes) to treat cardiac arrest triggered by [[hyperkalemia]] or [[metabolic acidosis]].
*   **Advanced Airway Management:** Administration of 100% oxygen and [[endotracheal intubation]] performed by a qualified professional. *Crucial:* BLS must not be interrupted for more than 30 seconds to achieve intubation.
*   **Pacemakers:** Temporary cardiac pacing is instituted early during resuscitation for patients suffering from refractory bradyarrhythmias or persistent cardiac asystole.

#### 3. Post-Resuscitation Care
If spontaneous ventilation and circulation are successfully restored, the patient enters the post-resuscitation phase.
*   **Treat the underlying cause:** Identify and manage the primary disease that triggered the cardiorespiratory arrest.
*   **Neurological management:** Prolonged cardiac arrest frequently leads to hypoxic encephalopathy and [[cerebral edema]].
*   **Therapeutic hypothermia:** Induction of hypothermia is increasingly practiced to reduce cerebral metabolic demands and minimize cerebral edema after an ischemic event.

*Note: Persistent deep unconsciousness, absent spontaneous respiration, lack of reflex responses, and fixed/dilated pupils generally suggest irreversible cerebral death, at which point resuscitative efforts are rendered unproductive.*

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
