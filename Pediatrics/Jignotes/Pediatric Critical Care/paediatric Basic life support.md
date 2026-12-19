---
status: pending
tags: []
subject: Pediatrics
topic: Pediatric Critical Care
up: 559
---

# paediatric Basic life support

### Pediatric Basic Life Support (BLS)

Pediatric Basic Life Support encompasses a series of sequentially performed life-saving skills aimed at assessing and restoring effective ventilation and circulation in a child experiencing cardiopulmonary arrest or respiratory failure. In contrast to adults, sudden [[cardiac arrest]] in children is rarely a primary cardiac event; it is usually the terminal consequence of progressive [[hypoxia]], [[shock]], or respiratory failure.

#### Initial Assessment and the SAFE Approach
Before initiating resuscitation, ensure the safety of the environment and perform a rapid assessment.

*   **S**hout for help: Activate the emergency response system.
*   **A**pproach with care: Ensure the scene is safe for the rescuer and the victim.
*   **F**ree from danger: Move the child only if the location is hazardous.
*   **E**valuate: Check for responsiveness by gently stimulating the child and loudly asking "Are you alright?"

If the child is unresponsive, assess for breathing and signs of life. Periodic gasping (agonal gasps) is not considered normal breathing. 

#### Pulse Check
Checking the pulse should take **no more than 10 seconds**. If the pulse is absent, or if the heart rate is **< 60 beats/min** with signs of poor tissue perfusion despite adequate oxygenation, begin [[chest compressions]].
*   **Infants (< 1 year):** Palpate the brachial pulse or femoral pulse.
*   **Children (> 1 year):** Palpate the carotid pulse or femoral pulse.

---

### Sequence of CPR: C-A-B
The recommended sequence for [[cardiopulmonary resuscitation]] in children is **C-A-B** (Circulation - Airway - Breathing). 
*Mnemonic to remember the sequence:* **C**ompressions **A**re **B**etter (prioritize maintaining blood flow to vital organs).

#### 1. Circulation (Chest Compressions)
Chest compressions pump blood to the [[heart]], [[Anantomical development of lungs|lungs]], and brain, preserving vital organ viability until Pediatric Advanced Life Support (PALS) is available. 

*   **Rate:** 100 to 120 compressions per minute.
*   **Recoil:** Allow full chest recoil between compressions to facilitate cardiac filling.
*   **Interruptions:** Minimize interruptions to less than 10 seconds.

**Compression-to-Ventilation Ratio:**
*   **Single Rescuer:** 30 compressions to 2 ventilations (30:2).
*   **Two Healthcare Providers:** 15 compressions to 2 ventilations (15:2).
*   *Note on Advanced Airway:* Once an endotracheal tube or advanced airway is placed, provide continuous compressions without pausing for breaths (give 1 breath every 2-3 seconds, i.e., 20-30 breaths/min).

**Table: Comparison of Chest Compression Techniques by Age**

| Parameter | Infants (< 1 year) | Children (1 to 8 years) | Older Children (> 8 years) |
| :--- | :--- | :--- | :--- |
| **Depth** | At least one-third AP diameter (~1.5 inches / 4 cm) | At least one-third AP diameter (~2 inches / 5 cm) | Maximum 2.4 inches (6 cm) |
| **Hand Position** | Just below the intermammary line on the lower half of the sternum | Lower half of the sternum | Lower half of the sternum |
| **Preferred Technique (2 Rescuers)** | Two-thumb-encircling hands technique | Heel of one hand | Two-hand interlocking method |
| **Alternative Technique (1 Rescuer)** | Two-finger technique (vertical placement) | Heel of one or two hands | Two-hand interlocking method |

*Warning:* Never apply pressure over the xiphisternum to avoid liver laceration and internal bleeding.

#### 2. Airway
Infants and children are highly susceptible to airway obstruction due to a large [[tongue]], smaller upper airway, and compliant subglottic area.

*   **Head-tilt chin-lift maneuver:** The preferred method for opening the airway in the absence of trauma. Place one hand on the forehead to tilt the head back (neutral position for infants, "sniffing" position for older children) and use the fingers of the other hand to lift the chin.
*   **Jaw thrust maneuver:** Use this method if a cervical spine injury is suspected. Place two or three fingers under the angle of the [[mandible]] bilaterally and lift the jaw upward and outward without extending the neck.

#### 3. Breathing
If the child is not breathing, provide rescue breaths. 
*   **Technique:** Deliver breaths using a Bag and mask ventilation device (connected to 100% oxygen at 10-15 L/min) or via mouth-to-mouth/nose. 
*   **Volume:** Give enough tidal volume to produce a visible chest rise. Avoid excessive ventilation, which can compromise [[cardiac output]], increase intrathoracic pressure, and cause gastric inflation or barotrauma.

*(Note: European guidelines recommend giving 5 initial rescue breaths before assessing circulation and starting compressions, acknowledging that pediatric arrests are primarily respiratory. However, AHA universally uses the C-A-B sequence.)*

---

> [!warning] Diagram Alert
> Flowchart of the Pediatric Basic Life Support algorithm, highlighting the pulse check decision tree, transition into C-A-B sequence, and the 15:2 vs 30:2 compression-ventilation ratios based on the number of rescuers.

---

### Management of Foreign Body Airway Obstruction (Choking)
Sudden onset of cough, [[stridor]], or [[Respiratory distress syndrome|respiratory distress]] without prodromal illness indicates a potential [[Foreign body aspiration, Tracheostomy and Hoarseness#Foreign Body Aspiration|foreign body aspiration]]. 

**Mild Obstruction:** Child can cough effectively and vocalize.
*   *Action:* Do not interfere. Encourage coughing and closely observe. 

**Severe Obstruction:** Silent/weak cough, inability to vocalize, cyanosis, universal choking sign.
*   **Infants (< 1 year):**
    1. Place infant face down over the rescuer's forearm, supporting the head/jaw.
    2. Deliver **5 back blows** forcefully between the scapulae using the heel of the hand.
    3. Turn the infant over and deliver **5 chest thrusts** (using the two-finger CPR technique).
    4. Repeat until the object is expelled or the infant loses consciousness.
*   **Children (> 1 year):**
    1. Stand behind the child and perform the **Heimlich maneuver** (abdominal thrusts).
    2. Apply inward and upward pressure between the umbilicus and xiphisternum.
    3. Repeat until the object is expelled or the child loses consciousness.

*If the victim becomes unresponsive:* 
Immediately start cardiopulmonary resuscitation (C-A-B). Each time the airway is opened for ventilation, visually inspect the [[oropharynx]]. If the foreign body is visible, perform a finger sweep to remove it. **Never perform blind finger sweeps**, as this can push the object further into the airway.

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
