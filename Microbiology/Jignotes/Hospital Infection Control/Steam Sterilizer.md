---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 432
---

# Steam Sterilizer

### Steam Sterilizer (Autoclave)

An `Autoclave is a highly effective apparatus used for sterilization by moist heat under pressure, widely utilized in hospital infection control and microbiology laboratories.

#### Principle and Mechanism of Action

- **Pressure-Temperature Relationship:** The `Autoclave` functions similar to a pressure cooker and follows the general laws of gases. Water boils when its vapor pressure equals that of the surrounding `atmospheric pressure. When the pressure inside a closed vessel increases, the temperature at which water boils also increases.
- **Microbial Destruction:** Saturated steam at temperatures above 100°C has a significantly better killing power than dry heat. The increased temperature and moisture rapidly cause the denaturation and coagulation of `bacterial protein, effectively destroying all vegetative bacteria and highly resistant [[Spores#Bacterial Spores|bacterial spores]].

#### Standard Operating Parameters

The exposure time is inversely proportional to the temperature and pressure utilized. The standard holding times and temperatures include:

- **Most Common Setting:** 121°C for 15 minutes at a pressure of 15 pounds per square inch (psi).
- **Alternative Settings:**
  - 126°C for 10 minutes at 20 psi.
  - 133°C for 3 minutes at 30 psi.
- **For `Prions:** Prions are exceptionally resistant and require autoclaving at 134°C–138°C for 18 minutes to ensure complete inactivation.

#### Components of an Autoclave

Modern autoclaves can be horizontal or vertical. The typical structure consists of:

- A cylinder made of gunmetal or stainless steel within a supporting iron case.
- A **steam jacket** (water compartment).
- An airtight lid fastened by screw clamps and sealed with an asbestos washer.
- A `discharge tap for the removal of air and steam.
- A `pressure gauge to set and monitor pressure.
- A `safety valve to remove excess steam and prevent explosions.
- An electrical heater attached to the jacket to heat the water.

> [!warning] Diagram Alert
> schematic diagram of a horizontal or vertical autoclave highlighting the steam jacket, pressure chamber, pressure gauge, safety valve, discharge tap, and electrical heater

#### Standard Operating Procedure

1.  **Preparation:** Fill the cylinder with sufficient water and place the material to be sterilized on the internal tray.
2.  **Air Displacement:** Close the lid but keep the `discharge tap` open. Turn on the heater. As water boils, the steam-air mixture is allowed to escape completely (can be tested by leading the escaping mixture into a pail of water; bubbling stops when all air is displaced).
3.  **Pressurization:** Close the `discharge tap`. The steam pressure rises inside until it reaches the desired set level (e.g., 15 psi). The `safety valve` regulates the pressure.
4.  **Holding Period:** Once 15 psi is reached, count the holding period of 15 minutes.
5.  **Cooling:** Stop the heating and allow the `Autoclave` to cool until the `pressure gauge` indicates that the internal pressure equals the `atmospheric pressure`.
6.  **Opening:** Slowly open the `discharge tap` to allow air to enter, then open the lid and remove the sterilized materials.

#### Uses and Indications

The `Autoclave` is the method of choice for sterilizing items that can withstand high temperatures and moisture.

- [[Enucleation#Surgical Instruments|Surgical instruments]] (except those with sharp edges that may blunt).
- `Culture media containing water.
- Hospital linen, dressings, and `sutures.
- Aqueous solutions and water.
- Autoclavable `plastic containers, plastic tubes, and pipette tips.
- Glassware that is autoclave-resistant.
- Decontamination of `biohazardous waste before disposal.

#### Precautions

- **Do not overload:** Materials should be arranged to ensure the free circulation of steam inside the chamber.
- **Dryness:** Materials placed inside should be perfectly dry.
- **Packaging:** Test tubes and flasks should be fitted with cotton plugs; petri dishes and pipettes should be wrapped in paper.

#### Sterilization Control (Efficacy Testing)

To ensure the autoclave is functioning properly and achieving true sterilization, three types of controls are routinely used:

| Type of Indicator        | Specific Example                                                                | Interpretation/Mechanism                                                                                                                                                                                    |
| :----------------------- | :------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Biological Indicator** | `Geobacillus stearothermophilus spores (formerly _Bacillus stearothermophilus_) | Considered the best indicator. Spores are kept in an envelope inside the autoclave. After the cycle, the strip is incubated at 55°C for 5 days. Complete absence of growth indicates proper sterilization. |
| **Chemical Indicator**   | `Browne's tube (Tube No. 1)                                                     | Contains a red solution that turns green when exposed to 121°C for 15 minutes.                                                                                                                             |
| **Chemical Indicator**   | `Bowie-Dick tapes (Autoclave tapes)                                             | Tape applied to packages changes color upon exposure to adequate heat and pressure.                                                                                                                        |
| **Physical Indicator**   | `Thermocouple & Temperature chart recorder                                      | Directly records the temperature inside the chamber via a potentiometer.                                                                                                                                  |

> **Mnemonic:** For remembering the standard parameters of the autoclave, remember the sequence **"15-15-121"** (Like a PIN code):
> **15** psi pressure
> **15** minutes duration
> **121**°C temperature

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
