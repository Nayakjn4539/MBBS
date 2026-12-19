---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 125
---

# Allosteric enzymes

### Basics of Allosteric Enzymes
**Definition:** Allosteric enzymes are a specialized class of regulatory enzymes that possess an allosteric site (derived from Greek: *allo* = other, *steros* = space/site) in addition to their [[active site]] (or catalytic site). 

*   **Modulators:** Molecules that bind to the allosteric site are called [[Mechanism of Drug Action - Receptors#Allosteric Modulators|allosteric modulators]] or allosteric effectors. They regulate the overall catalytic activity of the enzyme.
*   **Mechanism:** Binding of the modulator occurs via non-covalent, reversible bonds. This binding induces a conformational change in the enzyme's three-dimensional structure, which alters the affinity of the active site for the substrate.
*   **Physiological Role:** They typically catalyze the committed or rate-limiting step in a metabolic pathway.

### Key Properties 
*   **Kinetics:** They do *not* follow classical [[Michaelis-Menten theory|Michaelis-Menten kinetics]].
*   **Graph Shape:** Plotting reaction velocity versus substrate concentration ($V_0$ vs $[S]$) yields a characteristic sigmoidal curve (S-shaped), as opposed to the hyperbolic curve seen in standard enzymes.
*   **Cooperative Binding:** The sigmoidal curve is a direct result of [[cooperative binding]]. The binding of a substrate molecule to one active site facilitates the binding of subsequent substrate molecules to other active sites (similar to the binding of oxygen to [[hemoglobin]]).
*   **Structure:** Most are oligomeric proteins containing multiple interacting subunits, thereby exhibiting quaternary structure.
*   **Modulator Nature:** The allosteric modifiers do not need to be structural analogs of the substrate.

### Enzyme Conformations: R and T States
Allosteric enzymes exist in a dynamic equilibrium between two structural states:
1.  **R State (Relaxed):** The highly active conformation with a *high affinity* for the substrate.
2.  **T State (Taut/Tense):** The inactive or low-activity conformation with a *low affinity* for the substrate.

### Types of Allosteric Modulators
Allosteric enzymes are dynamically controlled by different modulators depending on cellular needs:

*   **Positive Allosteric Modifiers (Activators):**
    *   Bind and induce favorable conformational changes, stabilizing the **R State**.
    *   Increase enzyme affinity for the substrate.
    *   Shift the sigmoidal curve to the **Left**.
    *   Frequently act in feed-forward activation.
*   **Negative Allosteric Modifiers (Inhibitors):**
    *   Bind and induce unfavorable conformational changes, stabilizing the **T State**.
    *   Decrease enzyme affinity for the substrate.
    *   Shift the sigmoidal curve to the **Right**.
    *   Are the classic mediators of [[feedback inhibition]] (where the final product of a metabolic pathway inhibits the first enzyme to halt overproduction).

> *Mnemonic for curve shifts:* 
> **L**eft shift = **L**oving the substrate (Activation)
> **R**ight shift = **R**ejecting the substrate (Inhibition)

> [!warning] Diagram Alert
> Graph of Velocity vs Substrate concentration showing the central sigmoidal curve of an allosteric enzyme, with a left-shifted curve indicating positive allosteric activation and a right-shifted curve indicating negative allosteric inhibition

### Classification of Allosteric Enzymes
Based on how the modulator affects kinetic parameters, allosteric enzymes are divided into two categories:

1.  **K-class Allosteric Enzymes:**
    *   The effector alters the binding constant ($K_m$, often termed $K_{0.5}$ or $S_{0.5}$ for allosteric enzymes) while the maximum velocity ($V_{max}$) remains unchanged.
    *   The kinetics mirror those seen in [[competitive inhibition]].
    *   *Example:* [[Phosphofructokinase]].
2.  **V-class Allosteric Enzymes:**
    *   The effector alters $V_{max}$, while the affinity constant ($K_{0.5}$) remains unchanged.
    *   The kinetics mirror those seen in [[non-competitive inhibition]].
    *   *Example:* [[Acetyl-CoA carboxylase]].

### Medically Important Allosteric Enzymes and their Modifiers

| Allosteric Enzyme | Metabolic Pathway | Positive Modifiers (Activators) | Negative Modifiers (Inhibitors) |
| :--- | :--- | :--- | :--- |
| **[[Phosphofructokinase\|Phosphofructokinase-1]]** (PFK-1) | [[Glycolysis]] | [[Adenosine monophosphate\|AMP]], Fructose 2,6-bisphosphate | [[Adenosine Triphosphate\|ATP]], [[Citrate]] |
| **[[ALA Synthase]]** | [[Heme synthesis]] | None | [[Heme]] |
| **Acetyl-CoA Carboxylase** | Fatty acid synthesis | Citrate | Acyl-CoA / Malonyl-CoA |
| **[[HMG-CoA Reductase]]** | [[Cholesterol synthesis]] | None | [[Cholesterol]] |
| **Aspartate Transcarbamoylase** | Pyrimidine synthesis | ATP | CTP |
| **Pyruvate Carboxylase** | [[Gluconeogenesis]] | Acetyl-CoA | [[Adenosine Diphosphate\|ADP]] |
| **Carbamoyl Phosphate Synthetase I** (CPS-I) | [[Urea cycle]] | N-Acetylglutamate (NAG) | None |
| **Citrate Synthase** | [[Citric Acid Cycle\|TCA cycle]] | None | ATP |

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
