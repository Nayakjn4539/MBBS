---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 434
---

# Plasma Sterilization

### Overview and Principle
Plasma sterilization (commercially known as the STERRAD system) is a highly effective, low-temperature sterilization technique widely used in Hospital Infection Control.
*   **Active Agent:** It utilizes a 58% concentration of vaporized [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] (H2O2) gas.
*   **Plasma Generation:** The vaporized gas is exposed to electromagnetic radiation, typically in the form of radio waves or microwaves.
*   **Mechanism of Action:** The electromagnetic energy excites the gas molecules, creating a highly reactive plasma state containing toxic free hydroxyl radicals. These radicals cause rapid oxidative damage and lead to the **inhibition of microbial metabolism**, effectively destroying both vegetative cells and spores.

> [!warning] Diagram Alert
> flowchart demonstrating the generation of plasma from hydrogen peroxide using electromagnetic radiation and its oxidative action on bacterial cells

### Operating Conditions
*   **Temperature:** It operates as a cold sterilization method at **30°C to 40°C**.
*   **Advantage:** Because it avoids high heat, it is exceptionally well-suited for delicate items that would melt, warp, or degrade in a standard autoclave.

### Uses and Indications
Plasma sterilization is primarily indicated for moisture-sensitive and heat-sensitive medical devices. Common applications include:
*   Metallic instruments and delicate [[Enucleation#Surgical Instruments|surgical instruments]].
*   Hemodialyzers.
*   Various other heat-labile equipment used in patient care that cannot withstand high temperatures.

### Sterilization Control and Efficacy Testing
To ensure the sterilization cycle was successful, specific biological indicators are utilized. If the process is effective, these robust bacterial spores are completely destroyed.
*   **Primary Biological Indicator:** Spores of *Bacillus stearothermophilus*.
*   **Alternative Biological Indicator:** Spores of *Bacillus atrophaeus* (also historically referred to as *Bacillus subtilis subspecies niger*).

### Summary Table: Key Features of Plasma Sterilization

| Feature | Description |
| :--- | :--- |
| **Sterilant** | 58% vaporized hydrogen peroxide (H2O2) |
| **Energy Source** | Electromagnetic radiation (radio waves or microwaves) |
| **Temperature** | 30°C - 40°C (Cold sterilization process) |
| **Mechanism of Action** | Release of free radicals causing oxidative damage and inhibition of metabolism |
| **Main Indications** | Heat-sensitive surgical instruments, metallic instruments, and hemodialyzers |
| **Biological Indicator** | Spores of *Bacillus stearothermophilus* or *Bacillus atrophaeus* |

### Mnemonic to Remember Plasma Sterilization
**PLASMA**
*   **P** - **Peroxide** (uses vaporized hydrogen peroxide)
*   **L** - **Low temperature** (operates at 30°C - 40°C)
*   **A** - **Atrophaeus** (spores of *Bacillus atrophaeus* used as the biological indicator)
*   **S** - **STERRAD** (common commercial name for the system)
*   **M** - **Metabolism inhibition** (primary mechanism of action against microbes)
*   **A** - **Application** for heat-sensitive medical equipment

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
