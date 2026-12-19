---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 66
---

# Re-establishing Sodium and Potassium Gradients in Action Potential

### Re-establishing Sodium and Potassium Ionic Gradients After Action Potentials

#### The Ionic Shifts of an [[Action Potential]]
* During **depolarization**, there is a rapid influx of positively charged **sodium ions** (Na+) to the interior of the nerve or muscle fiber.
* During **repolarization**, there is a rapid efflux of positively charged **potassium ions** (K+) to the exterior of the fiber.
* While a single action potential causes only a minute shift in ion concentration that cannot be easily measured, the repetitive firing of thousands of impulses will eventually degrade the transmembrane concentration gradients.
* A large nerve fiber can transmit 100,000 to 50 million impulses before the concentration differences are depleted to the point where action potential conduction ceases.

#### The Role of the Na+-K+ Pump ([[Na+-K+ ATPase]])
To continue generating action potentials over time, the original resting concentration gradients must be restored. This "recharging" of the nerve fiber is accomplished by the **Na+-K+ ATPase** (commonly called the **Na+-K+ pump**).

* **Mechanism of Action:** The pump actively translocates ions across the [[cell membrane]] to return them to their original resting state.
* **Stoichiometry:** It moves **3 Na+ ions OUT** of the cell and **2 K+ ions INTO** the cell for every cycle.
* **Electrogenic Nature:** Because it moves a net of one positive charge to the exterior per cycle, the pump is *electrogenic* and contributes to maintaining the negative **[[resting membrane potential]]**.

> **Mnemonic:** **NOKIA**
> **N**a+ **O**ut, **K**+ **I**n, using **A**TP (3 Na+ go out, 2 K+ come in).

> [!warning] Diagram Alert
> Schematic representation of the Na+-K+ ATPase pump showing 3 Na+ ions being extruded from the intracellular fluid to the extracellular fluid, and 2 K+ ions entering the cell, fueled by the hydrolysis of 1 ATP molecule.

#### Importance of Energy Metabolism
* **[[Active Transport]] Requirement:** Because the pump moves ions against their steep concentration gradients, the "recharging" of the nerve fiber is a highly active metabolic process.
* **[[Adenosine Triphosphate]] (ATP):** The required energy is derived from the cleavage of ATP to ADP by the alpha subunit of the pump.
* **Heat Production:** The energy expenditure of the nerve fiber increases dramatically in proportion to the frequency of action potentials. This increased metabolic activity can be measured as an increase in heat production by the nerve fiber during periods of high-frequency stimulation.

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
