---
status: pending
tags: []
subject: Anesthesia
topic: Breathing Systems
up: 71
---

# Resuscitation Breathing Systems

# Resuscitation Breathing Systems (AMBU Bag)

**AMBU** stands for **Artificial Manual Breathing Unit**. Commonly referred to as a **self-inflating manual resuscitator** or **bag-mask unit**, this is a portable, manually operated device used to provide positive pressure ventilation. 

Unlike Mapleson circuits or circle systems (which are considered valveless or utilize unidirectional valves directing gas through a carbon dioxide absorber), the AMBU bag is defined by its use of a **non-rebreathing valve**.

### Core Indications
The AMBU bag is a mandatory safety device that must be present at every anesthetizing location. Its primary clinical applications include:
*   **Emergency Airway Management & CPR**: Immediate ventilation during cardiopulmonary arrest.
*   **Patient Transport**: Ventilating intubated or masked patients during transit from the operating room to the intensive care unit.
*   **System Failure Backup**: Provides a life-saving alternative if the anesthesia machine ventilator or the central pressurized oxygen supply fails.

---

### Anatomy and Key Components

To easily remember the structural components of an AMBU bag, remember the mnemonic **V-I-B-R-O**:
*   **V**alve (Non-rebreathing patient valve)
*   **I**ntake valve
*   **B**ag (Self-inflating)
*   **R**eservoir (Bag and valve assembly)
*   **O**xygen inlet nipple

**1. Self-Inflating Ventilation Bag**
Typically constructed from durable silicone or rubber, this compressible bladder automatically expands and recoils to its resting shape as soon as manual pressure is released. 

**2. Patient Valve (Non-Rebreathing Valve)**
Located at the patient end (connecting to the facemask or endotracheal tube), this valve directs the flow of gas. It opens during inspiration to deliver gas to the patient and closes during expiration, forcing exhaled gases to vent out into the atmosphere rather than back into the bag.

**3. Intake Valve**
Positioned between the self-inflating bag and the oxygen source. It closes when the bag is squeezed (allowing positive pressure delivery to the patient) and opens when the bag recoils, allowing the bag to refill.

**4. Reservoir Bag & Valve Assembly**
To deliver high concentrations of oxygen, a reservoir bag is attached to the intake valve. The reservoir valve assembly acts as a dual safety mechanism:
*   *Inlet Valve*: If the fresh oxygen flow is too low to fill the bag, this valve opens to entrain ambient room air.
*   *Outlet Valve*: If the fresh oxygen flow is excessively high, this valve opens to vent the surplus oxygen into the atmosphere, preventing pressure buildup.

**5. Oxygen Inlet Nipple**
A small port used to connect standard oxygen tubing from a cylinder or central pipeline.

---

### Mechanism of Action: The Ventilatory Cycle

Understanding the gas flow during the different phases of manual ventilation is crucial for troubleshooting equipment issues during a crisis.

1.  **Inspiration (Squeezing the Bag)**: The operator compresses the self-inflating bag. The internal pressure rises, forcing the *intake valve* to close and the *patient non-rebreathing valve* to open. A mixture of oxygen and/or room air is driven into the patient's lungs.
2.  **Expiration (Releasing the Bag)**: The operator releases the bag, causing it to elastically recoil. The resulting negative pressure inside the bag closes the *patient non-rebreathing valve*, preventing the patient from inhaling their own exhaled carbon dioxide. Simultaneously, the *intake valve* opens. 
3.  **Venting and Refilling**: The patient's exhaled gases are passively vented to the atmosphere through exhalation ports on the patient valve. Meanwhile, the recoiling bag actively pulls in fresh oxygen from the reservoir and oxygen inlet.

---

### Oxygen Delivery Dynamics & FiO2

A critical concept for anesthesiology students is mastering how the AMBU bag manipulates the Fraction of Inspired Oxygen (FiO2). 

*   **Room Air**: Without an external oxygen source, the self-inflating bag simply draws in room air, delivering an FiO2 of 21%.
*   **Supplemental Oxygen**: Achieving an FiO2 approaching 100% requires both an attached oxygen reservoir and very high fresh gas flows. 
*   **The Flow-to-Ventilation Ratio**: The final FiO2 delivered to the patient is *directly proportional* to the oxygen flow rate supplied and *inversely proportional* to the patient's minute ventilation. 
*   *Example*: If a patient is hyperventilating or receiving large tidal volumes rapidly, the fresh gas flow might not keep up with the demand, causing the inlet valve to suck in room air, thereby diluting the FiO2. Flows of 10 to 15 L/min are generally required to maximize oxygen concentration.

---

### Bag Capacities

To avoid barotrauma and ensure adequate tidal volumes, AMBU bags are sized specifically for different patient demographics.

| Patient Group | Standard Bag Capacity |
|---|---|
| **Adults** | 1,200 mL to 2,000 mL <br> • *Note: Max achievable tidal volume is usually capped around 1,000 mL for adult resuscitators to prevent over-inflation.* |
| **Children (up to 3 years)** | 500 mL |
| **Neonates** | 250 mL |

---

### Clinical Advantages and Disadvantages

| Feature | Details |
|---|---|
| **Advantages** | <br> • **Portability & Simplicity**: Lightweight, easy to carry, and quick to assemble for transport and emergencies. <br> • **Complete Independence**: Can function purely on room air, making it vital when pressurized oxygen fails. <br> • **High FiO2 Capabilities**: Can deliver up to 100% oxygen when paired with a reservoir and high-flow source. <br> • **Modifiable**: A PEEP (Positive End-Expiratory Pressure) valve can easily be added to the expiratory port to maintain functional residual capacity. |
| **Disadvantages & Complications** | <br> • **Provider Fatigue**: Manual compression is physically exhausting over prolonged periods. <br> • **Valve Malfunction**: Exhaled moisture from the patient can cause the non-rebreathing valve to stick, hindering ventilation. <br> • **Environmental Contamination**: Because exhaled gases are vented directly into the room, there is a risk of exposing healthcare workers to infectious agents or trace anesthetic gases. <br> • **High Gas Consumption**: Requires excessively high fresh gas flows (10 to 15 L/min) to achieve near 100% oxygen delivery. |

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
