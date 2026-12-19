---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 63
---

# Goldman Equations

### Goldman Equation (Goldman-Hodgkin-Katz Equation)

The Goldman equation (also known as the Goldman-Hodgkin-Katz equation or Goldman Constant Field Equation) is a fundamental formula in neurophysiology used to calculate the overall [[resting membrane potential]] across a [[cell membrane]]. While the Nernst equation determines the equilibrium potential for a *single* ion, the Goldman equation calculates the actual [[membrane potential]] by accounting for the simultaneous concentration gradients and relative permeabilities of multiple ions.

#### The Mathematical Formula
In mammalian nerve fibers and muscle fibers, the three most important ions determining the membrane potential are sodium ions (Na⁺), potassium ions (K⁺), and chloride ions (Cl⁻). The equation is classically expressed at normal body temperature (37°C or 98.6°F) as:

$$ EMF \text{ (millivolts)} = -61 \times \log \left( \frac{C_{Na_i}P_{Na} + C_{K_i}P_{K} + C_{Cl_o}P_{Cl}}{C_{Na_o}P_{Na} + C_{K_o}P_{K} + C_{Cl_i}P_{Cl}} \right) $$

**Variables Explained:**
*   **EMF**: Electromotive force (the resulting membrane potential in millivolts).
*   **C**: Concentration of the specific ion.
*   **P**: Membrane permeability for the specific ion.
*   **i**: Inside the cell (intracellular).
*   **o**: Outside the cell (extracellular).

*Mnemonic for the Equation Structure:*
**"Cations are In-dependent, Anions are Out-siders"** 
When the equation uses the $-61 \times \log$ format, the **cations** (Na⁺, K⁺) have their **Inside (i)** concentrations in the *numerator* and **Outside (o)** concentrations in the *denominator*. Because chloride ions are negatively charged (anions), their positions are inverted—**Outside (o)** is in the *numerator*, and **Inside (i)** is in the *denominator*. 

> [!warning] Diagram Alert
> A side-by-side comparison of a cell membrane at rest showing high K+ permeability (many open K+ leak channels) versus a cell membrane during an action potential showing high Na+ permeability (many open voltage-gated Na+ channels), highlighting the shift in dominant ions for the Goldman equation.

#### Key Physiological Principles Derived from the Equation

1.  **Ion Importance:** The concentrations of sodium ions, potassium ions, and chloride ions are the primary drivers of the membrane potential. Other ions (like Ca²⁺) typically contribute far less to the baseline resting state in standard neurons.
2.  **Permeability Dictates Power:** The quantitative impact of any single ion on the overall voltage is directly proportional to its membrane permeability ($P$). 
    *   If a membrane has absolutely zero permeability to an ion, that ion's concentration gradient will mathematically cancel out of the equation and have zero effect on the membrane potential.
3.  **Charge Movement:** A positive ion gradient moving from inside the membrane to the outside leaves behind a net negative charge, causing electronegativity inside the cell membrane.
4.  **Dynamic Voltage Changes:** The Goldman equation dynamically shifts during cellular activity:
    *   **During the Resting State:** The cell membrane is approximately 100 times more permeable to K⁺ than to Na⁺. As a result, the value of the membrane potential (-70 to -90 mV) is heavily weighted toward the Nernst potential of K⁺ (-94 mV).
    *   **During an [[Action Potential]] (Depolarization):** Voltage-gated Na⁺ channels open rapidly, making the membrane highly permeable to Na⁺. The $P_{Na}$ value skyrockets, overriding K⁺, and the calculated membrane potential shifts rapidly toward the Na⁺ equilibrium potential (+61 mV), causing the classic overshoot of the action potential.

#### Comparison: Nernst Equation vs. Goldman Equation

| Feature | Nernst Equation | Goldman Equation |
| :--- | :--- | :--- |
| **Purpose** | Calculates the equilibrium potential for a **single specific ion**. | Calculates the total membrane potential across a membrane permeable to **multiple ions**. |
| **Permeability Factor** | Does not factor in membrane permeability (assumes the membrane is 100% permeable to the ion in question). | Heavily depends on the relative membrane permeability ($P$) of each individual ion. |
| **Clinical Use** | Used to find the theoretical voltage where net movement of a specific ion stops. | Used to determine the actual physiological voltage of a cell at any given moment (rest or excitation). |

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
