---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 32
---

# Liquid Oxygen Tank

# Liquid Oxygen Tanks in Medical Gas Supply Systems

Liquid oxygen tanks are sophisticated storage solutions designed to supply medical-grade oxygen to large healthcare facilities. Medical oxygen itself is initially manufactured through the fractional distillation of liquefied air. By converting oxygen into a liquid state, hospitals can efficiently store massive quantities of the gas in a relatively small physical footprint.

### Core Physics and Principles

*   **The Critical Temperature Rule**: A fundamental law of physics dictates that a gas can only be compressed and stored as a liquid if it is maintained *below its critical temperature*. 
*   **Oxygen's Threshold**: The critical temperature for oxygen is **-119°C**. Therefore, liquid oxygen reservoirs are strictly required to maintain an internal environment colder than -119°C at all times.
*   **The Expansion Ratio**: The primary reason for utilizing liquid storage is the immense space-saving benefit. When converted, **1 mL of liquid oxygen expands to yield 840 mL of gaseous oxygen** at standard atmospheric pressure. 

### Structural Mechanism: The "Giant Thermos"

To keep the oxygen below its extreme critical temperature without constantly expending massive amounts of energy, the storage tank is engineered using thermodynamics similar to a standard **thermos flask**. 
*   **Vacuum Insulation**: The tank is constructed with multiple concentric layers. The space between these layers contains a vacuum. 
*   **Heat Conduction Blockade**: Because heat cannot easily conduct across a vacuum, ambient environmental heat is prevented from reaching the inner liquid chamber, keeping the oxygen in its chilled, liquefied state.

### Clinical and Logistical Applications

*   **Large Hospitals**: While small clinics might rely on compressed gas cylinders (H-cylinders or E-cylinders) connected via a manifold, liquid oxygen storage systems are far more economical and practical for large hospitals with high daily oxygen demands. 
*   **Disaster and Remote Medicine**: Because 1 mL of liquid yields 840 mL of gas, large volumes of oxygen can be transported in relatively small containers, making liquid oxygen exceptionally useful for remote medical locations, war zones, or disaster relief scenarios.
*   **Reserve Systems**: To safeguard against a catastrophic central failure, hospitals relying on liquid oxygen must always maintain a backup bank of compressed gas cylinders capable of providing at least one day's worth of oxygen requirements. 

### Mnemonic for Quick Recall
To remember the core concepts of liquid oxygen storage, remember it stays **I-C-E** cold:
*   **I** - **Insulated** like a thermos flask (uses a vacuum layer to prevent heat conduction).
*   **C** - **Critical** temperature must stay below **-119°C**.
*   **E** - **Expands** massively (1 mL liquid = 840 mL gas).

### Advantages and Disadvantages of Liquid Oxygen

| Category | Key Points |
| :--- | :--- |
| **Advantages** | <ul><li>**Highly Economical:** The most cost-effective oxygen source for large hospitals with high usage rates.</li><br><li>**Space Efficiency:** The 1:840 expansion ratio means a massive amount of oxygen can be stored in a relatively compact footprint.</li><br><li>**Logistical Utility:** Ideal for remote locations, war zones, and mass casualty/disaster scenarios due to the volume-to-size ratio.</li></ul> |
| **Disadvantages** | <ul><li>**High Initial & Maintenance Costs:** The specialized insulated tanks are expensive to install and require strict, ongoing maintenance.</li><br><li>**Evaporation Losses:** If the oxygen is not actively used, ambient heat can eventually cause vaporization, leading to pressure buildup and the venting of wasted gas to prevent explosions.</li><br><li>**Temperature Constraints:** Maintaining the necessary -119°C environment requires specialized engineering.</li></ul> |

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
