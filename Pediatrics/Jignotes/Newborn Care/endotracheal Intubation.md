---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 110
---
# endotracheal Intubation

### Indications for Endotracheal Intubation in Neonatal Resuscitation
The need for Endotracheal Intubation during Neonatal Resuscitation is a critical step when basic measures fail or specific clinical scenarios are present. 
*   **Ineffective Ventilation:** [[Positive Pressure Ventilation]] (PPV) not resulting in clinical improvement or absence of chest movement.
*   **Prolonged Ventilation:** When prolonged Positive Pressure Ventilation is required.
*   **Need for Chest Compressions:** Intubation facilitates better coordination and efficiency of ventilation when [[Chest Compressions]] are required.
*   **Specific Clinical Conditions:** Presence of Congenital Diaphragmatic Hernia or Extreme Prematurity.
*   **Airway Obstruction:** When the airway is blocked with thick secretions.
*   **Medication Administration:** May be considered for the administration of intratracheal [[Epinephrine]] if intravenous access is not yet achieved.

*Note on Meconium:* According to updated Neonatal Resuscitation Program guidelines, nonvigorous newborns with Meconium-stained amniotic fluid **do not** require routine intubation and tracheal suctioning; initial clearing of the mouth and nose followed by routine PPV is indicated.

### Equipment Required
*   **Laryngoscope:** Straight blades are used in neonates. Size 0 is for Preterm neonates and Size 1 is for Term neonates.
*   **Endotracheal Tube (ET):** Uncuffed ET tubes are strictly used in neonates to prevent Pressure tracheal necrosis in the narrow sub-glottic area. The tube should have a uniform diameter and a Vocal cord guide at the tip.
*   **Other Essentials:** Suction equipment (10/12 Fr catheter), Self-inflating bag or T-piece resuscitator, oxygen source, and Pulse oximeter.

### Endotracheal Tube Sizing and Insertion Depth
The appropriate size of the ET tube and the depth of insertion are primarily based on the neonate's weight and gestational age. 

**Endotracheal Tube Sizing**

| Weight (g) | Gestational Age (weeks) | Inner Diameter of Tube (mm) |
| :--- | :--- | :--- |
| < 1000 g | < 28 weeks | 2.5 |
| 1000 – 2000 g | 28 – 34 weeks | 3.0 |
| 2000 – 3000 g | 34 – 38 weeks | 3.5 |
| > 3000 g | > 38 weeks | 4.0 |

**Insertion Depth Formulas**
*   **Naso-tragal length (NTL) + 1 cm:** Measured from the nasal septum to the ear tragus, plus 1 cm.
*   **Weight-based formula:** Depth of insertion (cm) = Weight (kg) + 6. 
*   *Anatomical goal:* The tip should rest in the lower 1/3rd of the [[Trachea]], halfway between the vocal cords and the carina.

### Prerequisites and Rules of Intubation
*   **Time Limit:** Do not take more than 30 seconds per intubation attempt.
*   **Attempt Limit:** Not more than 3 attempts should be made.
*   **Interim Care:** Ventilate with Bag and Mask Ventilation using 100% oxygen between successive attempts to prevent severe hypoxia.

### Procedure of Intubation
> [!warning] Diagram Alert
> Positioning of infant head in sniffing position and view of vocal cords during laryngoscopy
1.  **Positioning:** Place the neonate in a neutral head position or slight extension known as the Sniffing position. Avoid hyperextension or hyperflexion as it obscures the airway.
2.  **Insertion of Laryngoscope:** Hold the Laryngoscope in the left hand and introduce the blade into the right side of the mouth, centralizing it by sweeping the tongue out of the way.
3.  **Visualizing Landmarks:** Advance the blade down to the Vallecula (just before the epiglottis). Gently lift the blade upwards and forwards to bring the [[Epiglottis]] and Vocal cords into view. 
4.  *(Optional Trick)*: Gentle pressure on the cricoid cartilage by a helper or the operator's little finger can help bring the cords into better view.
5.  **Tube Insertion:** Introduce the Endotracheal Tube from the right side of the mouth. Insert the tube until the black mark (Vocal cord guide) is placed exactly at the level of the vocal cords.
6.  **Securing:** Do not push against closed cords. Remove the laryngoscope carefully and secure the ET tube.

### Confirmation of ET Tube Placement
*   **End-tidal CO2 (EtCO2):** The use of Capnography to estimate EtCO2 is the best and most reliable method to determine if the placement is correct.
*   **Auscultation:** Listen to air entry in both axillae and over the stomach. 
    *   *Bilateral equal sounds* = Correct placement.
    *   *Louder sounds on the right* = Tube is in the right main bronchus (pull back slightly and listen again).
    *   *Loudest over stomach with no chest expansion* = Esophageal intubation (remove tube immediately).
*   **Visual Cues:** Symmetrical chest rise and condensation in the ET tube.
*   **Radiological Confirmation:** Chest X-ray is the definitive method to confirm the final position.

***

**Mnemonic to Remember**
If a neonate who is already intubated suddenly deteriorates, remember the mnemonic **DOPE** to troubleshoot the ET tube:
*   **D** - **D**isplaced tube (extubated or in the right main bronchus)
*   **O** - **O**bstructed tube (by thick secretions or meconium)
*   **P** - **P**neumothorax 
*   **E** - **E**quipment failure (disconnected oxygen, ventilator malfunction)

***

***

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
