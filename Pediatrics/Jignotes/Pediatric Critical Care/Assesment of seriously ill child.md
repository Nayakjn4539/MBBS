---
status: pending
tags: []
subject: Pediatrics
topic: Pediatric Critical Care
up: 558
---

# Assesment of seriously ill child

### Initial Evaluation
The initial assessment of a seriously ill child begins with a rapid, hands-off evaluation (often referred to as the Pediatric Assessment Triangle) to identify immediate life-threatening conditions.

*   **Appearance:** Assess muscle tone and responsiveness.
*   **Breathing:** Check for increased respiratory efforts, irregular breathing, or gasping.
*   **Circulation:** Observe skin color for pallor, cyanosis, or visible bleeding.

*If the child is unresponsive to verbal and physical stimuli, has abnormal respiration (gasping or apnea), and has absent central pulses, initiate [[Cardiopulmonary Resuscitation]] (CPR) immediately.*

---

### Primary Assessment: The ABCDE Approach
Once immediate life-threatening events are ruled out or managed, proceed with the systematic primary assessment.

#### A: Airway Assessment
Categorize the child's airway as **clear**, **maintainable**, or **not maintainable**.
*   **Positioning:** Place the child in a neutral position (infants) or sniffing position (older children) using a head-tilt chin-lift maneuver. Use a jaw thrust without tilting if cervical spine trauma is suspected.
*   **Interventions:** Remove secretions using a Yankauer sucker and extract visible foreign bodies manually using Magill forceps (avoid blind finger-sweeps).
*   **Adjuncts:** Utilize an oropharyngeal airway or nasopharyngeal airway if necessary (avoid nasopharyngeal airways in suspected basal skull fractures). Consider a Laryngeal Mask Airway or endotracheal intubation for severe compromise.

#### B: Breathing Assessment
Evaluate the adequacy of ventilation and oxygenation.
*   **Clinical Signs:** Assess respiratory rate and effort. Look for signs of severe respiratory distress such as nasal flaring, subcostal/intercostal/suprasternal recessions, head bobbing, and tracheal tug.
*   **Auscultation:** Listen for abnormal breath sounds.
    *   *Stridor:* Indicates upper airway obstruction (e.g., [[croup]], epiglottitis).
    *   *Wheeze:* Indicates lower airway obstruction (e.g., [[asthma]], [[bronchiolitis]]).
    *   *Grunting:* Suggests significant respiratory distress and alveolar collapse in infants.
*   **Monitoring & Therapy:** Attach a pulse oximeter. Administer high-flow oxygen (15 L/min) via a face mask with a non-rebreathing reservoir bag.

#### C: Circulation Assessment
Evaluate cardiovascular status and end-organ perfusion. 
*   **Clinical Signs:** Assess skin color and temperature, heart rate, and heart rhythm. Tachycardia is an early sign of impending circulatory collapse, while bradycardia is a pre-terminal sign.
*   **Pulses:** Palpate central and peripheral pulses for volume and equality.
*   **Microcirculation:** Check Capillary refill time (CRT) by applying pressure to the sternum, forehead, or finger pulp for 5 seconds. Normal CRT is $\le$ 3 seconds; a prolonged CRT indicates poor tissue perfusion.
*   **Blood Pressure:** Monitor manually or by oscillometry. Remember that hypotension is a late, pre-terminal sign of [[shock]]; a normal blood pressure does not rule out circulatory insufficiency.
*   **End-Organ Perfusion:** Assess brain perfusion via mental status and renal perfusion via urine output (normal is >0.5 mL/kg/hr).
*   **Interventions:** Establish vascular access. If venous access is delayed, insert an intraosseous needle. Administer volume resuscitation using isotonic crystalloid solutions (e.g., 0.9% normal saline).

#### D: Disability Assessment
Assess the child's neurological function and brain perfusion.
*   **Consciousness Level:** Use the AVPU scale (Alert, Voice, Pain, Unresponsive) for a rapid check, or the Glasgow Coma Scale (GCS) (modified for children under 2 years) for a detailed assessment. A GCS $\le$ 8 requires intubation and ventilation.
*   **Pupils:** Check size, equality, and reaction to light. Fixed, dilated, or unequal pupils suggest raised intracranial pressure or herniation.
*   **Posture:** Look for abnormal posturing (decorticate or decerebrate).
*   **Metabolic:** Always check [[Blood glucose homeostasis|blood glucose]] levels. Treat [[Hypoglycemia in neonate\|hypoglycemia]] promptly with intravenous dextrose, as it can cause seizures and permanent brain damage.

#### E: Exposure
*   Remove clothing to examine the entire body for skin rashes (e.g., purpuric rash of meningococcal septicemia), hidden injuries, or signs of abuse.
*   Monitor core and peripheral temperatures to evaluate the core-peripheral temperature gradient (>5°C indicates hypoperfusion).
*   Maintain strictly controlled temperature regulation to prevent [[hypothermia]], especially in infants.

---

### Important Clinical Indicators

#### General Danger Signs in Children
The presence of any of these signs necessitates URGENT attention and immediate referral or intervention:
| Category | Clinical Signs |
| :--- | :--- |
| **Neurological** | Seizure activity, lethargy, unconsciousness, decreased activity/drowsiness |
| **Respiratory** | Increased work of breathing, abnormal sound on breathing, apneic episodes, [[Cyanosis in newborn\|cyanosis]] |
| **Circulatory/Renal**| Cold extremities (in the absence of a cold environment), decreased urine output |
| **Gastrointestinal** | Inability to drink or breastfeed, decreased feeding, bilious vomiting, vomits everything |
| **Behavioral** | Excessive, inconsolable cry |

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of the ABCDE pediatric assessment algorithm starting from Hands-off evaluation to specific system assessments.

### Mnemonics for Rapid Recall
**AVPU Scale** (for rapid disability assessment):
*   **A**lert
*   **V**oice (responds to verbal stimuli)
*   **P**ain (responds only to painful stimuli)
*   **U**nresponsive

**4 Hs and 4 Ts** (for reversible causes of cardiorespiratory arrest during assessment):
*   **H**ypoxia, **H**ypovolemia, **H**yper/hypokalemia, **H**ypothermia
*   **T**ension pneumothorax, **T**oxins, **T**amponade (cardiac), **T**hrombosis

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
