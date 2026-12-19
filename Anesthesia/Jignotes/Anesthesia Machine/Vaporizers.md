---
status: pending
tags: []
subject: Anesthesia
topic: Anesthesia Machine
up: 76
---

# Vaporizers

# Physics of Vaporization 

To understand how anesthesia vaporizers work, you must first grasp the core physics that govern the behavior of volatile anesthetics. 

*   **Vapor Pressure:** Molecules in a liquid are in constant motion. Surface molecules with sufficient kinetic energy escape into the gas phase. In a closed container, equilibrium is reached when the rate of evaporation equals the rate of condensation. The pressure exerted by the gas molecules bombarding the container walls at this equilibrium is the saturated vapor pressure. Vapor pressure is strictly dependent on temperature and the specific agent, not on atmospheric pressure. 
*   **Latent Heat of Vaporization:** Evaporating a liquid requires energy. The number of calories required to convert 1 gram of a liquid into a vapor at a constant temperature is the latent heat of vaporization. As liquid anesthetic vaporizes, it absorbs heat from the remaining liquid, causing its temperature to drop. This evaporative cooling lowers the vapor pressure and would reduce the vaporizer's output if heat were not supplied.
*   **Boiling Point:** This is the temperature at which a liquid's vapor pressure equals the atmospheric pressure.

# Classification and Types of Vaporizers

Vaporizers convert liquid anesthetics into a vapor and precisely add them to the fresh gas flow delivered to the patient. They are broadly classified by how they regulate gas flow and temperature. 

### 1. Measured-Flow Vaporizers (The Copper Kettle)
This is an older, obsolete design but forms the foundation for understanding vaporizer physics.
*   **Mechanism:** It uses a dedicated flowmeter to control the exact amount of carrier gas (usually oxygen) bubbled through the liquid anesthetic.
*   **Physics applied:** It uses copper because of its high specific heat (ability to absorb heat) and high thermal conductivity (ability to transfer heat rapidly), which maintains a constant temperature despite evaporative cooling.
*   **The Catch:** The gas exiting the kettle is fully saturated with anesthetic. Because the vapor pressure of volatile agents is much higher than what is clinically required, the operator must manually calculate and add diluting fresh gas flow to achieve a safe patient concentration. If the total gas flow drops but the kettle flow remains unchanged, the patient receives a massive, potentially fatal overdose.

### 2. Variable-Bypass Vaporizers (Plenum Vaporizers)
These are the standard modern vaporizers used for Halothane, Isoflurane, and Sevoflurane.
*   **Mechanism:** The total fresh gas flow entering the vaporizer is split. A small portion (usually <20%) is diverted into the vaporizing chamber (sump) where it flows over the liquid anesthetic and becomes completely saturated. The majority of the gas bypasses the sump completely.
*   **Splitting Ratio:** The concentration control dial determines the ratio of bypass gas to saturated gas. The two streams reunite at the outlet to deliver the precise dialed volume percent to the patient.
*   **Temperature Compensation:** Instead of relying on manual calculations, these vaporizers use a bimetallic strip or expansion element. As the liquid cools during vaporization, the bimetallic strip bends, automatically opening the valve to allow more fresh gas into the vaporizing chamber, perfectly offsetting the drop in vapor pressure.

### Variable-Bypass (Plenum) vs. Measured-Flow (Copper Kettle)

| Feature | Variable-Bypass / Plenum (Modern) | Measured-Flow / Copper Kettle (Obsolete) |
| --- | --- | --- |
| **Agent Specificity** | Agent-specific (calibrated for one drug) | Non-specific (can hold multiple agents) |
| **Dilution Control** | Automatic via the concentration control dial | Manual (operator must calculate total flow) |
| **Temperature Compensation** | Automatic (bimetallic strip) | Relies on the physical properties of copper; requires manual thermometer checks |
| **Vaporization Method** | Flow-over (gas flows over the liquid) | Bubble-through (gas bubbles up through liquid) |
| **Safety** | High (automatic compensation protects against flow changes) | Low (flow changes cause dangerous concentration spikes) |

### 3. The Desflurane Vaporizer (Tec 6)
Desflurane has extreme physical properties that make variable-bypass vaporizers completely useless and dangerous. 
*   **The Problem:** Desflurane's vapor pressure is 669-681 mm Hg at 20 degrees C, which is nearly 1 atmosphere. Its boiling point is 22.8 degrees C (73 degrees F), meaning it will literally boil at room temperature in the operating room. If placed in a normal variable-bypass vaporizer, it would boil uncontrollably, causing massive overdoses. It is also only one-fifth as potent as other agents, requiring massive amounts of vaporization and causing profound evaporative cooling.
*   **The Solution (Tec 6 Dual-Gas Blender):** The Tec 6 vaporizer is electrically heated and pressurized. 
*   **Mechanism:** It heats the desflurane sump to 39 degrees C, well above its boiling point, creating a pressurized environment of 2 atmospheres (1500 mm Hg). 
*   **Gas Flow:** *No fresh gas flows through the desflurane sump.* Instead, it acts as a dual-circuit gas blender. It injects pure, pressurized desflurane vapor directly into the fresh gas flow mixture based on the dial setting and the flow rate detected by internal sensors.
*   **Altitude Impact:** Unlike variable-bypass vaporizers, the Tec 6 *does not* automatically compensate for changes in barometric pressure. At high altitudes, the delivered volume percent remains the same, but the partial pressure (which dictates anesthetic depth) drops. You must manually increase the concentration dial at high altitudes.

### 4. Aladin Cassette Vaporizers
Used primarily in the Datex-Ohmeda Anesthesia Delivery Unit (ADU). 
*   **Mechanism:** It is a single, electronically controlled vaporizer. The bypass mechanism and central processing unit (CPU) are inside the anesthesia machine, while the actual liquid anesthetic sump is in a removable, interchangeable, magnetically coded cassette.
*   **Safety:** Because there are no bypass channels inside the cassette itself, liquid cannot escape into the bypass circuit if the cassette is tipped or carried upside down. If desflurane is used and room temperature exceeds its boiling point, a check valve closes to prevent retrograde flow, and the machine functions as a vapor injector.

# Vaporizer Safety Features

Modern vaporizers incorporate strict physical safeguards to prevent human error and machine malfunction.

*   **Agent-Specific Keyed Fillers:** Prevents filling a vaporizer with the wrong liquid. For example, putting highly potent Halothane into a Sevoflurane vaporizer would cause a lethal overdose due to its higher vapor pressure and potency.
*   **Vaporizer Interlock System:** A mechanism that physically prevents more than one vaporizer from being turned on at the exact same time, preventing mixed-agent delivery.
*   **Maximum Liquid Levels:** The filler port is strategically placed low on the vaporizer to prevent overfilling the vaporizing chamber. 
*   **Secured Mounting:** Modern vaporizers are bolted firmly to the manifold to prevent tipping. Tipping a variable-bypass vaporizer can flood the bypass chamber with liquid, resulting in the delivery of lethal anesthetic concentrations.
*   **Color Coding:** International standards assign a specific color to each anesthetic agent to prevent cognitive errors.

**Mnemonic to remember Vaporizer Color Codes:**
***Red Hot, Purple Ice, Yellow Sun, Deep Blue***
*   **Red** = **H**alothane
*   **Purple** = **I**soflurane
*   **Yellow** = **S**evoflurane
*   **Blue** = **D**esflurane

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
