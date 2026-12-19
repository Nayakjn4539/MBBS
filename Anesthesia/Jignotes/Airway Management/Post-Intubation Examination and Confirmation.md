---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 24
---

# Post-Intubation Examination and Confirmation

Immediately following the placement of an endotracheal tube (ETT), the anesthesia provider must rapidly and definitively confirm its correct position within the trachea. Unrecognized esophageal intubation is a catastrophic event that rapidly leads to severe hypoxia, brain damage, and death. 

To easily remember the sequence of verifying tube placement, use the **M.E.A.L.S.** mnemonic:
*   **M**ist in the tube (breath fogging)
*   **E**xpansion of the chest (symmetrical and bilateral)
*   **A**uscultation (bilateral breath sounds, negative epigastric sounds)
*   **L**ook (direct visualization of the tube passing through the vocal cords)
*   **S**ustained End-Tidal CO2 (Capnography)

### Primary Confirmation Methods (The Gold Standards)

**1. Capnography (End-Tidal CO2 Detection)**
*   **The Gold Standard:** The continuous detection of carbon dioxide in exhaled gas via a waveform capnograph is the most reliable automated method for confirming tracheal placement. 
*   **Sustained Waveform:** True tracheal placement is verified when an abrupt and sustained square capnography waveform (ETCO2 > 30 mm Hg) is seen for at least three to five consecutive breaths. 
*   **The Cardiac Output Caveat:** Capnography requires pulmonary blood flow to deliver CO2 to the lungs. In the setting of cardiac arrest, end-tidal CO2 may not be produced or will be severely diminished, which can falsely suggest esophageal placement despite the tube being in the trachea.

**2. Direct Visualization**
*   Directly visualizing the tip of the ETT passing through the abducted vocal cords during laryngoscopy is a primary and highly reliable method of confirmation.

### Secondary Clinical Signs (Bedside Assessment)

While secondary signs are helpful, they are not foolproof and must be used in conjunction with capnography.

**1. Auscultation (The 5-Point Check)**
*   **Chest Auscultation:** Listen to the bilateral apices and axillae. You should hear equal, bilateral breath sounds.
*   **Epigastric Auscultation:** Always listen over the stomach. The *absence* of gastric gurgling during positive-pressure ventilation helps rule out esophageal intubation.

**2. Symmetrical Chest Movement**
*   Observe the patient's chest during manual ventilation. Symmetrical, bilateral chest lift indicates proper lung inflation. Paradoxical movement or isolated abdominal distension suggests an esophageal placement.

**3. Mist Formation (Breath Fogging)**
*   Condensation of water vapor inside the clear lumen of the ETT during exhalation is a quick visual clue of tracheal placement.

**4. Cuff Palpation and Positioning**
*   **Suprasternal Notch:** The inflated ETT cuff can often be palpated in the suprasternal notch while gently compressing the pilot balloon.
*   **Clinical Warning:** The cuff must *not* be felt above the level of the cricoid cartilage. A prolonged intralaryngeal cuff location increases the risk of vocal cord trauma, postoperative hoarseness, and accidental extubation.

### Instrumental and Advanced Confirmation

**1. Fiberoptic Bronchoscopy**
*   Passing a flexible fiberoptic bronchoscope through the ETT is a definitive method to confirm placement. Visualization of the anterior cartilaginous tracheal rings and the bifurcation at the carina proves intratracheal location.

**2. Point-of-Care Ultrasound (POCUS)**
*   Airway ultrasonography is an increasingly popular, rapid method for confirming tube placement. A transverse view of the trachea will show a single air-mucosa interface during successful intubation, while an esophageal intubation will show a "double tract" sign (two parallel echogenic lines representing the ETT inside the esophagus alongside the trachea).

**3. Chest Radiography**
*   A chest X-ray can document the final resting position of the ETT, ensuring the tip is at an appropriate distance above the carina (usually 3 to 5 cm in adults). 

### Troubleshooting Malpositions

Endotracheal tubes can easily be misplaced or migrate after initial placement. 

**Endobronchial Intubation**
*   **Why it happens:** If the ETT is inserted too deeply, it almost always enters the right mainstem bronchus. This occurs because the right bronchus diverges from the trachea at a much less acute angle than the left bronchus. 
*   **Clinical Signs:** You will observe unilateral breath sounds (present on the right, absent on the left), unilateral chest excursion, and a sudden drop in pulse oximetry due to a large intrapulmonary shunt. 
*   **Ventilator Changes:** Because you are delivering the entire tidal volume into a single lung, pulmonary compliance drops, leading to significantly elevated peak inspiratory pressures (PIP).

**Esophageal Intubation**
*   **Clinical Signs:** Immediate absence of ETCO2 waveform, gurgling sounds over the epigastrium, abdominal distension, and rapidly declining oxygen saturation. 

**Dynamic Changes (The "Hose Follows the Nose" Rule)**
Patient positioning heavily influences ETT depth. 
*   **Neck Flexion:** Pushes the tube *toward* the carina (caudad), increasing the risk of right mainstem endobronchial intubation.
*   **Neck Extension:** Pulls the tube *away* from the carina (cephalad), increasing the risk of accidental extubation.
*   **Lateral Rotation:** Turning the head to the side also pulls the tube away from the carina.

### Differentiating Intubation Locations

| Diagnostic Parameter | Tracheal Placement | Esophageal Placement | Endobronchial (Right) Placement |
| --- | --- | --- | --- |
| **Capnography (ETCO2)** | Sustained, repeating square waveforms <br> *Value > 30 mmHg* | Flatline or sudden drop to zero <br> *No waveform generated* | Sustained waveform <br> *May show altered plateau due to dead space* |
| **Auscultation** | Bilateral, equal breath sounds <br> *Negative epigastric gurgling* | Absent breath sounds <br> *Loud gurgling over epigastrium* | Unilateral breath sounds (Right) <br> *Absent breath sounds on the Left* |
| **Chest Movement** | Symmetrical bilateral chest lift | Abdominal distension <br> *Paradoxical chest movement* | Unilateral right-sided chest lift |
| **Airway Pressures** | Normal Peak Inspiratory Pressure (PIP) | Normal to High | Suddenly elevated PIP <br> *Decreased breathing bag compliance* |
| **Bronchoscopy View** | Tracheal rings and Carina visible | Esophageal mucosa (smooth, pink) | Bronchus intermedius / Lobar bronchi visible |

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
