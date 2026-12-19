---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 45
---

# Low Pressure System

# LOW PRESSURE SYSTEM IN ANESTHESIA MACHINES

### Definition and Extent
The low-pressure system is the final internal pneumatic pathway of the anesthesia machine, responsible for precisely mixing and delivering medical gases and anesthetic vapors to the patient. 
*   **Anatomic Extent:** It begins at the flow control valves and ends at the common gas outlet (fresh gas outlet).
*   **Operating Pressure:** It operates at a pressure slightly above atmospheric, typically ranging from 10 to 15 psi, and drops to 5 to 8 psi at the final machine outlet.

---

### Core Components
The low-pressure circuit is composed of five sequential components. 

*Mnemonic to remember the sequence:* **F**irst **P**revent **V**apor **C**ircuit **C**atastrophes.
1. **F**lowmeters (Rotameters)
2. **P**roportioning Systems (Hypoxia prevention)
3. **V**aporizers & Manifold
4. **C**heck Valves
5. **C**ommon Gas Outlet

#### 1. Flow Control Valves and Flowmeters (Rotameters)
Flow control valves allow the operator to adjust the specific flow rate of each gas entering the low-pressure system. The gas passes through a constant-pressure, variable-orifice flowmeter known as a Thorpe tube. 

*   **Structure:** The glass tube is tapered, being narrow at the bottom and wider at the top. A bobbin or float hovers within the tube; the upward force of the gas matches the downward force of gravity.
*   **Safety Features:** 
    *   **Tactile and Visual Coding:** The oxygen flow control knob is uniquely fluted, larger in diameter, and protrudes further than the other knobs, making it easily identifiable by touch.
    *   **Downstream Placement:** The oxygen flowmeter is *always* positioned furthest to the right (most downstream) and closest to the vaporizer manifold. This critical arrangement ensures that if a leak occurs in an upstream glass flow tube, the oxygen will be the last gas to exit, severely reducing the risk of delivering a hypoxic gas mixture to the patient.

*Physics of Gas Flow in Flowmeters:*
*   **Low Flow Rates:** The gas flow is laminar, and the flow rate is primarily determined by the gas's *viscosity* (governed by Poiseuille’s law).
*   **High Flow Rates:** The gas flow becomes turbulent, and the flow rate is primarily determined by the gas's *density*. 
*   *Mnemonic:* **L**ow = **L**aminar = **V**iscosity (**L**ouis **V**uitton). **H**igh = **T**urbulent = **D**ensity (**H**igh **T**ech **D**esign).

#### 2. Hypoxia Prevention (Proportioning Systems)
To prevent the anesthesia provider from inadvertently delivering a hypoxic mixture by setting incorrect flows, anesthesia machines contain built-in proportioning safety devices.
*   **Mechanism:** Systems like the *Link-25* (Datex-Ohmeda) or *Oxygen Ratio Monitor Controller* (Dräger) pneumatically or mechanically link the nitrous oxide and oxygen flow control valves.
*   **Function:** If nitrous oxide flow is increased excessively, the system automatically increases oxygen flow (or decreases nitrous oxide flow) to maintain a minimum oxygen concentration of 25% in the fresh gas flow.
*   *Mnemonic:* **LINK-25** keeps the patient alive by linking N2O and O2 for a minimum of **25**!

#### 3. Vaporizers and Vaporizer Manifold
Volatile liquid anesthetics must be vaporized and added to the carrier gas stream before delivery. 
*   **Interlock System (Exclusion Device):** A vital safety mechanism ensuring that only *one* vaporizer can be turned on at any given time, preventing massive anesthetic overdose from mixing volatile agents.
*   **Sequence placement:** If multiple vaporizers are mounted, the agent with the lowest boiling point should ideally be placed first (closest to the flowmeters) so that condensed particles do not enter downstream vaporizers.
*   **Color Coding:** Vaporizers have specific color codes and key-filling systems to prevent accidental misfilling with the wrong agent.
    *   *Mnemonic:* **R**ed **H**ot (**Halothane**), **P**urple **I**ce (**Isoflurane**), **Y**ellow **S**un (**Sevoflurane**), **B**lue **D**epths (**Desflurane**).

#### 4. Unidirectional Check Valve
*   **Location:** Placed just before the machine outlet, downstream of the vaporizers.
*   **Function:** Prevents the backflow of gases into the vaporizers and low-pressure circuit during positive pressure ventilation. This prevents the "pumping effect," a phenomenon where fluctuating back pressure causes transient flow reversals through the vaporizer, leading to an unpredictable and often dangerously high anesthetic concentration delivery.

#### 5. Common Gas Outlet (Fresh Gas Outlet)
*   **Function:** This is the single exit point on the anesthesia machine where the blended fresh gas flow and anesthetic vapor leave the low-pressure system and enter the patient's breathing circuit.
*   **Safety Feature:** An anti-disconnect retaining device is incorporated to prevent the accidental detachment of the fresh gas hose connecting the machine to the circuit.

---

### Summary of Low-Pressure System Safety Features

| Component | Primary Function | Key Safety Features |
|---|---|---|
| **Flowmeters** | Measure and control individual gas flow rates | <ul><li>**Downstream Oxygen:** O2 is always placed furthest right (downstream) to prevent hypoxic delivery if an upstream tube cracks.</li><br><li>**Fluted Knob:** O2 knob is larger and fluted for distinct tactile identification.</li></ul> |
| **Proportioning System** | Prevents selection of a hypoxic gas mixture | <ul><li>**Link-25 System:** Mechanically or pneumatically links N2O and O2 valves to ensure a minimum 25% oxygen concentration.</li></ul> |
| **Vaporizers** | Convert liquid anesthetics into vapor and add to gas flow | <ul><li>**Interlock Mechanism:** Ensures only one vaporizer can be turned on at a time.</li><br><li>**Agent-Specific Fillers:** Color-coded systems to prevent pouring the wrong liquid agent into the vaporizer.</li></ul> |
| **Common Gas Outlet** | Delivers final gas mixture to the breathing circuit | <ul><li>**Anti-Disconnect Device:** Locking mechanism prevents the essential gas delivery hose from accidentally detaching during surgery.</li></ul> |

---

### Clinical Application: Pre-Use Checkout
Because the low-pressure system contains fragile glass tubes and multiple connections downstream of most safety devices, it is the most vulnerable part of the anesthesia machine to subtle leaks. 

**The Universal Leak Test (Negative Pressure Test)**
*   **Why it's done:** To confirm the integrity of the low-pressure system from the flowmeters to the common gas outlet.
*   **How it's done:** With the machine off and all flow valves closed, a specialized suction bulb is attached to the common gas outlet and squeezed until fully collapsed. 
*   **Interpretation:** If the system is airtight, the bulb will remain fully collapsed for at least 10 seconds. If a leak is present (even as small as 30 mL), room air is entrained, and the bulb will quickly re-inflate.
*   **Crucial Step:** This test *must* be repeated sequentially with each vaporizer turned on individually to ensure there are no internal leaks within the vaporizer mounting seals or the vaporizing chambers themselves.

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
