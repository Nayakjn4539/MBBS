---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 100
---

# Mechanism of Enzyme Action

[[Enzyme|Enzymes]] function as highly efficient biological catalysts by accelerating the rate of chemical reactions without undergoing any permanent chemical change themselves. They achieve this primarily through the formation of an Enzyme-Substrate Complex and by lowering the Activation Energy required for a reaction to proceed. 

#### 1. Lowering of Activation Energy
Reactions in a biological system require an initial input of energy to reach a highly unstable, high-energy state known as the Transition State. 
*   **Definition:** Activation Energy is the amount of energy required to convert all molecules of a reacting substance from the ground state to the Transition State.
*   **Mechanism:** Substrates usually sit in an energy trough. Enzymes bind to these substrates and stabilize the Transition State, significantly decreasing the amount of Activation Energy needed.
*   **Key Property:** While Enzymes lower the Activation Energy and enhance the velocity of the reaction, they **do not alter the equilibrium constant** of the reaction.

> [!warning] Diagram Alert
> energy profile graph showing free energy of reaction with and without enzyme highlighting lowered activation energy

#### 2. Formation of the Enzyme-Substrate (ES) Complex
Proposed by [[Michaelis-Menten Theory]], enzymatic catalysis dictates that an Enzyme (E) must first combine with its specific Substrate (S) to form a transient Enzyme-Substrate Complex (ES). 
*   **Reaction Sequence:** `E + S ⇌ ES Complex ➔ E + P (Product)`
*   **Example:** [[Alkaline Phosphatase]] hydrolyzes Glucose-6-Phosphate. The enzyme's [[Active Site]] contains a serine residue. It binds the substrate, forms an intermediate *E-Serine-O-P* complex, and finally releases free glucose and inorganic phosphate.

#### 3. Theories of Enzyme-Substrate Binding
The alignment and interaction between the Enzyme and Substrate at the Active Site are explained by several classical models:

| Feature | Fischer's Lock and Key Theory | [[Koshland's Induced Fit Theory]] |
| :--- | :--- | :--- |
| **Concept** | The Active Site is rigidly shaped to fit the exact dimensions of the Substrate. | The Active Site is flexible; binding of the Substrate induces a conformational change. |
| **Analogy** | A key fitting perfectly into a pre-shaped lock. | A glove changing its shape to perfectly fit a hand inserted into it. |
| **Dynamic Nature** | Static and rigid interaction. | Dynamic interaction; explains how transition states are stabilized better. |

> [!warning] Diagram Alert
> comparison of lock and key model versus induced fit model of enzyme substrate binding

#### 4. Specific Catalytic Mechanisms
Once the Enzyme-Substrate Complex is formed, the actual transformation of substrate to product relies on one or more of the following mechanisms:

*   **Catalysis by Proximity and Orientation (Product Substrate Orientation Theory):** The Enzyme possesses an appropriate three-dimensional structure that holds the substrates closely together in a specific, proper alignment. This juxtaposition ensures reactive groups come into physical apposition, vastly increasing the reaction rate.
*   **Covalent Catalysis:** A transient Covalent Bond forms between the enzyme and the substrate. This temporary intermediate provides a new, lower-energy pathway for the reaction. 
*   **Acid-Base Catalysis:** Amino acid side chains in the Active Site act as proton donors (general acids) or proton acceptors (general bases), facilitating the breakdown or formation of bonds in the substrate.
*   **Catalysis by Strain:** The enzyme forces the substrate into a strained, distorted conformation that mimics the Transition State, physically weakening the target bonds (lysing) and making them easier to break.

**Mnemonic to remember Catalytic Mechanisms:**
**C**ats **P**refer **A**cidic **S**oup
*   **C**ovalent catalysis
*   **P**roximity and Orientation
*   **A**cid-Base catalysis
*   **S**train

#### 5. Thermodynamics of Enzymatic Reactions
Based on thermodynamic energy exchange between reactants and products, enzyme-catalyzed reactions are grouped into three types:

1.  **Isothermic Reactions:** The energy exchange between reactants and products is negligible. 
    *   *Example:* Reaction catalyzed by [[Glycogen Phosphorylase]] (Glycogen + Pi ⇌ Glucose-1-phosphate).
2.  **Exothermic (Exergonic) Reactions:** Energy is liberated during the reaction. 
    *   *Example:* Reaction catalyzed by Urease (Urea ➔ NH3 + CO2 + energy).
3.  **Endothermic (Endergonic) Reactions:** Energy is consumed, requiring an external energy supply (usually via coupling with an exergonic reaction like ATP hydrolysis).
    *   *Example:* Reaction catalyzed by [[Hexokinase]] (Glucose + ATP ➔ Glucose-6-phosphate + ADP).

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
