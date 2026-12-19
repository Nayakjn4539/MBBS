---
status: pending
tags: []
subject: Physiology
topic: Artificial Ventilation And Cardiopulmonary Resuscitation
up: 594
---

# Artificial Respiration

### General Principles of Artificial Respiration

Artificial respiration is the process of manually or mechanically assisting or stimulating respiration when it has abruptly ceased. 

*   **Primary Goal:** To restore the oxygen supply to vital organs within 2 to 3 minutes, preventing irreversible brain damage and death.
*   **Suitability:** It is highly effective and sufficient if the patient's [[heart]] functions and circulatory dynamics remain normal.

### Cardiopulmonary Resuscitation (CPR)

[[Cardiopulmonary resuscitation]] (CPR) is an emergency, life-saving intervention administered when a patient suffers a cardiorespiratory arrest.

#### Objectives of CPR
1.  **Ventilation:** Provide adequate pulmonary ventilation to maintain the partial pressure of oxygen in the arterial blood.
2.  **Circulation:** Initiate and facilitate the mechanical pumping of the heart to maintain effective circulation.

#### Indications for CPR
CPR is indicated in various emergencies leading to sudden cessation of cardiac and ventilatory functions, including:
*   Primary cardiac arrhythmias and [[Myocardial Infarction)|myocardial infarction]]
*   Electric shock and [[poisoning]]
*   [[Drowning]] and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]
*   Anaphylactic shock and head injury
*   Cardiac tamponade, acute [[Hemodynamic Pulmonary Edema|pulmonary edema]], and airway obstruction

*Mnemonic:* **A HAMPED** heart needs CPR: **A**rrhythmias, **H**ead injury, **A**naphylaxis, **M**yocardial infarction, **P**oisoning, **E**lectric shock, **D**rowning. 

### Steps of CPR

#### 1. Initial Evaluation and Basic Life Support
*   **Assessment:** Check the patient's state of consciousness, respiratory movements, skin color, and arterial pulses.
*   **Airway Clearance:** If the arrest is due to foreign body impaction, execute the Heimlich maneuver to dislodge the object. 
*   **Positioning:** Place the patient supine on a firm, flat surface.
*   **Opening the Airway:** Perform the head tilt-chin lift maneuver by pressing backward on the forehead and lifting the chin; this lifts the [[tongue]] away from the spine, ensuring a patent airway.

#### 2. External Cardiac Massage
*   **Pulse Check:** Palpate the carotid pulse for at least 10 seconds to avoid missing a slow or weak heartbeat.
*   **Hand Placement:** Position the heel of the hand about 3 cm above the xiphoid process on the sternum.
*   **Compression Mechanics:** Compress straight down towards the spine by 4-5 cm.
*   **Rate and Ratio:** Maintain a compression rate of 80-100 per minute, coordinating with ventilation at a compression-ventilation ratio of 5:1.

> [!warning] Diagram Alert
> Hand placement on the sternum and posture of the rescuer during external cardiac massage

#### 3. Advanced Life Support
*   **Defibrillation:** Delivers a strong electrical current to the ventricle to convert ventricular fibrillation into a normal rhythm.
*   **Pharmacotherapy:** Intravenous adrenaline and [[sodium bicarbonate]] (1 mEq/kg every 10 minutes) are given to treat [[hyperkalemia]] and [[acidosis]]. 
*   **Airway Management:** [[Endotracheal intubation]] accompanied by 100% [[oxygen therapy]] (basic life support must not be paused for more than 30 seconds to accomplish this).
*   **Cardiac pacemakers:** Utilized for cases of refractory bradyarrhythmias or persistent asystole.

#### 4. Post-Resuscitation Care
*   Once hemodynamics stabilize, care shifts to treating the underlying disease.
*   Induction of [[hypothermia]] is often utilized to lower metabolic demands and combat [[cerebral edema]] resulting from hypoxic encephalopathy.

---

### Methods of Artificial Respiration

Artificial respiration techniques can be broadly divided into manual and mechanical methods. 

#### Manual Methods

| Method | Technique Description | Key Indications / Notes |
| :--- | :--- | :--- |
| **Mouth to mouth breathing** | Supine position; airway cleared, neck extended, and nostrils pinched. Blow air into the mouth at twice the normal tidal volume, repeating 12-15 times per minute. | Standard method for adults; highly effective for rapid lung inflation. |
| **Mouth to nose respiration** | Similar to mouth-to-mouth, but the patient's mouth is held closed and the rescuer breathes into the nostrils. | Preferred technique for infants and children. |
| **Schafer’s method** | Prone position with head turned to one side. Rescuer presses on the loin for 2-3 seconds (expiration) and releases (inspiration). | Alternative when mouth-to-mouth is contraindicated (e.g., severe facial trauma). |
| **Holger-Nielson method** | Back pressure-arm lift method: Prone position, arms folded under the head. Rescuer compresses the mid-axillary back (expiration), then lifts the patient's arms until resistance is felt to expand the thorax (inspiration). Cycle repeated 10-12 times per min. | Specially indicated in drowning cases where water/secretions must drain from the respiratory tract. |

> [!warning] Diagram Alert
> Sequences of the Holger-Nielson method demonstrating the arm lift for inspiration and back pressure for expiration

#### Mechanical Methods

| Method | Mechanism of Action |
| :--- | :--- |
| **Drinker’s method** (Tank respirator) | The patient is placed inside an airtight metal container with only the head outside. Intermittent negative pressure is generated inside the container, expanding the chest and drawing air into the lungs. |
| **Positive pressure breathing** (Resuscitator) | Uses a mask or endotracheal tube connected to an oxygen or air tank. Intermittent positive pressure forces air into the lungs. Expiration occurs via passive elastic recoil of the thoracic cage. |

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
