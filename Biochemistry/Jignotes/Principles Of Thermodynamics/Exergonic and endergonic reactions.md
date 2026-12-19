---
status: pending
tags: []
subject: Biochemistry
topic: Principles Of Thermodynamics
up: 18
---

# Exergonic and endergonic reactions

### Principles of Biochemical Thermodynamics

Bioenergetics, or biochemical thermodynamics, is the quantitative study of energy changes (transfer and utilization) accompanying biochemical reactions. Biological systems are essentially isothermic and use chemical energy to power living processes. The feasibility of a chemical reaction is predicted by the change in [[Entropy and Enthalpy#Gibbs Free Energy|Gibbs free energy]] ($\Delta G$), representing the actual energy available to do work.

The fundamental equation of thermodynamics in biological systems relates free energy to Enthalpy ($\Delta H$, heat content/bonding state) and Entropy ($\Delta S$, randomness or disorder):

**$\Delta G = \Delta H - T\Delta S$**

*   **$\Delta G$**: Free energy change.
*   **$\Delta H$**: Change in enthalpy (exothermic if negative, endothermic if positive).
*   **$T$**: Absolute temperature (in Kelvin).
*   **$\Delta S$**: Change in entropy.

---

### Exergonic Reactions

An Exergonic reaction is a thermodynamically favorable process that occurs spontaneously, resulting in the net release of free energy. 

*   **Free Energy Change ($\Delta G$)**: Negative ($\Delta G < 0$).
*   **Reaction Direction**: Proceeds forward toward completion.
*   **Role in Metabolism**: Associated predominantly with [[Glutamic acid#Catabolism|Catabolism]] (the breakdown or oxidation of fuel molecules such as carbohydrates, lipids, and proteins into simpler end products).
*   **Examples**:
    *   Hydrolysis of [[Adenosine triphosphate]] (ATP) to ADP and inorganic phosphate (Pi) has a large negative standard free-energy change ($\Delta G^0 = -30.5$ kJ/mol).
    *   The complete oxidation of [[Glucose]] or Palmitate to CO2 and H2O.
    *   Degradation of urea by the enzyme urease: Urea → ammonia + CO2 + energy.

> [!warning] Diagram Alert
> energy profile graph showing a high energy reactant falling to a low energy product, illustrating a negative delta G in an exergonic reaction

---

### Endergonic Reactions

An Endergonic reaction is a thermodynamically unfavorable process that requires an input of free energy to proceed. 

*   **Free Energy Change ($\Delta G$)**: Positive ($\Delta G > 0$).
*   **Reaction Direction**: Tends to go in the reverse direction unless energy is supplied.
*   **Role in Metabolism**: Associated predominantly with Anabolism (biosynthetic reactions building complex macromolecules like proteins, nucleic acids, and polysaccharides from simple precursors).
*   **Examples**:
    *   Synthesis of Glucose-6-phosphate from glucose and inorganic phosphate (Pi) ($\Delta G^0 = +13.8$ kJ/mol).
    *   Muscle contraction, nerve impulse conduction, and active ion transport.

*Note: Some reactions are **Isothermic** ($\Delta G = 0$), meaning the energy exchange is negligible, and the system is at equilibrium (e.g., glycogen phosphorylase action).*

---

### Differences Between Exergonic and Endergonic Reactions

| Feature | Exergonic Reactions | Endergonic Reactions |
| :--- | :--- | :--- |
| **Free Energy ($\Delta G$)** | Negative ($\Delta G < 0$) | Positive ($\Delta G > 0$) |
| **Energy flow** | Energy is released | Energy is consumed (input required) |
| **Spontaneity** | Thermodynamically spontaneous | Thermodynamically non-spontaneous |
| **Metabolic role** | Catabolism (degradation) | Anabolism (biosynthesis) |
| **Typical Biological Example** | ATP Hydrolysis | Protein synthesis, Muscle contraction |

> **💡 Mnemonic to remember Energy Flow:**
> *   **EX**ergonic = Energy **EX**its the system (released).
> *   **EN**dergonic = Energy **EN**ters the system (consumed).

---

### Reaction Coupling: The Biological Solution

In biological systems, endergonic processes cannot exist independently. Cells overcome the thermodynamic obstacle of endergonic reactions by coupling them to highly exergonic reactions through a common intermediate.

Adenosine triphosphate (ATP) acts as the biological energy currency, transferring free energy derived from substances of higher energy potential to those of lower energy potential.

**Example of Reaction Coupling: Phosphorylation of Glucose**
The first step of [[Glycolysis]] involves the synthesis of Glucose-6-phosphate. 

1.  *Endergonic half:* Glucose + Pi $\rightleftharpoons$ Glucose-6-phosphate + H2O ($\Delta G^0 = +13.8$ kJ/mol).
    *(This reaction will not proceed spontaneously).*
2.  *Exergonic half:* ATP + H2O $\rightleftharpoons$ ADP + Pi ($\Delta G^0 = -30.5$ kJ/mol).
    *(This reaction releases a massive amount of energy).*

**Coupled Overall Reaction (Catalyzed by [[Hexokinase]]):**
Glucose + ATP $\rightleftharpoons$ Glucose-6-phosphate + ADP ($\Delta G^0 = -16.7$ kJ/mol).

By coupling the two reactions, the overall standard free-energy change ($\Delta G^0_{total}$) is the arithmetic sum of the $\Delta G^0$ of the individual reactions. Because the net $\Delta G^0$ is negative, the previously unfavorable phosphorylation of glucose becomes an exergonic, spontaneous process.

> [!warning] Diagram Alert
> flowchart illustrating the ATP/ADP cycle connecting catabolic (exergonic) energy-yielding reactions to anabolic (endergonic) energy-consuming reactions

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
