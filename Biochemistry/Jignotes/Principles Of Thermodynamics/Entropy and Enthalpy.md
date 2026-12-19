---
status: pending
tags: []
subject: Biochemistry
topic: Principles Of Thermodynamics
up: 17
---
# Entropy and Enthalpy

### Principles of Thermodynamics and Bioenergetics

Bioenergetics (or biochemical thermodynamics) is the quantitative study of energy transductions—the changes of one form of energy into another—occurring within living cells. Because living cells function as isothermal systems (operating at a constant temperature and pressure), they cannot utilize heat flow as an energy source. Instead, they rely on thermodynamic principles to extract, channel, and consume energy. 

#### First Law of Thermodynamics and Enthalpy
The First Law of Thermodynamics is the principle of energy conservation. It states that the total energy of a system and its surroundings remains constant. Energy can neither be created nor destroyed, though it can be transformed from one form to another (e.g., from chemical bond energy to mechanical energy).

*   **Enthalpy (H)**: Represents the heat content of a system. It reflects the kinds and numbers of chemical bonds and noncovalent interactions broken and formed during a reaction.
*   **Change in Enthalpy ($\Delta H$)**: 
    *   **Negative $\Delta H$**: Heat is released from the system to its surroundings. This is an exothermic reaction.
    *   **Positive $\Delta H$**: Heat is absorbed by the system from its surroundings. This is an endothermic reaction.
    *   In most biochemical reactions, $\Delta H$ is nearly equivalent to $\Delta E$ (the change in internal energy).

#### Second Law of Thermodynamics and Entropy
The Second Law of Thermodynamics states that in all natural processes, the universe constantly tends toward increasing disorder or randomness. 

*   **Entropy (S)**: A quantitative expression for the degree of randomness or disorder within a system. Entropy is viewed as the fraction of enthalpy that is unavailable to perform useful work.
*   **Change in Entropy ($\Delta S$)**:
    *   **Positive $\Delta S$**: Randomness increases. This occurs when complex molecules are broken down into simpler, more numerous products (e.g., the oxidation of glucose into multiple molecules of $CO_2$ and $H_2O$), or when solids convert to liquids or gases.
    *   **Negative $\Delta S$**: Randomness decreases, meaning the system becomes more ordered (e.g., synthesizing complex macromolecules like proteins from amino acids).
*   All closed systems approach a state of equilibrium where entropy is at its absolute maximum.

#### Gibbs Free Energy
To combine the concepts of enthalpy and entropy, biochemical systems utilize the concept of [[Entropy and Enthalpy#Gibbs Free Energy|Gibbs free energy]] ($G$). This represents the portion of the total energy change in a system that is actually available to do useful work at a constant temperature and pressure.

The relationship between these thermodynamic properties is defined by the equation:
**$\Delta G = \Delta H - T\Delta S$**

*   **$\Delta G$**: Change in Gibbs free energy
*   **$\Delta H$**: Change in enthalpy (heat content)
*   **$T$**: Absolute temperature in Kelvin
*   **$\Delta S$**: Change in entropy (randomness)

> **Mnemonic:** To remember the Gibbs Free Energy equation, use **"Good Honey Tastes Sweet"** -> **G** = **H** - **T** **S**.

##### Predicting Reaction Spontaneity
The value of $\Delta G$ determines the direction and spontaneity of a chemical reaction:
*   **Negative $\Delta G$ ($\Delta G < 0$)**: The reaction releases free energy and proceeds spontaneously. This is known as an exergonic reaction.
*   **Positive $\Delta G$ ($\Delta G > 0$)**: The reaction requires an input of free energy and is thermodynamically unfavorable. This is known as an endergonic reaction.
*   **$\Delta G = 0$**: The system is at chemical equilibrium, and no net change occurs.

> [!warning] Diagram Alert
> Flowchart illustrating the relationship between Enthalpy, Entropy, and Gibbs Free Energy, showing how exothermic, endothermic, and spontaneous processes interact via the Gibbs equation.

#### Thermodynamics in Living Organisms
Living organisms are highly ordered, complex structures, making them immensely rich in information and poor in entropy. This creates a paradox: how do cells maintain this high state of order without violating the Second Law of Thermodynamics?

*   **Entropy Exchange**: Organisms preserve their internal order by extracting [[free energy]] (from nutrients or sunlight) from their surroundings. While the organism builds ordered macromolecules (decreasing local entropy), it simultaneously returns an equal or greater amount of energy to the surroundings as heat and disorganized end-products (like $CO_2$ and $H_2O$). The net result is that the overall entropy of the universe strictly increases.
*   **Energy Coupling**: Cells continuously carry out thermodynamically unfavorable, endergonic reactions (like protein synthesis). To make these happen, they are chemically coupled to highly favorable, exergonic reactions (such as the hydrolysis of [[adenosine triphosphate]]). 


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
