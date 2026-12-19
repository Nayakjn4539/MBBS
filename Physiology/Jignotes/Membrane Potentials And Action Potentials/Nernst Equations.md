---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 62
---
# Nernst Equations

### **Nernst Equation and Equilibrium Potential**

The Nernst equation is a fundamental physiological formula used to describe the relationship between the diffusion potential and the ion concentration difference across a selectively permeable [[cell membrane]]. It is used to calculate the equilibrium potential (or Nernst potential) for a single ion.

The Nernst potential is defined as the exact electrical potential (electromotive force) across a membrane that opposes the net diffusion of a particular ion down its concentration gradient. 

#### **The General Nernst Equation**
The standard mathematical representation of the Nernst equation is:

$$E = \frac{RT}{FZ} \ln \frac{[Ion]_o}{[Ion]_i}$$

**Where:**
*   **$E$** = Equilibrium potential for the ion (in volts)
*   **$R$** = Universal gas constant (8.314 J/degree·mol)
*   **$T$** = Absolute temperature in Kelvin (typically 310 K at normal body temperature of 37°C)
*   **$F$** = Faraday constant (96,500 coulombs/mole of charge)
*   **$Z$** = Valency of the ion (e.g., +1 for $Na^+$ and $K^+$, -1 for $Cl^-$)
*   **$\ln$** = Natural logarithm
*   **$[Ion]_o$** = Extracellular concentration of the ion
*   **$[Ion]_i$** = Intracellular concentration of the ion

#### **Simplified Nernst Equation**
At a normal body temperature of 98.6°F (37°C), the constants $R$, $T$, and $F$ can be combined, and the natural logarithm ($\ln$) can be converted into a base-10 logarithm ($\log$). The equation for a univalent ion then simplifies to:

$$EMF (mV) = \pm 61 \times \log \frac{C_i}{C_o}$$

**Where:**
*   **$EMF$** = Electromotive force (in millivolts)
*   **$C_i$** = Concentration of the ion inside the cell
*   **$C_o$** = Concentration of the ion outside the cell
*   **$\pm$** = The sign of the potential is **positive (+)** if the ion is negative (like $Cl^-$) and **negative (-)** if the ion is positive (like $Na^+$ or $K^+$).

---

### **Physiological Application of the Nernst Equation**
The Nernst equation allows us to calculate the electrical force required to prevent the movement of specific ions across the neuronal membrane. 

> [!warning] Diagram Alert
> Flowchart illustrating the balance between chemical concentration gradient and electrical gradient across a semipermeable membrane leading to the Nernst equilibrium

#### **1. Potassium ($K^+$) Equilibrium Potential**
*   The intracellular concentration of $K^+$ is approximately 140 mEq/L, and the extracellular concentration is 4 mEq/L.
*   The ratio of $K^+$ inside to outside is 35:1.
*   Plugging this into the simplified equation: $EMF = -61 \times \log(35) = -94 \text{ mV}$.
*   If $K^+$ were the only ion determining the [[resting membrane potential]], the inside of the fiber would be exactly **-94 mV**.

#### **2. Sodium ($Na^+$) Equilibrium Potential**
*   The intracellular concentration of $Na^+$ is approximately 14 mEq/L, and the extracellular concentration is 142 mEq/L.
*   The ratio of $Na^+$ inside to outside is 0.1.
*   Plugging this into the simplified equation: $EMF = -61 \times \log(0.1) = +61 \text{ mV}$.
*   If $Na^+$ were the only ion determining the potential, the inside of the fiber would be **+61 mV**.

#### **Table: Equilibrium Potentials for Common Ions in Mammalian Neurons**

| Ion | Extracellular Concentration (mmol/L) | Intracellular Concentration (mmol/L) | Equilibrium Potential (mV) |
| :--- | :--- | :--- | :--- |
| **$Na^+$** | 150 | 15 | **+60 mV** |
| **$K^+$** | 5.5 | 150 | **-90 mV** |
| **$Cl^-$** | 125 | 9 | **-70 mV** |
| **$Ca^{2+}$** | 2.5 | $10^{-4}$ | **+130 mV** |

*Note: The actual resting membrane potential of a typical neuron is approximately **-70 mV**. This value is primarily dominated by $K^+$ diffusion through leak channels because the cell membrane is roughly 100 times more permeable to $K^+$ than to $Na^+$ at rest. The Goldman-Hodgkin-Katz equation is used to calculate the overall membrane potential when multiple ions are considered.*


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
