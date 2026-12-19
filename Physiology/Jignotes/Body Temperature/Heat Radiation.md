---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 784
---

# Heat Radiation

### Overview of Heat Radiation
Heat radiation is the transfer of thermal energy by infrared electromagnetic radiation from one object to another that is at a different temperature, occurring completely without direct physical contact between the two objects. 

*   All objects that are not at absolute zero temperature emit these electromagnetic rays.
*   The human body continuously radiates heat rays in all directions into its environment.
*   Simultaneously, heat rays are radiated from the walls of rooms and other surrounding objects toward the body.

### Mechanism of Net Heat Exchange
The direction of net heat transfer depends entirely on the thermal gradient between the body and its environment.
*   **Net Heat Loss:** If the body temperature is higher than the temperature of the surroundings, a greater quantity of heat is radiated from the body than is absorbed by it, resulting in cooling.
*   **Net Heat Gain:** When the environmental temperature exceeds the body temperature, heat is transferred to the individual, thereby increasing the body's overall heat load.

### Contribution to Overall Heat Loss
Along with conduction and convection, heat radiation is a major mechanism for dissipating heat when the ambient temperature is lower than the core body temperature.
*   At a normal room temperature (around 21°C), radiation and conduction collectively account for approximately 70% of the total body heat loss.

> [!warning] Diagram Alert
> diagram showing the human body radiating infrared electromagnetic waves towards cooler room walls, and receiving radiation from a heat source like the sun or a fire

### Environmental and Clinical Significance
*   **The "Cold Wall" Effect:** Because of heat radiation, an individual can feel chilly in a room with cold walls even if the ambient air is relatively warm. The body rapidly radiates heat directly to the colder surfaces.
*   **Environmental Warming:** Radiant heat from a fire or a radiant lamp provides significant warming to the body. On a cold but sunny day, heat from the sun that is reflected off bright objects (like snow) exerts an appreciable warming effect.
*   **Radiative hyperthermia:** Prolonged exposure to intense environmental heat sources (such as the scorching sun in arid deserts or the heat from large furnaces) can lead to severe [[hyperthermia]] due to excessive radiation of heat from the environment directly to the body.

### Role of Clothing in Radiant Heat Transfer
Clothing provides a crucial barrier that modulates the transfer of radiant heat and influences [[thermoregulation]].
*   **Color Dynamics:** Dark clothes readily absorb radiated heat, making them warmer in sunlight, whereas light-colored clothes reflect radiant heat back to the exterior.
*   **Protective Function:** The most effective defense against radiative hyperthermia is to wear loose, white clothing. This strategically screens the body from environmental heat radiation while simultaneously allowing air movement underneath to facilitate convection and evaporation.

| Clothing Type | Effect on Heat Radiation | Clinical/Practical Use |
| :--- | :--- | :--- |
| **Dark clothes** | Absorbs radiated heat | Recommended for heat retention in cold, sunny environments. |
| **Light-colored clothes** | Reflects radiated heat | Recommended for preventing radiative hyperthermia in hot environments by screening environmental heat. |

**Mnemonic for Heat Loss Mechanisms:**
*Remember the 4 ways you lose heat: **R**eally **C**ool **C**ats **E**vaporate!*
*   **R**adiation (infrared electromagnetic radiation without contact)
*   **C**onduction (Direct physical contact)
*   **C**onvection (Air or fluid movement across the skin)
*   **E**vaporation (Sweat turning into vapor)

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
