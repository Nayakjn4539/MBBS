---
status: pending
tags: []
subject: Biochemistry
topic: Principles Of Thermodynamics
up: 15
---

# First and second laws of thermodynamics

### Principles of Thermodynamics in Biochemistry

Bioenergetics (or biochemical thermodynamics) is the study of energy changes that accompany biochemical reactions. Biological systems are essentially isothermic and rely on chemical energy to power living processes. They operate strictly according to the fundamental laws of physics. 

#### First Law of Thermodynamics (Law of Conservation of Energy)
*   **Core Principle:** The total energy of a system, including its surroundings, remains constant. Energy can neither be created nor destroyed; it can only be transformed from one form to another.
*   **Mathematical Expression:** $\Delta E = Q - W$
    *   *$\Delta E$* = Change in internal energy
    *   *$Q$* = Heat absorbed by the system
    *   *$W$* = Work done by the system.
*   **Biological Energy Transductions:** Cells are highly efficient transducers of energy that constantly interconvert various forms of energy.
    *   **Chemical to Chemical:** The chemical energy available in metabolic fuels like [[glucose]] is converted into the chemical energy of [[Adenosine Triphosphate|ATP]] during [[glycolysis]].
    *   **Chemical to Mechanical:** The energy stored in the phosphate bonds of ATP is converted into mechanical work during [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
    *   **Osmotic to Chemical:** The energy of an osmotic electropotential gradient of protons across the mitochondrial membrane is transformed into chemical energy during ATP synthesis.

#### Second Law of Thermodynamics
*   **Core Principle:** The universe always tends toward increasing disorder. In all natural processes, the entropy of the universe increases, progressing from a state of order to a state of disorder.
*   **Entropy (S):** A quantitative measure of the degree of disorder or randomness in a system. It represents the energy in a system that is dissipated and unavailable to perform useful work.
*   **Application in Living Organisms:**
    *   Living organisms are highly ordered systems (low entropy) that are never at equilibrium with their surroundings.
    *   At first glance, the growth and maintenance of complex body structures appear to violate the second law of thermodynamics by continuously creating greater order.
    *   However, organisms maintain their internal order by extracting free energy from nutrients in their surroundings (e.g., oxidizing glucose with oxygen).
    *   As these metabolic reactions occur, chemical reactions prefer to go in the direction where energy is released and dissipated. Complex molecules are broken down into simpler, more disordered end products like carbon dioxide and water, while heat is returned to the environment.
    *   The net result is that the increase in disorder (entropy) in the surroundings is far greater than the order created within the organism, perfectly satisfying the second law.

> [!warning] Diagram Alert
> Flowchart illustrating the flow of energy and matter between a living organism (the system) and its environment (the surroundings), demonstrating the intake of complex nutrients and the output of heat and simple molecules to increase universal entropy

#### Key Thermodynamic Components in Biochemistry
*   **System:** The specific collection of matter chosen for observation or undergoing a particular chemical or physical process (e.g., a living cell or a whole organism).
*   **Surroundings:** All other parts of the universe outside the boundary of the system.
*   **[[Free Energy]] ($\Delta G$):** A thermodynamic quantity representing the driving force of a chemical reaction. It combines both enthalpy (H) and entropy (S) to determine if a reaction will proceed spontaneously.
    *   **Formula:** $\Delta G = \Delta H - T\Delta S$.
    *   A biochemical process tends to occur spontaneously only if free energy is released and dissipated ($\Delta G$ is negative).
    *   To carry out thermodynamically unfavorable (endergonic) reactions—such as the synthesis of proteins or nucleic acids—cells couple them to reactions that liberate free energy (exergonic).

#### Summary Comparison
| Feature | First Law of Thermodynamics | Second Law of Thermodynamics |
| :--- | :--- | :--- |
| **Alternative Name** | Law of Conservation of Energy | Law of Increased Entropy |
| **Core Concept** | Energy quantity is constant; forms change. | Energy quality degrades; disorder increases. |
| **Key Metric** | Energy (E), Enthalpy (H) | Entropy (S) |
| **Biological Example** | Conversion of nutrient energy into ATP. | Heat dissipation and waste generation during [[Cellular Metabolism\|metabolism]]. |

*Mnemonic:*
To remember the core essence of the laws as they apply to biological energy:
**"First you can't win (you can't create new energy), Second you can't break even (you always lose usable energy to entropy)."**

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
