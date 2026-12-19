---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 101
---

# Mode of Enzyme Action

### Thermodynamics of Enzyme Action

*   Enzymes act as biological catalysts by significantly lowering the activation energy required for a chemical reaction to proceed.
*   Activation energy is defined as the minimum energy needed to convert all molecules of a reacting substance from their ground state to the highly unstable transition state.
*   Enzymes do not alter the overall thermodynamics, the standard free-energy change, or the equilibrium of a reaction; they only accelerate the rate at which equilibrium is reached.

> [!warning] Diagram Alert
> graph showing the lowering of activation energy by an enzyme with free energy on the y axis and progress of reaction on the x axis

### Theories of Enzyme-Substrate Alignment

To facilitate a reaction, the [[Enzyme|enzyme]] and substrate must align perfectly to form an enzyme-substrate complex. Three major theories explain this alignment:

#### 1. Fischer's Lock and Key Theory (Template Theory)
*   Proposed by Emil Fischer.
*   Postulates that the [[active site]] is rigid and already strictly complementary in shape to the specific substrate.
*   *Drawback:* This model cannot adequately explain dynamic changes in enzyme conformation or the concept of transition state stabilization during a reaction.

#### 2. Koshland's Induced Fit Theory
*   Proposed by Koshland.
*   States that the active site is flexible and not pre-formed in a rigid shape.
*   The binding of the substrate induces a conformational change in the enzyme, reshaping the active site to perfectly align catalytic groups for the reaction.

#### 3. Transition State Stabilization Theory
*   Proposed by William Jencks and Linus Pauling.
*   Suggests that the active site is structurally complementary to the transition state of the substrate rather than the ground state of the substrate itself.
*   By binding tightly to the transition state, the enzyme stabilizes it and lowers the energy required to reach it, driving the reaction forward.

> [!warning] Diagram Alert
> visual comparison of lock and key model versus induced fit model of enzyme action

### Mechanisms of Catalysis

Once the enzyme-substrate complex is formed, enzymes use specific chemical strategies to convert the substrate into the product. 

**Mnemonic to remember Catalytic Mechanisms:**
**C**ats **P**romote **A**cidic **S**train **M**echanisms
*   **C**ovalent catalysis
*   **P**roximity and orientation
*   **A**cid-base catalysis
*   **S**train (Catalysis by strain)
*   **M**etal ion catalysis

#### 1. Covalent Catalysis
*   A transient, reversible covalent bond forms between the enzyme and the substrate.
*   Usually involves a nucleophilic group on the enzyme attacking the substrate.
*   *Examples:* [[Serine proteases]] like chymotrypsin utilize covalent catalysis through a reactive [[serine]] residue. [[Alkaline phosphatase]] also utilizes a serine residue to form an enzyme-substrate covalent intermediate.

#### 2. Catalysis by Proximity and Orientation
*   Enzymes bind substrates close together within the active site.
*   Proper alignment (orientation) ensures that the reactive functional groups of the substrates are perfectly positioned to interact, effectively increasing their local concentration and drastically accelerating the reaction.

#### 3. General Acid-Base Catalysis
*   Involves the transfer (donation or acceptance) of protons (H+) by specific amino acid side chains in the active site.
*   [[Histidine]] is frequently involved because its pKa is near physiological pH, allowing it to seamlessly act as both a proton donor and a proton acceptor during the catalytic cycle.

#### 4. Catalysis by Strain (Distortion)
*   Binding of the substrate to the enzyme induces physical strain or distortion on the target chemical bonds of the substrate, rendering them highly susceptible to cleavage.
*   This mechanism is very common in reactions catalyzed by lyases and hydrolases.
*   *Example:* Lysozyme cleaves bacterial cell walls by physically distorting the peptidoglycan substrate into a vulnerable transition-state conformation.

#### 5. Metal Ion Catalysis
*   Metals that are loosely or tightly bound to the enzyme (acting as a cofactor or prosthetic group) can stabilize developing negative charges, assist in substrate binding, or participate directly in oxidation-reduction reactions.
*   *Example:* Enolase strictly requires magnesium ions (Mg2+) to coordinate and stabilize the carboxyl group of the substrate during the dehydration of 2-phosphoglycerate.

> [!warning] Diagram Alert
> basic enzymatic reaction flowchart showing enzyme plus substrate yielding enzyme substrate complex yielding enzyme plus product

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
