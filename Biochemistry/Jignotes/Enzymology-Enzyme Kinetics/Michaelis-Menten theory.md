---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 113
---
# Michaelis-Menten theory

### Overview of Michaelis-Menten Theory

The Michaelis-Menten theory is a fundamental model of [[Michaelis-Menten theory|enzyme kinetics]] that explains how the rate of single-substrate, enzyme-catalyzed reactions depends on the concentration of the substrate. 

The theory is based on a simple two-step reaction model:
1. The free enzyme ($E$) reversibly combines with the substrate ($S$) to form an enzyme-substrate complex ($ES$).
2. The $ES$ complex then breaks down, usually irreversibly under initial conditions, to yield the product ($P$) and regenerate the free [[Enzyme|enzyme]] ($E$).

**Reaction Model:**
$E + S \xrightleftharpoons[k_{-1}]{k_1} ES \xrightarrow{k_2} E + P$

*Where:*
*   **$k_1$**: Rate constant for the formation of the $ES$ complex.
*   **$k_{-1}$**: Rate constant for the dissociation of the $ES$ complex back to $E$ and $S$.
*   **$k_2$** (also known as **$k_{cat}$**): Rate constant for the catalytic breakdown of $ES$ to form product $P$.

> [!warning] Diagram Alert
> Graph of Initial Velocity (V0) versus Substrate Concentration [S] showing a rectangular hyperbola, demonstrating the asymptotic approach to Vmax and pinpointing Km at exactly half of Vmax

---

### Core Assumptions of the Michaelis-Menten Model

The mathematical derivation of the Michaelis-Menten equation relies on three critical assumptions:

1. **Steady-State Assumption (Briggs-Haldane Modification):**
   *   During the initial phase of the reaction, the concentration of the $ES$ complex remains constant. 
   *   The rate of $ES$ formation equals the rate of $ES$ breakdown ($d[ES]/dt = 0$).
2. **Initial Velocity ($V_0$) Assumption:**
   *   Reaction rates are measured immediately after mixing $E$ and $S$. 
   *   At this early stage, the concentration of product ($[P]$) is negligible, so the reverse reaction ($P + E \rightarrow ES$) is ignored.
3. **Substrate Concentration Assumption:**
   *   The total substrate concentration ($[S]$) is far greater than the total enzyme concentration ($[E_t]$). 
   *   Therefore, the amount of substrate bound to the enzyme at any given time is negligible, and free $[S]$ is roughly equal to total $[S]$.

---

### Derivation of the Michaelis-Menten Equation

The derivation uses the steady-state assumption to express the initial velocity ($V_0$) in terms of measurable parameters ($[S]$, $V_{max}$, and $K_m$).

**Step 1: Define the rates of $ES$ formation and breakdown.**
*   **Rate of $ES$ formation** = $k_1[E][S]$
*   **Rate of $ES$ breakdown** = $k_{-1}[ES] + k_2[ES]$

**Step 2: Apply the steady-state assumption.**
Since the formation rate equals the breakdown rate:
$k_1[E][S] = (k_{-1} + k_2)[ES]$

**Step 3: Isolate the rate constants to define the Michaelis Constant ($K_m$).**
Rearrange the equation to group the rate constants on one side:
$\frac{[E][S]}{[ES]} = \frac{k_{-1} + k_2}{k_1}$
The ratio of these rate constants is defined as **$K_m$**:
$K_m = \frac{k_{-1} + k_2}{k_1}$
Thus, we can write:
$[ES] = \frac{[E][S]}{K_m}$

**Step 4: Express free enzyme $[E]$ in terms of total enzyme $[E_t]$.**
The total enzyme concentration ($[E_t]$) is the sum of free enzyme and bound enzyme:
$[E_t] = [E] + [ES] \implies [E] = [E_t] - [ES]$
Substitute this into the equation from Step 3:
$[ES] = \frac{([E_t] - [ES])[S]}{K_m}$

**Step 5: Solve for $[ES]$.**
Multiply both sides by $K_m$:
$K_m[ES] = [E_t][S] - [ES][S]$
Group the $[ES]$ terms together:
$K_m[ES] + [ES][S] = [E_t][S]$
Factor out $[ES]$:
$[ES](K_m + [S]) = [E_t][S]$
$[ES] = \frac{[E_t][S]}{K_m + [S]}$

**Step 6: Define Initial Velocity ($V_0$) and Maximal Velocity ($V_{max}$).**
The rate of product formation is proportional to the concentration of the $ES$ complex:
$V_0 = k_2[ES]$
Multiply both sides of the equation from Step 5 by $k_2$:
$k_2[ES] = \frac{k_2[E_t][S]}{K_m + [S]}$
Since Maximal Velocity ($V_{max}$) occurs when all enzyme active sites are saturated ($[ES] = [E_t]$), we define $V_{max} = k_2[E_t]$.
Substituting $V_0$ and $V_{max}$ into the equation gives the final **Michaelis-Menten Equation**:

**$$V_0 = \frac{V_{max}[S]}{K_m + [S]}$$**

---

### Understanding the Variables

| Variable | Definition | Significance |
| :--- | :--- | :--- |
| **$V_0$** | Initial reaction velocity | Rate of product formation before substrate depletion or product inhibition occurs. |
| **$V_{max}$** | Maximal Velocity | The theoretical maximum rate of the reaction when all enzyme active sites are fully saturated with substrate. It reflects the catalytic efficiency of the enzyme. |
| **$K_m$** | Michaelis constant | Mathematically defined as the substrate concentration at which the reaction velocity is exactly half of $V_{max}$ ($V_0 = V_{max}/2$). |
| **$[S]$** | Substrate concentration | The molar concentration of the reacting molecule. |

---

### Clinical and Biochemical Significance of $K_m$

The $K_m$ value is considered the "signature" of a specific enzyme-substrate pair. It provides a measure of the affinity of the enzyme for its substrate.

*   **Low $K_m$ (Small numerical value):** Indicates a **high affinity** of the enzyme for the substrate. Only a small concentration of substrate is required to achieve half-maximal velocity. (e.g., [[Hexokinase]] has a very low $K_m$ for glucose, allowing it to function optimally even in fasting states when blood glucose is low).
*   **High $K_m$ (Large numerical value):** Indicates a **low affinity** of the enzyme for the substrate. A high concentration of substrate is required to reach half-maximal velocity. (e.g., [[Glycolysis|Glucokinase]] has a high $K_m$ for glucose and acts efficiently only when blood glucose levels are high, such as after a meal).

> **Mnemonic:** **"Low Key, High Affection"** 
> A **Low K**m indicates **High Aff**inity for the substrate.

---

### Effect of Substrate Concentration on Reaction Kinetics

The Michaelis-Menten equation demonstrates how enzyme kinetics shift based on substrate availability relative to the $K_m$:

1.  **When $[S] \ll K_m$ (Low Substrate Concentration):**
    *   The term $[S]$ in the denominator becomes negligible.
    *   The equation simplifies to: $V_0 \approx \frac{V_{max}[S]}{K_m}$
    *   **Kinetics:** The reaction follows **First-order kinetics**, meaning the velocity is directly proportional to the substrate concentration.
2.  **When $[S] \gg K_m$ (High Substrate Concentration):**
    *   The term $K_m$ in the denominator becomes negligible.
    *   The equation simplifies to: $V_0 \approx \frac{V_{max}[S]}{[S]} = V_{max}$
    *   **Kinetics:** The reaction follows **Zero-order kinetics**. The enzyme is saturated, and the velocity is independent of further increases in substrate concentration.
3.  **When $[S] = K_m$:**
    *   The equation becomes: $V_0 = \frac{V_{max}[S]}{[S] + [S]} = \frac{V_{max}[S]}{2[S]} = \frac{V_{max}}{2}$
    *   **Conclusion:** This mathematically proves the definition that $K_m$ is the substrate concentration at $1/2 V_{max}$.

---

### Linear Transformation: The Lineweaver-Burk Plot

Because estimating $V_{max}$ accurately from a hyperbolic curve is difficult, the Michaelis-Menten equation is often inverted to create a straight-line equation ($y = mx + c$). This is known as the **Lineweaver-Burk Plot** or **Double Reciprocal Plot**.

**Equation:**
$$\frac{1}{V_0} = \frac{K_m}{V_{max}} \frac{1}{[S]} + \frac{1}{V_{max}}$$

*   **y-intercept** = $1/V_{max}$
*   **x-intercept** = $-1/K_m$
*   **Slope** = $K_m/V_{max}$

> [!warning] Diagram Alert
> Lineweaver-Burk (double reciprocal) plot showing 1/V0 on the y-axis, 1/[S] on the x-axis, identifying the slope as Km/Vmax, y-intercept as 1/Vmax, and x-intercept as -1/Km

This plot is extensively used in pharmacology and clinical biochemistry to distinguish between different types of [[Mechanism of Drug Action - Enzynmes|enzyme inhibition]] (e.g., competitive vs. non-competitive inhibitors).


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
