---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 282
---

# Cardiac Arrest 

Cardiac arrest is a critical, life-threatening emergency characterized by the sudden and complete cessation of heart function and all blood flow, leading to total circulatory arrest. It is closely allied with profound circulatory shock and represents the ultimate failure of the cardiovascular system to maintain tissue perfusion. 

### Pathophysiological Mechanisms
The cessation of effective cardiac pumping in cardiac arrest is primarily driven by two major electrophysiological mechanisms:
1. **Ventricular fibrillation**: The most common and serious cardiac arrhythmia where the ventricular muscle fibers contract in a totally irregular, chaotic, and ineffective manner.
2. **Cardiac asystole**: Complete absence of electrical and mechanical activity in the heart (flatline).

> [!warning] Diagram Alert
> electrocardiogram tracings showing the difference between ventricular fibrillation and cardiac asystole

### Etiology and Common Causes
Cardiac arrest can be precipitated by a wide array of cardiovascular, respiratory, and systemic insults. 

| Broad Category | Specific Pathologies & Triggers |
| :--- | :--- |
| **Cardiac Origin** | Myocardial infarction (acute and healed), [[myocarditis]], [[dilated cardiomyopathy]], [[hypertrophic cardiomyopathy]], primary cardiac arrhythmias, cardiac tamponade. |
| **Respiratory/Hypoxic** | [[Drowning]], airway obstruction, acute pulmonary edema, chronic lung disease. |
| **Traumatic/Environmental** | Electric shock, severe accidents, head injury. |
| **Systemic/Iatrogenic** | [[Poisoning]], anaphylactic shock, [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]], profound muscular relaxation during surgery, acute psychological trauma. |

### Clinical Features and Signs
The clinical presentation of cardiac arrest is immediate and catastrophic. Because cerebral blood flow stops entirely, the patient loses consciousness within 4 to 5 seconds. 

*To easily remember the classic signs of cardiac arrest, use the mnemonic **CHAMP**:*
* **C**yanosis (bluish discoloration of the skin due to hypoxia).
* **H**eartbeats completely absent.
* **A**rterial pulsations (large vessels like carotid or femoral) are absent.
* **M**ydriasis (dilated pupils).
* **P**allor and Panting (gasping movements followed by total respiratory arrest).

### Hemodynamic Consequences
During a normal state, the mean arterial pressure (Pa) is vastly higher than the central venous pressure (Pv). At the exact moment of cardiac arrest, blood flow pumped by the heart drops to zero (Qh = 0 L/min). 
* Because of the profound disparity between cardiac output and peripheral flow, the arterial pressure begins to plummet rapidly.
* Concurrently, blood dams up in the venous compartment, causing the central venous pressure to rise rapidly.
* Eventually, pressures everywhere in the circulation equalize at a value known as the mean circulatory filling pressure. 

### Neurological Consequences and Brain Damage
A special challenge during circulatory arrest is preventing irreversible brain damage. 
* **Critical Time Window:** Total circulatory arrest lasting more than 5 to 8 minutes causes permanent brain damage in more than half of patients. Arrests lasting 10 to 15 minutes almost always permanently destroy significant mental capacity. 
* **Role of Intravascular Clotting:** While acute cerebral hypoxia is a major factor, early deterioration of the brain is heavily exacerbated by the formation of blood clots in the cerebral blood vessels during the arrest. 
* **Preventative Mechanisms:** Experimental administration of [[heparin]] or streptokinase (to prevent blood coagulation) prior to arrest has been shown to increase the survivability of brain tissue up to two to four times longer. 

### Management: Cardiopulmonary Resuscitation (CPR)
The primary supportive treatment for cardiac arrest is immediate [[cardiopulmonary resuscitation]] (CPR). The objective is to provide adequate pulmonary ventilation and initiate mechanical pumping of the heart to maintain effective circulation until normal rhythm is restored.

#### 1. Initial Evaluation & Basic Life Support
* **Assessment:** Check consciousness, respiratory movements, skin color, and carotid pulse (palpate for at least 10 seconds to ensure weak pulses are not missed). 
* **Airway Management:** If foreign body impaction is present, the Heimlich maneuver is performed to dislodge the obstruction. 100% oxygen must be administered, and [[endotracheal intubation]] should be carried out without delaying basic life support for more than 30 seconds.
* **External Cardiac Massage:** If the pulse is absent, compressions are initiated. The sternum is compressed 4-5 cm straight down at a rate of 80-100 compressions per minute. *Note: Specific classic protocols cite a compression-ventilation ratio of 5:1 for coordinated rescue efforts*.

#### 2. Advanced Life Support
* **Defibrillation:** If the arrest is due to ventricular fibrillation, the heart must be shocked to restore a normal rhythm. A strong high-voltage electrical current is applied for a fraction of a second, which throws all ventricular muscle into refractoriness simultaneously. After 3 to 5 seconds of quiescence, the sinoatrial node usually resumes pacemaker activity. Biphasic waveforms are preferred as they reduce the energy needed and decrease burn risks.
* **Pharmacotherapy:** 
  * **Adrenaline ([[epinephrine]]):** Administered intravenously to support coronary and cerebral perfusion.
  * **[[Sodium bicarbonate]]:** Given (e.g., 1 mEq/kg IV every 10 minutes) to correct severe [[metabolic acidosis]] or [[hyperkalemia]] resulting from tissue ischemia.
* **Artificial Pacemakers:** Indicated for pacing the heart early during resuscitation if the arrest is driven by persistent cardiac asystole or refractory bradyarrhythmias.

> [!warning] Diagram Alert
> management algorithm for cardiac arrest and cardiopulmonary resuscitation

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
