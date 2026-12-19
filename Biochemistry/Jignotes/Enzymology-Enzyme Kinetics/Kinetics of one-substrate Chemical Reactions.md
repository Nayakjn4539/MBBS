---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 116
---
# Kinetics of one-substrate Chemical Reactions

### Basic Concepts of [[Enzymes#Enzyme Kinetics|Enzyme Kinetics]]

**Enzyme Kinetics** involves the quantitative measurement of the rates of enzyme-catalyzed reactions and the systematic study of factors that affect these rates. 
* **Initial velocity ($V_0$)**: The reaction rate measured immediately after mixing the [[Enzyme|enzyme]] and substrate, when the concentration of the reaction product is virtually zero. This prevents the reverse reaction from complicating the kinetic analysis.
* **Reaction velocity ($V$)**: The rate of change of substrate to product per unit time. It is directly proportional to the concentration of reacting molecules.

### The Michaelis-Menten Model

Leonor Michaelis and Maude Menten proposed a simple mathematical model that accounts for the kinetic properties of many enzymes.

1. **Reaction Model**: The enzyme ($E$) reversibly combines with its substrate ($S$) to form an enzyme-substrate complex ($ES$), which then yields the product ($P$) and regenerates the free enzyme.
   * $E + S \rightleftharpoons ES \rightarrow E + P$
2. **[[Michaelis-Menten theory|Michaelis-Menten Equation]]**: Describes how initial reaction velocity ($V_0$) varies with substrate concentration ($[S]$).
   * **$V_0 = \frac{V_{max}[S]}{K_m + [S]}$**

> [!warning] Diagram Alert
> A hyperbolic curve plotting initial velocity V0 on the Y-axis against substrate concentration S on the X-axis illustrating Vmax and the derivation of Km at half Vmax

### Essential Kinetic Parameters

* **Maximal Velocity ($V_{max}$)**:
  * The maximum rate of reaction achieved when all active sites on the enzyme molecules are saturated with the substrate.
  * Represents the maximum catalytic capacity of the enzyme.
* **Michaelis Constant ($K_m$)**:
  * Defined as the substrate concentration at which the reaction velocity is exactly half of the maximal velocity ($\frac{1}{2} V_{max}$).
  * **Significance**: $K_m$ is an indicator of the enzyme affinity for its substrate.
  * *Inverse Relationship*: The lower the numerical value of $K_m$, the higher the affinity of the enzyme for the substrate (because a lower concentration of substrate is needed to reach 50% saturation).
  * *Mnemonic*: **Low $K_m$** = **L**oves **M**olecules (High Affinity) / **High $K_m$** = **H**ardly **K**atches (Low Affinity).
* **Turnover Number ($k_{cat}$ or Catalytic Constant)**:
  * The number of substrate molecules converted into product per enzyme molecule per unit time, when the enzyme is fully saturated.
  * $V_{max} = k_{cat} \times [E_{total}]$
* **Catalytic Efficiency ($k_{cat}/K_m$)**:
  * A measure that combines affinity and catalytic ability, serving to compare the efficiency of different enzymes or the turnover of different substrates by the same enzyme.

### Effect of Substrate Concentration on Reaction Order

Depending on the substrate concentration relative to the $K_m$, the kinetics of the reaction will shift:

* **At Low Substrate Concentration ($[S] \ll K_m$)**:
  * The velocity is directly proportional to the substrate concentration.
  * The reaction exhibits **First-order kinetics**.
* **At High Substrate Concentration ($[S] \gg K_m$)**:
  * The velocity reaches its maximum ($V_{max}$) and becomes independent of further increases in substrate concentration.
  * The reaction exhibits **Zero-order kinetics** (the enzyme active sites are completely saturated).

### The Lineweaver-Burk Plot (Double Reciprocal Plot)

Because the Michaelis-Menten Equation gives a hyperbolic curve, estimating the exact $V_{max}$ at high substrate concentrations is difficult. Taking the reciprocal of both sides of the equation yields the **Lineweaver-Burk equation**, which plots as a straight line $y = mx + c$.

* **Equation**: $\frac{1}{V_0} = \frac{K_m}{V_{max}[S]} + \frac{1}{V_{max}}$

| Graphical Feature | Mathematical Representation | Practical Significance |
| :--- | :--- | :--- |
| **Y-intercept** | $1/V_{max}$ | Used to determine the exact maximal velocity. |
| **X-intercept** | $-1/K_m$ | Used to determine the exact Michaelis constant. |
| **Slope** | $K_m/V_{max}$ | Demonstrates the relationship between affinity and maximal capacity. |

> [!warning] Diagram Alert
> Lineweaver-Burk double reciprocal plot showing a straight line with the Y-intercept labeled as 1/Vmax and the X-intercept labeled as -1/Km

**Clinical Utility of the Double Reciprocal Plot:**
The Lineweaver-Burk plot is primarily used to differentiate the mechanisms of **[[Mechanism of Drug Action - Enzynmes|enzyme inhibition]]** in pharmacology and toxicology:
* **[[Competitive inhibition]]**: Intersects the Y-axis at the same point (same $V_{max}$) but the X-intercept moves closer to zero (higher apparent $K_m$).
* **Noncompetitive inhibition**: Intersects the X-axis at the same point (same $K_m$) but the Y-intercept moves further from zero (lower apparent $V_{max}$).
* **[[Uncompetitive inhibition]]**: Produces parallel lines with a decrease in both $V_{max}$ and $K_m$.


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
