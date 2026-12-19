---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 293
---

# Donnan effect

### The Donnan Effect (Gibbs-Donnan Equilibrium)

The Donnan effect (or Gibbs-Donnan equilibrium) refers to the uneven distribution of diffusible ions across a selectively permeable membrane. This asymmetry is strictly driven by the presence of a non-diffusible charged substance on one side of the membrane—most commonly, negatively charged proteins (Prot−).

#### The Gibbs-Donnan Equation
At equilibrium, the product of the concentrations of a pair of diffusible cations and anions of the same valence on one side of the membrane perfectly equals the product of their concentrations on the opposite side. 
*   **Equation:** `[K+ X] × [Cl− X] = [K+ Y] × [Cl− Y]`
*(Where X and Y represent the two fluid compartments separated by the membrane).*

> [!warning] Diagram Alert
> gibbs donnan equilibrium showing nondiffusible intracellular proteins and asymmetric distribution of potassium and chloride ions across a cell membrane

### Major Physiological Effects in the Body

The unequal distribution of ions resulting from the Donnan effect manifests in three crucial physiological mechanisms:

#### 1. Regulation of Cell Volume and Pressure
*   **The Problem:** Because cells contain high concentrations of non-diffusible charged proteins (Prot−), there are inherently more osmotically active particles inside the cells than in the surrounding [[Chemical acid-base buffer systems|interstitial fluid]]. Since animal cells have flexible walls, this osmotic gradient pulls water inward via [[osmosis]], which would normally cause the cell to progressively swell and eventually rupture. 
*   **The Solution:** The cell relies heavily on the Na+/K+ pump (also known as Na, K ATPase) to actively pump ions back out of the intracellular fluid. Normal cell volume and pressure are thus highly dependent on the continuous operation of this pump to counteract the Donnan effect.

#### 2. Generation of Resting Membrane Potential
*   Because the presence of intracellular proteins forces an asymmetric distribution of permeant ions at equilibrium, an electrical difference is established across the [[cell membrane]]. 
*   The side containing the non-diffusible negative proteins (Side X/inside) becomes negatively charged relative to the protein-free side (Side Y/outside).
*   The exact magnitude of this electrical potential difference can be calculated using the Nernst equation.

#### 3. Ion Movement Across the Capillary Wall
*   The Donnan effect is not limited to the cell membrane; it also occurs across the capillary wall. 
*   Because there are significantly more [[plasma proteins]] in the blood compared to the interstitial fluid, the Donnan effect influences the movement of diffusible ions between these two compartments, impacting overall fluid and electrolyte exchange at the capillary level.

---
**Mnemonic to remember the 3 physiological impacts of the Donnan Effect:**
Think **VPC** (Very Potent Concept)
*   **V**olume of the Cell (requires Na+/K+ pump to prevent swelling)
*   **P**otential (generates the electrical membrane potential)
*   **C**apillaries (influences ion movement across the capillary wall)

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
