---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1487
---

# Mechanism of Olfactory Transduction

### Pre-Transduction Events
Before an odorant can trigger a neural response, it must successfully reach the receptor sites located in the nasal cavity.
*   **Dissolution:** Odorant molecules inhaled into the nasal cavity must first dissolve in the aqueous mucus layer that coats the [[olfactory epithelium]].
*   **Transportation:** Since many odorants are hydrophobic, specialized odorant-binding proteins secreted into the mucus bind to these molecules. They act as carriers, concentrating and transporting the odorants to the cilia of the olfactory sensory neurons. 

### The Odorant Receptor
The detection of smells is highly diverse and specialized due to a large family of receptor genes.
*   **Genetic Diversity:** The human genome contains approximately 1000 olfactory genes, of which about 400 code for functional odorant receptors.
*   **Receptor Type:** All odorant receptors are exclusively G-protein-coupled receptors (GPCRs) located on the membrane of the cilia protruding from the olfactory sensory neurons.

> [!warning] Diagram Alert
> Schematic showing an olfactory sensory neuron with its cilia extending into the mucus layer, highlighting the location of G-protein-coupled odorant receptors

### Mechanism of Olfactory Transduction (Step-by-Step Cascade)
The conversion of a chemical stimulus (odor) into an electrical signal (action potential) relies on a highly amplified second messenger cascade. 

1.  **Odorant Binding:** The odorant molecule binds to its specific G-protein-coupled receptor on the ciliary membrane.
2.  **G-Protein Activation:** Binding induces a conformational change in the receptor, causing the associated G-protein subunits (α, β, γ) to dissociate. The specialized α-subunit (often referred to as Golf) becomes activated.
3.  **Enzyme Activation:** The activated α-subunit directly stimulates the membrane-bound enzyme adenylyl cyclase (or adenylate cyclase).
4.  **Second Messenger Production:** Adenylyl cyclase catalyzes the conversion of intracellular [[Adenosine Triphosphate|ATP]] into the second messenger molecule cyclic adenosine monophosphate ([[Adenylyl Cyclase-cAMP System\|cAMP]]).
5.  **Cation Channel Opening:** The rapid accumulation of intracellular cAMP directly binds to and opens cAMP-gated cation channels in the ciliary membrane.
6.  **Primary Depolarization:** Opening of these channels drastically increases membrane permeability to Na+ and Ca2+, allowing an inward-directed Ca2+ current (and Na+ current) that produces an initial graded receptor potential (depolarization).
7.  **Chloride Channel Opening:** The surge in intracellular Ca2+ subsequently opens Ca2+-activated Cl- channels located in the same membrane.
8.  **Secondary Depolarization (Amplification):** Unlike most typical neurons, olfactory sensory neurons maintain unusually high intracellular Cl- concentrations. Therefore, opening these channels causes a massive Cl- efflux (leaving the cell), which *further depolarizes* the membrane, greatly amplifying the signal.
9.  **Action Potential Generation:** If the summated graded receptor potential is strong enough to exceed the cellular threshold, it triggers an [[action potential]] at the axon hillock of the olfactory nerve (first cranial nerve).
10. **Signal Transmission:** The action potential propagates along the olfactory nerve fibers through the cribriform plate to synapse in the [[olfactory bulb]].

> [!warning] Diagram Alert
> Flowchart illustrating the olfactory signal transduction cascade from odorant binding to secondary depolarization via chloride efflux

### Summary of Key Transduction Components

| Component | Function / Role in Olfaction |
| :--- | :--- |
| **Odorant-binding proteins** | Solubilize and transport hydrophobic odorants through the mucus. |
| **Odorant Receptor** | A G-protein-coupled receptor that recognizes specific odorants. |
| **Adenylyl cyclase** | Effector enzyme activated by the G-protein; converts ATP to cAMP. |
| **cAMP** | Second messenger that directly opens ligand-gated cation channels. |
| **cAMP-gated cation channels** | Allow influx of Na+ and Ca2+, initiating depolarization. |
| **Ca2+-activated Cl- channels** | Opened by incoming calcium; allows Cl- efflux to amplify depolarization. |

> **Mnemonic for Olfactory Transduction Cascade:**
> **O**dorants **G**et **A**ll **C**ells **C**reating **C**urrents
> *   **O**dorant binds to...
> *   **G**-protein, which activates...
> *   **A**denylyl cyclase, increasing...
> *   **c**AMP, which opens...
> *   **C**ation channels (Ca²⁺/Na⁺ enter), which then opens...
> *   **C**hloride channels (Cl⁻ leaves, amplifying depolarization).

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
