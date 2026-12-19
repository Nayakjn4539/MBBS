---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 114
---
# Michaelis constant and maximal velocity

### Michaelis-Menten Kinetics: Core Concepts
Enzyme kinetics relies on the [[Michaelis-Menten theory|Michaelis-Menten equation]], a fundamental mathematical model that describes the rate of an enzyme-catalyzed reaction as a function of the concentration of the substrate. The model assumes that an enzyme reversibly combines with its substrate to form an enzyme-substrate complex (ES complex), which then breaks down to yield the product and regenerate the free enzyme.

The mathematical representation of this relationship is:
**$V_0 = \frac{V_{max} \times [S]}{K_m + [S]}$**
*Where:*
*   **$V_0$** = Initial reaction velocity
*   **$V_{max}$** = Maximal velocity
*   **$[S]$** = Substrate concentration
*   **$K_m$** = Michaelis constant

---

### Maximal Velocity ($V_{max}$)
Maximal velocity ($V_{max}$) represents the maximum reaction rate achievable by a given concentration of an enzyme when it is completely saturated with substrate. 
*   **Saturation Point:** At $V_{max}$, all available active sites on the enzyme molecules are occupied by substrate, meaning the enzyme is functioning at its absolute maximum capacity. Further increases in substrate concentration will not increase the reaction velocity.
*   **Dependence on Enzyme Concentration:** $V_{max}$ is *directly proportional* to the total enzyme concentration. If the enzyme concentration is doubled, the $V_{max}$ is doubled. If the enzyme concentration is halved, $V_{max}$ is reduced by half.
*   **Kinetic Order at $V_{max}$:** When $[S]$ is much greater than $K_m$ ($[S] \gg K_m$), the velocity of the reaction is zero-order, meaning it is constant and entirely independent of substrate concentration.

---

### Michaelis Constant ($K_m$)
The Michaelis constant ($K_m$) is mathematically defined as the specific substrate concentration (expressed in moles/L) at which the reaction velocity is exactly half of its maximal velocity ($1/2 V_{max}$). 

*   **Signature of the Enzyme:** $K_m$ is a constant for any specific enzyme-substrate pair. It acts as the characteristic "signature" of a particular enzyme and cannot be altered by changes in enzyme concentration. 
*   **Indicator of Enzyme Affinity:** $K_m$ provides a direct measure of the affinity of the enzyme for its substrate.
    *   **Low $K_m$ (Small numerical value):** Indicates **high affinity**. The enzyme binds its substrate tightly and reaches half-maximal velocity even at very low substrate concentrations. 
    *   **High $K_m$ (Large numerical value):** Indicates **low affinity**. A high concentration of substrate is required to half-saturate the enzyme.
*   **Derivation Constant:** $K_m$ is derived from the rate constants of the reaction steps: $K_m = \frac{k_{-1} + k_2}{k_1}$ (where $k_1$ is ES formation, $k_{-1}$ is ES dissociation back to E + S, and $k_2$ is ES conversion to product).

> **Mnemonic to remember $K_m$ and Affinity:**
> **"Low $K_m$ = Likes Kissing"**
> An enzyme with a *Low $K_m$* "Likes Kissing" its substrate, meaning it holds on tight and has a **High Affinity**. 

> [!warning] Diagram Alert
> A hyperbolic curve graph showing Substrate Concentration on the x-axis and Reaction Velocity on the y-axis. The graph should mark Vmax as the asymptote at the top, and trace down from 1/2 Vmax on the y-axis to intersect the curve, dropping down to the x-axis to label Km.

---

### Clinical/Physiological Application: Hexokinase vs. Glucokinase
A classic physiological example of $K_m$ differences is seen in glucose metabolism, comparing two isoenzymes that phosphorylate glucose: [[Hexokinase]] and [[Glycolysis|Glucokinase]].

| Feature | Hexokinase (Muscle/Brain) | Glucokinase (Liver/Pancreas) |
| :--- | :--- | :--- |
| **$K_m$ Value** | Very Low ($0.05$ mmol/L) | High ($10$ mmol/L) |
| **Affinity for Glucose** | Very High | Low |
| **Saturation** | Saturated rapidly even at low fasting blood glucose levels. | Requires high substrate concentrations to become saturated. |
| **Physiological Role** | Ensures vital tissues (brain/muscle) get glucose during fasting. | Functions primarily after a carbohydrate-rich meal (well-fed state) when blood glucose is high, allowing the liver to process excess glucose. |

---

### The Lineweaver-Burk Plot (Double Reciprocal Plot)
Because evaluating a hyperbolic curve to find exact $V_{max}$ and $K_m$ values can be difficult, biochemists use a mathematical transformation called the Lineweaver-Burk equation to create a linear graph. This is achieved by taking the reciprocal of both sides of the Michaelis-Menten equation.

**Equation:**
$\frac{1}{V_0} = \frac{K_m}{V_{max}[S]} + \frac{1}{V_{max}}$

**Graphical Interpretation:**
*   **Y-axis:** $1/V_0$
*   **X-axis:** $1/[S]$
*   **Y-intercept:** Equal to $\frac{1}{V_{max}}$.
*   **X-intercept:** Equal to $\frac{-1}{K_m}$.
*   **Slope:** Equal to $\frac{K_m}{V_{max}}$.

This plot is highly useful in pharmacology and enzymology for determining the exact mechanisms of enzyme inhibitors (Competitive vs. Non-competitive) by seeing how the intercepts shift.

> [!warning] Diagram Alert
> A linear graph demonstrating a Lineweaver-Burk plot. The x-axis is labeled 1/[S] and the y-axis is labeled 1/Vo. The point where the line crosses the y-axis should be labeled 1/Vmax, and the point where it crosses the negative x-axis should be labeled -1/Km.

---

### Extended Concepts: Turnover Number and Catalytic Efficiency

#### Turnover Number ($k_{cat}$)
Also known as the catalytic constant, $k_{cat}$ represents the number of substrate molecules converted into product per enzyme molecule per unit of time, when the enzyme is fully saturated. 
*   **Formula:** $k_{cat} = \frac{V_{max}}{[E_t]}$ (where $[E_t]$ is the total enzyme concentration).
*   The larger the $k_{cat}$, the faster the enzyme processes substrates.

#### Catalytic Efficiency ($k_{cat}/K_m$)
To evaluate how "perfect" an enzyme is, scientists look at the ratio of $k_{cat}$ to $K_m$, known as catalytic efficiency. 
*   An enzyme with a high $k_{cat}$ (fast turnover) and a low $K_m$ (high affinity) is highly efficient. 
*   This constant is best used to compare the relative efficiency of an enzyme acting on different substrates.

---

### Summary Comparison of $K_m$ and $V_{max}$

| Property | Michaelis Constant ($K_m$) | Maximal Velocity ($V_{max}$) |
| :--- | :--- | :--- |
| **Definition** | Substrate concentration yielding $1/2 V_{max}$. | Peak velocity when all active sites are saturated. |
| **Clinical Meaning** | Represents enzyme's affinity for the substrate. | Represents the enzyme's catalytic capacity. |
| **Effect of Enzyme Concentration** | Independent (remains constant). | Directly proportional (increases/decreases with enzyme). |
| **Lineweaver-Burk Intercept** | x-intercept represents $-1/K_m$. | y-intercept represents $1/V_{max}$. |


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
