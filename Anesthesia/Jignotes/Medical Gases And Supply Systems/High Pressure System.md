---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 43
---

# High Pressure System

# MEDICAL GASES AND SUPPLY SYSTEMS: HIGH PRESSURE SYSTEM

The anesthesia machine is traditionally divided into three pressure zones: high, intermediate, and low. The **High Pressure System (HPS)** is the first point of contact between the high-pressure medical gas cylinders and the anesthesia machine. 

### Boundaries and Function
The High Pressure System extends from the **cylinder yoke assembly** up to the **first-stage pressure regulator** (high-pressure reducing valve). 
Its primary function is to receive medical gases at extremely high, variable cylinder pressures and safely reduce them to a constant, manageable working pressure before they enter the intermediate system.

---

### Medical Gas Cylinders
Cylinders are the primary backup source of medical gases in the event of a central pipeline failure. 

**Composition and Material**
*   **Molybdenum Steel Alloy:** Most cylinders are made of this material because it is highly resilient, withstands extreme pressures, and is lighter than conventional steel. 
*   **Aluminum:** Exclusively used in **MRI suites** because aluminum is non-magnetic and will not become a dangerous projectile in the magnetic field.
*   **Sizing:** Ranging from A (smallest) to J (largest). **Size E cylinders** are the universal standard attached directly to the anesthesia machine yoke.

**Liquifiable vs. Non-Liquifiable Gases**
This distinction is based on the gas's **Critical Temperature (CT)**—the temperature above which a gas cannot be compressed into a liquid, no matter how much pressure is applied.
*   **Non-Liquifiable Gases (Stored as Gas):** Their critical temperature is *below* room temperature. 
    *   *Oxygen* (CT: -119°C) and *Air* (CT: -140.6°C).
*   **Liquifiable Gases (Stored as Liquid + Gas):** Their critical temperature is *above* room temperature.
    *   *Nitrous Oxide* (CT: 36.5°C) and *Carbon Dioxide* (CT: 31°C). They exist as liquids in equilibrium with their vapor phase inside the cylinder.

---

### Cylinder Specifications and Color Coding
*Note: Color coding varies geographically. It is vital to know both your local and international standards.*

| Gas | Physical State | Pressure (psi) | E-Cylinder Capacity | USA Color Code | International/India Color Code | Pin Index (PISS) |
| --- | --- | --- | --- | --- | --- | --- |
| **Oxygen** | Gas | 2000 | 625 - 660 L | Green | Black body, White shoulders | 2, 5 |
| **Nitrous Oxide** | Liquid + Gas | 745 - 760 | 1590 L | Blue | Blue | 3, 5 |
| **Medical Air** | Gas | 2000 | 625 L | Yellow | Grey body, Black & White shoulders | 1, 5 |
| **Carbon Dioxide** | Liquid + Gas | 750 | 1590 L | Gray | Grey | 2, 6 |
| **Heliox** | Gas | 2000 | Variable | Brown/Green | Black body, Brown & White shoulders | 2, 4 |
| **Entonox** (50% O2 / 50% N2O) | Liquid + Gas | 2000 | Variable | Blue/Green | Blue body, White shoulders | 7 |

*Memory Mnemonic for Pin Index Safety System (PISS):*
*   **Air** = **1** atmosphere of pressure $\rightarrow$ **1, 5**
*   **O**xygen = **2** atoms ($O_2$) $\rightarrow$ **2, 5**
*   **N**itrous Oxide = **3** syllables (Ni-trous Ox-ide) $\rightarrow$ **3, 5**

---

### Measuring Cylinder Contents
The **Bourdon Pressure Gauge** measures the pressure inside the cylinder. It contains a flexible coiled tube that straightens as pressure increases, moving a needle across a dial.

**The Oxygen Rule (Non-Liquifiable):**
Because oxygen is a compressed gas, the pressure gauge is *directly proportional* to the volume remaining.
*   Full tank = 2000 psi (approx. 660 L)
*   Half tank = 1000 psi (approx. 330 L)
*   *Calculation trick:* If you are running oxygen at 3 L/min, a half-full tank (330 L) will last you exactly 110 minutes!

**The Nitrous Oxide Rule (Liquifiable):**
Because $N_2O$ is stored as a liquid, the liquid continuously vaporizes to replace the gas you use. Therefore, the pressure gauge will falsely read a "full" **745 psi** as long as *any* liquid remains inside.
*   The pressure only begins to drop when all the liquid is exhausted. By this time, the cylinder is already **75% empty** (only about 400 L of gas remains).
*   *Clinical Pearl:* The **ONLY** reliable way to know how much $N_2O$ is left is to **weigh the cylinder** and subtract the "Tare Weight" (the weight of the empty cylinder stamped on the neck).

---

### High Pressure Safety Features
The high-pressure system is armed with multiple mechanical safeguards to prevent catastrophic operator error and equipment failure.

**1. Pin Index Safety System (PISS)**
Two metal pins on the machine's hanger yoke must perfectly align with two corresponding holes on the cylinder valve. This ensures you cannot accidentally attach a Nitrous Oxide cylinder to the Oxygen yoke. 

**2. Bodok Seal**
A non-combustible neoprene washer with a metal ring that sits between the cylinder valve and the yoke. It ensures a gas-tight, leak-proof seal. 
*Warning:* Never use more than one Bodok seal! Stacking washers can push the cylinder back far enough to defeat the Pin Index Safety System.

**3. Wood's Metal Plug (Pressure Relief Device)**
A fusible plug built into the cylinder valve made of a low-melting-point alloy (Bismuth, Lead, Tin, and Cadmium). If the operating room catches fire, the plug melts, safely venting the gas before the heat causes the cylinder's internal pressure to rise and trigger a ballistic explosion. It is also designed to rupture if pressures exceed 3300 psi to prevent overfilling.

**4. Filling Ratio (Density)**
To prevent liquid cylinders (like $N_2O$) from exploding due to thermal expansion, they are never filled to the brim. The filling ratio is the weight of the gas in the cylinder divided by the weight of water the cylinder could hold at 60°F. For Nitrous Oxide, it is strictly maintained at **68%**.

---

### The Yoke Assembly and High-Pressure Regulator
**Hanger Yoke Assembly**
This is the physical interface where the cylinder mounts to the machine. It contains:
*   The indexing pins (PISS)
*   The Bodok seal
*   A gas filter to trap debris
*   A **check valve** to prevent retrograde flow (prevents an empty cylinder from draining gas out of the machine, or transfilling from a full cylinder to an empty one).

**High-Pressure Regulator (First-Stage Pressure Reducing Valve)**
Cylinders deliver violent, wildly fluctuating pressures (up to 2000 psi). The high-pressure regulator drops this massive pressure down to a safe, constant working pressure of **45 to 60 psi** before it enters the intermediate pressure system.
*   *Crucial Design Feature:* The machine regulates cylinder pressure to slightly *below* the hospital central pipeline pressure (which runs at 50-60 psi). This ensures that if you accidentally leave your backup oxygen cylinder open, the machine will preferentially draw from the wall pipeline, saving your emergency cylinder for a true pipeline failure.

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
