---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 112
---

### Factors Influencing Enzyme Activity

The rate or velocity ($V$) of an enzyme-catalyzed reaction is influenced by several critical environmental and chemical factors. A change in these parameters directly alters the [[Enzymes#Enzyme Kinetics|Enzyme Kinetics]], affecting either the affinity of the enzyme for its substrate or the maximum rate of the reaction.

**Mnemonic to remember the major factors:**
_To speed up a reaction, just **STEP** on it!_

- **S** – Substrate Concentration
- **T** – Temperature
- **E** – Enzyme Concentration
- **P** – pH

---

#### 1. Enzyme Concentration

The rate of an enzymatic reaction is directly proportional to the Enzyme Concentration ($[E]$) when the substrate is present in excess.

- **Linear Relationship:** As the amount of enzyme increases, the reaction velocity ($V_0$) increases linearly because there are more active sites available to bind the substrate.
- **Kinetics:** This represents _first-order kinetics_ concerning the enzyme concentration.
- **Clinical Application:** This direct proportionality is the foundation of Clinical Enzymology, where unknown serum enzyme levels are diagnostically measured in the laboratory by providing an excess of substrate.

> [!warning] Diagram Alert
> Graph showing the effect of enzyme concentration on reaction velocity, depicted as a straight line passing through the origin

---

#### 2. Substrate Concentration

The effect of Substrate Concentration ($[S]$) on reaction velocity follows a predictable pattern described by the [[Michaelis-Menten theory|Michaelis-Menten Equation]].

- **Initial Phase (First-Order Kinetics):** At very low substrate concentrations, the velocity of the reaction is directly proportional to the substrate concentration. The enzyme active sites are largely unoccupied.
- **Saturation Phase (Zero-Order Kinetics):** As $[S]$ continues to rise, the rate of increase in velocity slows down until it reaches a plateau, known as the **Maximal Velocity** or `Vmax. At this point, the reaction rate is independent of further increases in substrate because all available Active Sites are saturated with the substrate.
- **Michaelis Constant ($K_m$):** This is defined as the substrate concentration at which the reaction velocity is exactly half of its maximum ($V_{max}/2$).
  - $K_m$ reflects the **affinity** of the enzyme for its substrate.
  - An _inverse relationship_ exists: A low $K_m$ indicates high affinity (less substrate is needed to reach half-maximal velocity), whereas a high $K_m$ indicates low affinity.

> [!warning] Diagram Alert
> A hyperbolic curve demonstrating the effect of substrate concentration on enzyme activity, clearly labeling Vmax and the Km on the axes

---

#### 3. Temperature

Enzymatic reactions are highly sensitive to thermal changes, typically exhibiting a bell-shaped curve when velocity is plotted against Temperature.

- **Initial Velocity Increase:** Increasing the temperature increases the kinetic energy of the reacting molecules, resulting in more frequent collisions between the enzyme and substrate, thus increasing the reaction rate.
- **Temperature Coefficient ($Q_{10}$):** For most biological enzymes, the velocity of the reaction approximately doubles for every 10°C rise in temperature (until the optimum is reached).
- **Optimum Temperature:** This is the temperature at which the enzyme achieves its maximum velocity ($V_{max}$). In humans, the optimum temperature for most enzymes falls between 35°C and 40°C.
- **Thermal Denaturation:** At temperatures beyond 45°C to 55°C, the non-covalent bonds (like hydrogen bonds and hydrophobic interactions) maintaining the enzyme's three-dimensional tertiary structure break. This results in irreversible denaturation and a rapid drop in enzyme activity.
- **Low Temperatures:** Enzymes become completely inactive at temperatures around 0°C or below. However, unlike heat denaturation, this cold-induced inactivity is _reversible_, which is why biological samples and enzymes can be preserved for months by storing them at -20°C or -70°C.

> [!warning] Diagram Alert
> Bell-shaped curve showing the effect of temperature on enzyme velocity, highlighting the optimum temperature and the steep drop-off due to denaturation

---

#### 4. pH (Hydrogen Ion Concentration)

The Hydrogen Ion Concentration of the environment dramatically influences enzyme shape and functionality, also yielding a bell-shaped curve.

- **Optimum pH:** Each enzyme has a specific pH at which it exhibits maximal activity. For the majority of human enzymes, the optimum pH lies within the physiological range of 5.0 to 9.0 (mostly around pH 7.4).
- **Extreme pH Variations:**
  - The pH dictates the ionization state of the Catalytic Residues (amino acid side chains) located at the [[Active Site]]. Proper ionization is required for the enzyme to bind the substrate effectively.
  - Extremes in pH can lead to the breaking of ionic bonds within the protein, causing irreversible Denaturation.
- **Clinical Exceptions:** Not all enzymes function best at neutral pH. For instance, [[Pepsin]] (a digestive enzyme in the stomach) is maximally active at a highly acidic pH of 2.0. Alkaline phosphatase functions best at a basic pH (around 9-10).

> [!warning] Diagram Alert
> Graph illustrating the effect of pH on enzyme activity, showing multiple bell-shaped curves with different peaks (e.g., Pepsin peaking at pH 2, Trypsin peaking at pH 8)

---

### Summary of Kinetic Effects

| Factor                      | Effect on Enzyme Velocity                   | Kinetic Curve Shape   | Key Clinical / Biological Concept                                             |
| :-------------------------- | :------------------------------------------ | :-------------------- | :---------------------------------------------------------------------------- |
| **Enzyme Concentration**    | Linear increase (if substrate is excess)    | Straight line         | Basis for diagnostic serum enzyme assays                                      |
| **Substrate Concentration** | Increases to a plateau ($V_{max}$)          | Rectangular hyperbola | Determines $K_m$ (enzyme affinity indicator)                                  |
| **Temperature**             | Increases to an optimum, then rapidly drops | Bell-shaped           | High heat causes irreversible Denaturation; cold causes reversible inactivity |
| **pH**                      | Maximized at specific optimal value         | Bell-shaped           | Affects ionization of Active Site [[Amino Acids]]                             |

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
