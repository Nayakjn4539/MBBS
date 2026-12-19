---
status: pending
tags: []
subject: Biochemistry
topic: Principles Of Thermodynamics
up: 16
---

# Free energy

### Gibbs Free Energy ($ \Delta G $) in Bioenergetics

Bioenergetics (biochemical thermodynamics) is the quantitative study of energy transductions and changes occurring within living cells. The concept of Gibbs Free Energy is the central pillar of Thermodynamics in biological systems, allowing the prediction of the direction, feasibility, and equilibrium state of chemical reactions.

#### 1. Definition and The Gibbs Equation
Gibbs Free Energy (represented as $G$) is defined as the portion of total energy in a system that is available for doing useful work at a constant temperature and pressure. 

The change in free energy ($ \Delta G $) during a reaction is determined by the Enthalpy and Entropy of the system, mathematically expressed by the **Gibbs Free Energy Equation**:

**$ \Delta G = \Delta H - T\Delta S $**

*   **$ \Delta G $ (Change in Free Energy):** Energy available to do work.
*   **$ \Delta H $ (Change in Enthalpy):** The heat content of the system, reflecting the number and kinds of chemical bonds broken and formed.
*   **$ T $ (Absolute Temperature):** Measured in Kelvin (K = 273 + °C).
*   **$ \Delta S $ (Change in Entropy):** A quantitative expression for the randomness or degree of disorder in the system.

> **Mnemonic to remember the Gibbs Equation:**
> **G**ood **H**eroes **T**ake **S**teps
> **G** = **H** - **T** **S** ($ \Delta G = \Delta H - T\Delta S $)

#### 2. Types of Reactions Based on $ \Delta G $
The sign and magnitude of $ \Delta G $ determine the spontaneity of a Biochemical Reaction.

*   **Negative $ \Delta G $ ($ \Delta G < 0 $):** The reaction releases free energy and proceeds spontaneously. These are termed **Exergonic Reactions**. If the magnitude is very large, the reaction essentially goes to completion and is considered irreversible.
*   **Positive $ \Delta G $ ($ \Delta G > 0 $):** The reaction requires an input of free energy to proceed. These are termed **Endergonic Reactions**. They do not occur spontaneously.
*   **Zero $ \Delta G $ ($ \Delta G = 0 $):** The system is at **Chemical Equilibrium**, meaning there is no net flow of energy or matter in either direction.

| Feature | Exergonic Reactions | Endergonic Reactions |
| :--- | :--- | :--- |
| **Free Energy ($ \Delta G $)** | Negative ($ \Delta G < 0 $) | Positive ($ \Delta G > 0 $) |
| **Spontaneity** | *Spontaneous* | *Non-spontaneous* |
| **Energy Exchange** | Releases energy | Consumes energy |
| **Metabolic Role** | Typical of [[Glutamic acid#Catabolism\|Catabolism]] (degradation of fuel) | Typical of Anabolism (biosynthesis) |
| **Thermodynamic Favorability** | Favorable | Unfavorable |

> [!warning] Diagram Alert
> A reaction coordinate diagram comparing the free energy levels of reactants and products in exergonic versus endergonic reactions

#### 3. Standard Free Energy Change ($ \Delta G^{0'} $)
Because cellular conditions are rarely standard, biochemists define a **Standard Free Energy Change** ($ \Delta G^{0'} $ or simply $ \Delta G^0 $) under strict biochemical standard conditions:
*   Concentration of all reactants and products is **1.0 Molar (1 M)**.
*   Temperature is **298 K (25°C)**.
*   pH is exactly **7.0** ($ [H^+] $ is $ 10^{-7} M $).
*   Concentration of water is **55.5 M**, and $ Mg^{2+} $ (often a required cofactor) is **1 mM**.

**Relationship with Equilibrium Constant ($ K_{eq} $):**
The standard free energy change is directly related to the Equilibrium Constant of a reaction by the following formula:
**$ \Delta G^{0'} = -RT \ln K_{eq} $**
*(Where R is the gas constant, 1.987 cal/mol or 8.315 J/mol·K)*.
*   If $ K_{eq} > 1 $, $ \Delta G^{0'} $ is negative (reaction proceeds forward).
*   If $ K_{eq} < 1 $, $ \Delta G^{0'} $ is positive (reaction proceeds in reverse).

#### 4. Actual Free Energy Change ($ \Delta G $)
In living cells, actual concentrations of reactants and products are rarely 1 M. The actual free-energy change depends on the real-time concentrations of substrates and products, expressed as:
**$ \Delta G = \Delta G^{0'} + RT \ln \frac{[Products]}{[Reactants]} $**
*Clinical Pearl:* This equation explains why a reaction with a positive $ \Delta G^{0'} $ can still proceed in the forward direction *in vivo* if the concentration of the substrate is kept extremely high or if the product is continuously and rapidly removed.

#### 5. Additive Nature and Coupling of Reactions
A fundamental principle of Bioenergetics is that standard free-energy changes are **additive**. 
*   **Sequential Additivity:** If reaction A $\rightarrow$ B has a $ \Delta G_1 $ and B $\rightarrow$ C has a $ \Delta G_2 $, the overall reaction A $\rightarrow$ C has a $ \Delta G_{total} = \Delta G_1 + \Delta G_2 $.
*   **Reaction Coupling:** Living systems couple thermodynamically unfavorable (Endergonic Reactions) with highly favorable (Exergonic Reactions) to drive biological processes. 

**Role of [[Adenosine Triphosphate]] (ATP):**
Adenosine Triphosphate serves as the universal *energy currency* of the cell. The hydrolysis of ATP to ADP and Pi is highly exergonic ($ \Delta G^{0'} \approx -30.5 $ kJ/mol or -7.3 kcal/mol). 
*   *Example:* The phosphorylation of glucose to glucose-6-phosphate is normally endergonic ($ \Delta G^{0'} = +13.8 $ kJ/mol) and cannot occur spontaneously.
*   However, by coupling it to the hydrolysis of ATP ($ \Delta G^{0'} = -30.5 $ kJ/mol), the overall net reaction becomes highly exergonic ($ \Delta G^{0'} = -16.7 $ kJ/mol), driving the pathway forward.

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
