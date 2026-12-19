---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 573
---

# Oxygen Therapy

Oxygen therapy devices are utilized to increase the oxygen concentration of inspired gases with or without the application of positive pressure. It is a critical component of respiratory support and resuscitation in pediatric and neonatal emergencies.

### Indications for Oxygen Therapy
Oxygen supplementation is required in pediatric patients presenting with the following conditions:
*   **Impaired lung gas exchange**: Conditions such as [[pneumonia]], [[bronchiolitis]], and interstitial lung diseases.
*   **Impaired circulation**: States of [[shock]] and [[Heart failure|congestive heart failure]].
*   **Medical interventions**: Required during procedures requiring sedation.

### Pathophysiology of Hypoxemia and Oxygen Administration
In conditions like pneumonia, hypoxemia results from:
1.  **Impaired diffusion** across the alveolar capillary membrane.
2.  **Intrapulmonary shunting**: Deoxygenated blood passes through capillaries adjacent to unaerated alveoli (which may be collapsed or flooded by secretions).

*Mechanism of Action:* 
*   Simply increasing the oxygen concentration improves the diffusion gradient but **does not** improve hypoxemia caused by shunting. 
*   To resolve shunting, positive expiration pressure must be applied. This pressure recruits the collapsed alveoli, thereby improving oxygenation.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of hypoxemia in pneumonia and the differing physiological effects of supplemental oxygen versus positive end-expiratory pressure (PEEP)

---

### Classification of Oxygen Therapy Devices

Oxygen therapy devices are broadly classified based on two main parameters: the application of positive pressure and the oxygen flow rate.

#### 1. Based on Positive Pressure Delivery
| Device Category | Description | Examples |
| :--- | :--- | :--- |
| **Without Positive Pressure** | Used for children with tachypnea/hypoxemia without significant [[Respiratory distress syndrome\|respiratory distress]]. | Nasal cannula/nasal prongs, [[Oxygen therapy#Face Mask\|face mask]], oxygen hood, venturi mask, non-rebreathing mask. |
| **With Positive Pressure** | Used for children with hypoxemia presenting with increased [[work of breathing]]. Provides pressure for the recruitment of [[alveoli]]. | High flow nasal cannula (HFNC), continuous positive airway pressure (CPAP), non-invasive ventilation (NIV), and invasive mechanical ventilation. |

#### 2. Based on Flow Rate
| Device Category | Description | Examples |
| :--- | :--- | :--- |
| **Low Flow Devices** | The device flow is insufficient to provide all inspiratory gases. Therefore, the delivered oxygen concentration is variable and depends on the patient’s respiratory effort. | Nasal cannula/nasal prongs, standard face mask. |
| **High Flow Devices** | The flow is sufficient to provide all inspiratory gases, allowing for a fixed and predictable oxygen concentration. | Venturi mask, non-rebreathing mask, High flow nasal cannula (HFNC), CPAP, NIV, ventilator. |

---

### Specific Oxygen Delivery Devices

#### Nasal Cannula / Nasal Prongs
A simple device comprising oxygen tubing and two small prongs inserted into the nostrils.
*   **Sizing**: Should cover less than 50% of the nostril area. In younger infants, they may be gently taped to the cheeks to prevent displacement.
*   **Maximum Oxygen Flow**:
    *   **Infants and toddlers**: up to 2 L/min.
    *   **Children**: up to 4 L/min.
    *   **Adolescents and adults**: up to 6 L/min.
*   **Fraction of Inspired Oxygen (FiO2)**: Delivers up to 40% FiO2 (may reach up to 60% in small infants).
*   **Advantages**: Well tolerated for long periods; does not interfere with feeding.
*   **Complications**: Flow exceeding recommended limits can lead to drying of nasal secretions and crusting.

#### Face Mask
A loosely fitted mask applied over the face, connected to oxygen tubing, with side holes for exhaled air evacuation.
*   **Sizing**: Must cover the nose and mouth, but avoid the eyes.
*   **Oxygen Flow**: Typically set at 6–10 L/min. For smaller face masks, a lower flow of 3–4 L/min can be used.
*   **FiO2**: Delivers up to 60% FiO2.
*   **Limitations**: Flow rates lower than 3 L/min may lead to rebreathing and CO2 retention. It can also interfere with feeding.

#### Non-Rebreathing Mask (NRM)
An NRM is designed to deliver a high concentration of oxygen and is characterized by an attached reservoir bag and a system of unidirectional valves.
*   **Valve System**: 
    *   A valve between the mask and the reservoir bag opens during inspiration and closes during expiration, preventing expiratory gases from entering the reservoir.
    *   Valves between the mask and the environment open during expiration and close during inspiration, preventing environmental air from diluting the inspired oxygen.
*   **Oxygen Flow**: Typically set at 10–15 L/min. The flow must be adjusted so that the reservoir bag is never completely empty at any point during the respiratory cycle.
*   **FiO2**: Capable of delivering a high FiO2 of >90%.
*   **Indications**: Utilized for short durations (e.g., during resuscitation or severe respiratory distress) to rapidly provide high FiO2 until more advanced measures like HFNC, NIV, or mechanical ventilation can be instituted.

> [!warning] Diagram Alert
> Structure of a non-rebreathing mask highlighting the placement and action of the unidirectional valves and the reservoir bag

#### High Flow Nasal Cannula (HFNC)
HFNC devices provide heated, humidified, high-flow gases at a specifically desired FiO2.
*   **Equipment**: Consists of a heating chamber and heated tubing that delivers gas through a non-occlusive nasal prong at approximately 34°C. Prongs should cover <50% of the nostril area.
*   **Oxygen Flow and FiO2**: Capable of high flows up to 60 L/min and an FiO2 range of 21–100%. 
*   **Pediatric Dosing**: Flow is typically administered at 1–2 L/kg/min.
*   **Mechanism & Benefits**: 
    *   At these specific flow rates, a small positive expiratory pressure (2–4 cm H2O) is generated in the [[pharynx]].
    *   Allows administration of high FiO2.
    *   Facilitates CO2 washout from the nasal and pharyngeal dead spaces.
    *   Decreases the work of breathing.
*   **Limitations**: Can cause patient discomfort, requires specialized equipment, and is associated with high per-patient costs.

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
