---
status: pending
tags: []
subject: Anesthesia
topic: Anesthesia Machine
up: 79
---

# Pressure Monitoring

# Pressure Monitoring in the Anesthesia Machine

**Site of Pressure Measurement**
Pressure is continuously monitored within the anesthesia breathing circuit, typically between the inspiratory and expiratory unidirectional valves. For the most accurate reflection of the patient's actual airway pressure, the measurement should be taken as close to the patient's airway as possible, ideally at the Y-connection. 

*Clinical Pearl (Exam Favorite):* If the pressure sensor is located near the CO2 absorber instead of the Y-piece, it may not accurately mirror the pressure within the patient's lungs. For example, if the expiratory breathing tube is kinked or clamped during exhalation, the patient's exhaled breath cannot exit the lungs, leading to a dangerous pressure buildup. However, a pressure gauge situated at the absorber will falsely read zero because the intervening unidirectional one-way valve blocks the pressure transmission back to the sensor.

### Key Airway Pressure Parameters

Understanding the different pressure readings is crucial for diagnosing intraoperative respiratory issues.

*   **Peak Inspiratory Pressure (PIP):** This is the highest circuit pressure generated during the inspiratory phase. It represents the total pressure needed to push a volume of gas into the lungs, overcoming both the resistance of the airways and the elastic recoil of the lungs. Therefore, PIP is an indicator of **Dynamic Compliance**.
*   **Plateau Pressure (PP):** This is the pressure measured during an inspiratory pause, which is a brief period where gas flow is completely stopped. Because there is no flow, airway resistance does not affect this reading. PP reflects the **Static Compliance** (the intrinsic elastic recoil of the lungs and the chest wall).
*   **Driving Pressure:** This is calculated as the difference between the Plateau Pressure and the Positive End-Expiratory Pressure (PEEP). Increases in driving pressure are strongly associated with the development of postoperative pulmonary complications and increased mortality in Acute Respiratory Distress Syndrome (ARDS).

### Interpreting Abnormal Airway Pressures

In a normal, healthy patient, the Peak Inspiratory Pressure is equal to or only slightly higher than the Plateau Pressure. When the anesthesia machine alerts you to high airway pressures, your first diagnostic step is to perform an inspiratory pause to compare the PIP to the PP. 

| Clinical Finding | Pathophysiology | Common Causes |
|---|---|---|
| **Increased PIP AND Increased Plateau Pressure** | Indicates a **decrease in pulmonary compliance** or a massive increase in tidal volume. The lungs or chest wall are physically stiffer and harder to inflate. | <ul><li>Pulmonary edema</li><li>Tension pneumothorax</li><li>Endobronchial (mainstem) intubation</li><li>Trendelenburg position</li><li>Pleural effusion</li><li>Ascites or surgical abdominal packing</li><li>Peritoneal gas insufflation (Laparoscopy)</li></ul> |
| **Increased PIP with NORMAL Plateau Pressure** | Indicates an **increase in airway resistance** or an increase in inspiratory gas flow rate. The tubes/airways are narrowed, but lung elasticity remains perfectly intact. | <ul><li>Bronchospasm</li><li>Luminal airway secretions</li><li>Foreign body aspiration</li><li>Airway compression</li><li>Kinked endotracheal tube</li><li>Endotracheal tube cuff herniation</li></ul> |
| **Decreased Airway Pressure** | Indicates a loss of pressure/volume in the circuit, or a sudden change in patient mechanics. | <ul><li>Circuit disconnect (most common and dangerous)</li><li>Circuit or machine leak</li><li>Decrease in tidal volume</li><li>Improvement in pulmonary compliance (e.g., resolving bronchospasm)</li></ul>,,, |

**Exam Mnemonic for Increased PIP with Normal Plateau (Airway Resistance Issues):**
Remember the word **BLOCKS** for things that block the airflow but don't stiffen the lungs:
*   **B**ronchospasm
*   **L**uminal secretions
*   **O**bstruction (Foreign body)
*   **C**ompression of the airway
*   **K**inked endotracheal tube
*   **S**lipped / Herniated cuff

### Pressure Alarms and Safety Mechanisms

Modern anesthesia workstations are equipped with sophisticated pressure alarms to prevent catastrophic patient outcomes. 

*   **Low-Pressure / Disconnect Alarm:** This is arguably the most crucial alarm, designed to detect a circuit disconnect. It must be passively activated whenever a mechanical ventilator is in use. The machine sounds an alarm if the breathing pressure fails to reach a pre-set threshold during inspiration, or falls below a threshold for more than 20 seconds. *Diagnostic Pearl:* A small leak or partial disconnection might initially present as a subtle decrease in peak inspiratory pressure or exhaled tidal volume before the actual low-pressure alarm threshold is triggered.
*   **High-Pressure Alarm:** Warns of dangerously high circuit pressures (often >30 mm Hg) that could lead to pulmonary barotrauma (e.g., pneumothorax) or hemodynamic compromise. Sustained high intrathoracic pressure limits venous return to the right heart, precipitously decreasing cardiac output.
*   **Sustained Pressure Alarm:** Alerts the anesthesiologist to continuous positive pressure lasting 15 seconds or longer. This can rapidly cause cardiovascular collapse.
*   **Sub-Atmospheric (Negative) Pressure Alarm:** Warns of sustained negative pressure within the circuit. This can occur if the patient takes a forceful spontaneous breath against a closed or obstructed system, or if the active waste-gas scavenging system applies excessive suction (vacuum) directly to the breathing circuit.

### Pressure Limitation Valves

The anesthesia machine uses specific valves to prevent the pressure from rising to lethal levels:

*   **Adjustable Pressure-Limiting (APL) Valve:** Also known as the pop-off valve. During spontaneous ventilation, it must be left fully open to ensure circuit pressure remains negligible. During manual (bag) ventilation, you partially close it to allow positive pressure generation to expand the lungs. As a built-in safety feature, modern APL valves act as true pressure-limiting devices that can never be completely sealed shut; their upper limit is usually capped at 70 to 80 cm H2O.
*   **Ventilator Spill Valve:** When you switch the machine from "bag" to "ventilator" mode, the APL valve is functionally excluded from the circuit. The ventilator utilizes its own internal spill valve. This valve pneumatically closes during inspiration so that positive pressure can be generated, and opens during expiration to vent excess gas to the scavenging system. *Clinical Note:* If the spill valve sticks, it will cause abnormally elevated airway pressures during exhalation. Use of the oxygen flush valve during the inspiratory phase of mechanical ventilation must be strictly avoided; because the spill valve is closed, the massive surge of oxygen (600–1200 mL/s) will be transferred directly to the patient's lungs, causing severe barotrauma.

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
