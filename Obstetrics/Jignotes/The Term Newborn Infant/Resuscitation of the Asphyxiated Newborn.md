---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 224
---

# Resuscitation of the Asphyxiated Newborn

### Definition and Pathophysiology
- **Asphyxia neonatorum**: Defined as the nonestablishment of satisfactory pulmonary respiration at birth.
- **[[Perinatal asphyxia]]**: A condition of impaired blood gas exchange that leads to progressive hypoxemia, [[hypercapnia]], and [[metabolic acidosis]]. 
- **Diagnostic Characteristics**:
  - Profound acidemia (pH < 7.0) on umbilical cord arterial blood sample.
  - Persistence of an [[Apgar score]] of 0–3 for > 5 minutes.
  - Neurological manifestations (e.g., [[Lower Motor Neurons|hypotonia]], [[coma]], [[seizures]]) in the immediate neonatal period.
  - Evidence of multi-organ system dysfunction.

### Clinical Assessment: Apgar Score
The Apgar score is used to assess the clinical state and oxygenation status of the newborn at 1, 5, and 15 minutes after birth.

| Signs | 0 Points | 1 Point | 2 Points |
| :--- | :--- | :--- | :--- |
| **Heart rate** | Absent | < 100 bpm | > 100 bpm |
| **Respiratory effort** | Apneic | Slow, irregular | Good, crying |
| **[[Muscle tone]]** | Flaccid | Flexion of extremities | Active body movements |
| **Reflex irritability** | No response | Grimace | Cough or sneeze |
| **Skin color** | Blue, pale | Body pink, extremities blue | Completely pink |

*Total score = 10. No depression = 7–10; Mild depression = 4–6; Severe depression = 0–3.*

### Categorization and Immediate Management
Infants are assessed immediately after delivery and placed into management categories based on their condition:

#### 1. Babies with No Depression (Apgar 7–10)
- The infant is pink with regular breathing and heart rate > 100 bpm.
- **Management**: 
  - Clear the [[oropharynx]] and [[nasopharynx]] of mucus by suction.
  - Dry the infant and place under a radiant heat source.
  - Reassess at 5 minutes; if normal, hand over to the mother.

#### 2. Babies with Mild to Moderate Depression (Apgar 4–6)
- The infant shows peripheral cyanosis, irregular breathing, and heart rate < 100 bpm.
- **Management**:
  - Place under a radiant heater and dry the baby.
  - Place in a flat or slightly head-down position.
  - Perform immediate suction of the oropharynx and nasopharynx.
  - Provide tactile stimulus by gently rubbing the back and soles.
  - Administer 100% oxygen at 5 L/min by bag and mask ventilation if required.
  - Initiate intermittent positive pressure ventilation (IPPV) if spontaneous respiration does not establish.

#### 3. Babies with Severe Depression (Apgar 0–3)
- These infants are apneic, pale/blue, flaccid, and require prompt, active neonatal resuscitation.

### Steps of Neonatal Resuscitation
The sequence of resuscitation can be remembered with a simple approach: **Clear the airway, stimulate, ventilate, and support circulation.**

#### Step 1: Initial Preparatory Steps
- **Provide Warmth**: Place the infant under a radiant warmer.
- **Positioning**: Place the infant on the back or side with the neck slightly extended (sniffing position) to open the airway.
- **Clear the Airway**: Suction the mouth first, then the nose using a bulb syringe or mechanical suction device. *Mnemonic: "M before N" (Mouth before Nose).*
- **Stimulation**: Dry the infant, rub the back, or gently flick the soles of the feet.

#### Step 2: Ventilatory Resuscitation
- **[[Positive Pressure Ventilation]] (PPV)**: Indicated if the infant is gasping, apneic, or has a heart rate < 100 bpm.
  - Administered via bag and mask using 100% oxygen.
  - Delivered at a rate of 40–60 breaths/min.
- **[[Endotracheal Intubation]]**: Indicated if the infant fails to respond to PPV within 30–40 seconds or in cases of [[meconium aspiration syndrome]].
  - In meconium aspiration syndrome (MAS), endotracheal intubation and suctioning are performed with a negative pressure of 80–100 mm Hg.

#### Step 3: [[Chest Compressions]]
- Indicated if the heart rate remains persistently < 60 bpm after 30 seconds of effective PPV.
- **Technique**: Compress the sternum 1.3–1.9 cm at the junction of the middle and lower thirds (just below the nipple line).
- **Rate**: Deliver 90 compressions and 30 breaths per minute (3:1 ratio).
- Discontinue compressions once the heart rate exceeds 60 bpm.

#### Step 4: Pharmacological Therapy
If the infant remains unresponsive with profound bradycardia, medications are introduced:
- **[[Epinephrine]]**: 0.1–0.3 ml/kg (1:10,000 dilution) given via IV or endotracheal route for persistent bradycardia.
- **[[Sodium bicarbonate]]**: 4 ml/kg of 4.2% solution IV to treat severe metabolic acidosis (pH < 7.2).
- **[[Naloxone]]**: 100 mg/kg (IV, IM, or endotracheal) used for the reversal of narcotic drug depression if the mother received [[pethidine]] or [[morphine]] within 3 hours prior to delivery.
- **Volume Expansion**: 10 ml/kg of normal saline, whole blood, or 5% [[albumin]] given IV for [[Postural Hypotension|hypotension]] and poor tissue perfusion.
- **[[Glucose|Dextrose]]**: 10% Dextrose IV infusion (60–80 ml/kg/day) is initiated if [[Blood glucose homeostasis\|blood sugar]] falls below 40 mg/dl.

> [!warning] Diagram Alert
> Flowchart detailing the step-by-step algorithmic approach to neonatal resuscitation based on heart rate and respiratory effort

### Complications of Perinatal Asphyxia
- **Immediate Complications**: 
  - Cardiovascular: Hypotension, cardiac failure.
  - Renal: Acute cortical necrosis, [[Acute renal failure|renal failure]].
  - Gastrointestinal: Stress ulcers, [[necrotizing enterocolitis]].
  - Respiratory: Persistent pulmonary hypertension.
  - Neurological: [[Cerebral edema]], [[neonatal seizures]].
- **Delayed Complications**: Retarded physical and mental growth, [[epilepsy]] (in up to 30% of severe cases), and minimal brain dysfunction.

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
