---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 111
---

# Thermodynamic considerations and free energy changes in enzyme-catalyzed reactions

### Overview of Thermodynamics in Enzyme Reactions
Bioenergetics or biochemical thermodynamics deals with the study of energy changes (transfer and utilization) in biochemical reactions. In the context of [[Enzymes#Enzyme Kinetics|Enzyme Kinetics]], thermodynamics determines whether a reaction can occur spontaneously, while kinetics determines how fast it will occur. 

[[Enzyme|Enzymes]] act as biological catalysts that dramatically increase the rate of reactions without undergoing any overall chemical change themselves.

### Laws of Thermodynamics Governing Reactions
Enzyme-catalyzed reactions strictly obey the fundamental physical laws:
*   **First Law of Thermodynamics:** Energy is conserved. The total energy of the reactants must equal the total energy of the products plus any energy released as heat.
*   **Second Law of Thermodynamics:** Things tend to proceed from a state of order to a state of disorder (randomness), described by Entropy ($S$). Chemical reactions naturally prefer to go in the direction in which energy is released and dissipated.

### Gibbs Free Energy ($\Delta G$)
The feasibility and direction of an enzymatic reaction are determined by the Gibbs Free Energy Change ($\Delta G$). 
*   **Definition:** It is the difference in free energy between the products and the substrates ($\Delta G$ = $G_{product} - G_{substrate}$).
*   **Standard Free Energy Change ($\Delta G^{0 \prime}$):** This is the free energy change under standard biochemical conditions (pH 7.0, 1 M concentration, $25^\circ C$). It is directly related to the Equilibrium Constant ($K_{eq}$).

### Thermodynamic Classification of Enzymatic Reactions
Based on the overall free energy change ($\Delta G$), enzyme-catalyzed reactions are classified into three thermodynamic categories:

| Reaction Type | Characteristics | $\Delta G$ Value | Reversibility | Clinical/Biochemical Example |
| :--- | :--- | :--- | :--- | :--- |
| **Exergonic Reaction (Exothermic)** | Energy is released. The reaction is thermodynamically favorable and goes essentially to completion. | Negative ($\Delta G < 0$) | Irreversible | Urease catalyzing the breakdown of Urea into [[Ammonia]] and $CO_{2}$. |
| **Endergonic Reaction (Endothermic)** | Energy is consumed. The reaction requires external energy to proceed, typically achieved via Coupled Reactions with ATP Hydrolysis. | Positive ($\Delta G > 0$) | Irreversible without continuous energy input | [[Hexokinase]] catalyzing the phosphorylation of [[Glucose]] utilizing [[Adenosine Triphosphate\|ATP]]. |
| **Isothermic Reaction** | Energy exchange between reactants and products is negligible. | Near Zero ($\Delta G \approx 0$) | Easily Reversible | [[Glycogen phosphorylase]] converting [[Glycogen]] and $P_{i}$ to Glucose-1-phosphate. |

### Activation Energy and Transition State
To undergo a chemical transformation, reacting molecules must first overcome an energy barrier.
*   **Activation Energy ($\Delta G^{\ddagger}$ or $E_a$):** The minimum amount of energy required to convert all molecules of a reacting substance from their ground state to the highly unstable Transition State.
*   **Transition State:** A transient, high-energy molecular structural arrangement where old bonds are breaking and new bonds are forming. 

### Mechanism of Lowering Activation Energy
Enzymes accelerate reactions primarily by lowering the Activation Energy required to reach the Transition State. 
*   When a Substrate binds to the [[Active Site]] of an enzyme, an Enzyme-Substrate Complex (ES complex) is formed through multiple noncovalent interactions.
*   The binding energy released from these interactions stabilizes the Transition State, significantly reducing the energy hill the substrate must climb.
*   Consequently, a much larger fraction of molecules possesses enough energy to react at physiological temperatures.

> [!warning] Diagram Alert
> A Reaction Coordinate Diagram plotting Free Energy (y-axis) against the Progress of Reaction (x-axis). Show the high energy peak for the uncatalyzed reaction and a significantly lower energy peak for the enzyme-catalyzed reaction. Highlight that the initial energy of substrates and final energy of products remain exactly the same in both curves, illustrating a lowered Activation Energy with an unchanged Delta G.

### Key Thermodynamic Rules of Enzyme Catalysis
For exam readiness, it is critical to memorize what enzymes **do** and what they **do not** do in a chemical reaction:

1.  **What Enzymes DO:**
    *   Dramatically lower the Activation Energy ($\Delta G^{\ddagger}$).
    *   Increase the *rate* or *velocity* of the reaction (often by $10^5$ to $10^{17}$ times).
    *   Speed up the time it takes to reach Chemical Equilibrium.
    *   Stabilize the Transition State.

2.  **What Enzymes DO NOT DO:**
    *   **Do NOT** alter the overall Free Energy Change ($\Delta G$) of the reaction.
    *   **Do NOT** change the Equilibrium Constant ($K_{eq}$) of the reaction.
    *   **Do NOT** change the direction of a thermodynamically unfavorable reaction (unless coupled with an exergonic process like ATP Cleavage).
    *   **Do NOT** get consumed or permanently altered in the overall reaction.

***
**Mnemonic:**
To remember the core kinetic vs thermodynamic properties of enzymes, remember **"RATE, not FATE"**.
*   **RATE:** Enzymes change the *rate* (kinetics: Activation Energy, Velocity).
*   **FATE:** Enzymes do *not* change the *fate* (thermodynamics: $\Delta G$, Equilibrium).
***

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
