---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 53
---

# Osmotic Pressure

Osmotic pressure is the exact amount of pressure required to stop [[osmosis]] (the net movement of water) across a semipermeable membrane. It is the driving force that dictates water distribution between the [[Chemical acid-base buffer systems|intracellular fluid]] (ICF) and [[extracellular fluid]] (ECF) compartments.

> [!warning] Diagram Alert
> Two fluid compartments separated by a semipermeable membrane, showing water molecules moving from the compartment with pure water into the compartment with solute, and a piston applying hydrostatic pressure to stop the movement, illustrating osmotic pressure.

#### Principle of Particle Number vs. Mass
The magnitude of osmotic pressure is determined strictly by the **number of osmotically active particles** per unit volume of fluid, *not* by the mass of the particles. 
* According to physical principles, each particle in a solution (regardless of mass) exerts the same average kinetic energy ($k = \frac{mv^2}{2}$) against the membrane. 
* Large particles move at slower velocities, while smaller particles move at higher velocities, balancing out to exert the exact same amount of pressure per particle.

#### Osmoles, Osmolality, and Osmolarity
Because osmotic pressure depends on the number of particles, concentrations are expressed in terms of **osmoles**.
* **One osmole**: Equal to 1 mole (gram-molecular weight) of undissociated solute particles. 
* **Dissociation**: If a molecule dissociates in water, the number of osmoles multiplies. For example, 1 mole of [[glucose]] (which does not dissociate) equals 1 osmole, whereas 1 mole of sodium chloride (which dissociates into $Na^+$ and $Cl^-$) equals 2 osmoles.

| Term | Definition | Clinical Note |
| :--- | :--- | :--- |
| **Osmolality** | Number of osmoles per *kilogram of water*. | Preferred in precise physiological calculations because it is temperature-independent. |
| **Osmolarity** | Number of osmoles per *liter of solution*. | Used more commonly in clinical practice; practically synonymous with osmolality in dilute biological fluids. |

#### Quantitative Values of Osmotic Pressure
At normal body temperature (37°C or 98.6°F), the relationship between osmolar concentration and osmotic pressure is highly predictable:
* **1 osmole/L** = 19,300 mm Hg osmotic pressure.
* **1 mOsm/L** = 19.3 mm Hg osmotic pressure.

**Calculating Body Fluid Pressure:**
* The normal osmolality of human body fluids is approximately **300 mOsm/kg**.
* **Calculated Pressure:** 300 mOsm/L × 19.3 mm Hg = **5790 mm Hg**.
* **Measured Pressure:** The actual measured osmotic pressure of body fluids averages about **5500 mm Hg**. 
* *Why the difference?* Because ions in body fluids (like $Na^+$ and $Cl^-$) exert interionic attraction, restricting their independent movement. Therefore, the actual osmotic pressure is only about **0.93 times** the calculated value.

#### Effective Osmotic Pressure and the Reflection Coefficient
Not all solutes can exert a sustained osmotic pressure. For a solute to drive fluid movement, it must be restricted from freely crossing the cell membrane. This is quantified by the **reflection coefficient** ($\sigma$).
The formula for effective osmotic pressure ($\Pi_{eff}$) is:
**$\Pi_{eff} = \sigma nCRT$**

* **$\sigma = 1$ (Effective osmole)**: The membrane is completely impermeable to the solute (e.g., [[sucrose]], intracellular proteins, or $Na^+$ due to the $Na^+/K^+$ pump). It exerts full osmotic pressure.
* **$\sigma = 0$ (Ineffective osmole)**: The solute freely permeates the membrane (e.g., urea). It exerts zero effective osmotic pressure because it simply diffuses across to equalize its own concentration.
* **$0 < \sigma < 1$**: The solute is partially permeable and exerts a fraction of its potential osmotic pressure.

#### Tonicity and Cell Volume
Tonicity describes the osmolality of a solution *relative to plasma* and specifically dictates how a solution affects cell volume.

* **Isotonic solution**: Has the same effective osmotic pressure as plasma. Cells placed in this solution neither shrink nor swell.
    * *Examples:* 0.9% sodium chloride (normal saline), 5% glucose (dextrose) initially. Note that 5% glucose becomes hypotonic as cells rapidly metabolize the glucose.
* **Hypotonic solution**: Has a lower effective osmotic pressure than plasma. Water diffuses into the cells, causing them to swell.
* **Hypertonic solution**: Has a higher effective osmotic pressure than plasma. Water diffuses out of the cells, causing them to shrink.

> **Mnemonic for Tonicity:**
> * **Hypo**tonic = Cells swell like a **Hippo**potamus.
> * **Hyper**tonic = Kids get hyper and run **out** (water leaves the cell, causing it to shrink).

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
