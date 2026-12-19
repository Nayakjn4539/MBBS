---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 130
---

# Cooperative Binding

Cooperative binding is a functional phenomenon observed in multisubunit enzymes and carrier proteins where the binding of a ligand or substrate to one active site significantly alters the binding affinity of adjacent active sites on the same molecule. 

#### Key Characteristics
*   **Structural Requirement:** It is exclusively seen in proteins exhibiting a quaternary structure (having multiple subunits).
*   **Kinetics:** Cooperative enzymes do *not* follow standard [[Michaelis-Menten theory|Michaelis-Menten kinetics]]. 
*   **Graphical Representation:** When reaction velocity ($V_0$) or fractional saturation ($\theta$) is plotted against substrate concentration ($[S]$), the result is a characteristic sigmoidal curve (S-shaped), in contrast to the hyperbolic curve seen in non-cooperative enzymes.

> [!warning] Diagram Alert
> line graph showing a sigmoidal curve for cooperative binding alongside a hyperbolic curve for non-cooperative michaelis menten binding

#### Types of Cooperativity
1. **Positive Cooperativity:** Binding of the first substrate molecule *increases* the affinity of the remaining unoccupied sites for the substrate. (e.g., oxygen binding to [[hemoglobin]]).
2. **Negative Cooperativity:** Binding of the first substrate molecule *decreases* the affinity of the remaining sites.
3. **No Cooperativity:** The binding of one substrate has no effect on the others. This occurs in monomeric proteins (e.g., [[myoglobin]]) and yields a hyperbolic binding curve.

#### Protein Conformational States
Cooperativity involves conformational changes between two primary states:
*   **Taut state (T state):** The tense, low-affinity state. It is stabilized by non-covalent interactions (e.g., salt bridges) and resists substrate binding.
*   **Relaxed state (R state):** The high-affinity state. Substrate binding disrupts the stabilizing bonds of the T state, shifting the enzyme's conformation to the R state, which readily accepts additional substrate molecules.

#### Models of Cooperative Binding
Two major theoretical models explain the mechanism of cooperativity:
*   **Concerted Model (MWC Model):** Proposes that the entire enzyme complex transitions simultaneously. All subunits must be in either the T state or the R state; no hybrid states exist. Substrate binding shifts the equilibrium between these two all-or-nothing states toward the R state.
*   **Sequential Model (Koshland Model):** Proposes that substrate binding to one subunit induces a conformational change *only* in that specific subunit. This change then structurally influences adjacent subunits, sequentially increasing their affinity. Hybrid T/R states are possible in this model.

> [!warning] Diagram Alert
> illustration comparing the concerted model showing simultaneous transition of all subunits versus the sequential model showing step by step conformational changes

#### Quantitative Measurement: The Hill Equation
The degree of cooperativity in an enzyme or protein is described quantitatively by the Hill equation and measured by the Hill coefficient ($n$).
*   **$n > 1$:** Indicates positive cooperativity (the higher the number, the steeper the sigmoidal curve).
*   **$n = 1$:** Indicates non-cooperative binding (standard Michaelis-Menten kinetics).
*   **$n < 1$:** Indicates negative cooperativity.

#### Classic Physiological Example: Hemoglobin vs. Myoglobin
The differential binding of oxygen to hemoglobin and myoglobin perfectly illustrates the physiological importance of cooperative binding. 

| Feature | Hemoglobin (Hb) | Myoglobin (Mb) |
| :--- | :--- | :--- |
| **Structure** | Tetramer (4 subunits: 2$\alpha$, 2$\beta$) | Monomer (1 subunit) |
| **Function** | Oxygen transport from lungs to tissues | Oxygen storage in muscle tissue |
| **Binding Kinetics** | Cooperative binding | Non-cooperative binding |
| **Binding Curve** | Sigmoidal curve | Hyperbolic curve |
| **Hill Coefficient ($n$)** | $n = \sim 2.8$ to 3.0 (Positive cooperativity) | $n = 1$ |
| **Affinity Change** | Affinity increases as more $O_2$ binds | High affinity at almost all $pO_2$ levels |

#### Allosteric Regulation of Cooperative Binding
[[Allosteric enzymes]] are often cooperative. Their activity is regulated by [[Mechanism of Drug Action - Receptors#Allosteric Modulators|allosteric modulators]] (effectors) that bind to an allosteric site (a site distinct from the active/catalytic site).
*   **Allosteric activators:** Induce a favorable conformational change toward the Relaxed state. They increase substrate affinity, which shifts the sigmoidal curve to the **Left** and lowers the $K_{0.5}$ (the substrate concentration at half-maximal velocity).
*   **Allosteric inhibitors:** Induce an unfavorable conformational change toward the Taut state. They decrease substrate affinity, shifting the sigmoidal curve to the **Right** and raising the $K_{0.5}$.

> **Mnemonic for Right Shift in Hemoglobin:**
> *What factors shift the cooperative binding curve of Hb to the right (favoring the T-state to unload oxygen to tissues)?*
> **"CADET, face Right!"**
> **C** = **C**O2 increase
> **A** = **A**cidic pH (increased $H^+$, Bohr effect)
> **D** = **D**PG ([[2,3-Bisphosphoglycerate]])
> **E** = **E**xercise
> **T** = **T**emperature increase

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
