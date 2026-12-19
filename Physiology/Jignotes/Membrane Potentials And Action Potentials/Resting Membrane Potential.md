---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 61
---

# Resting Membrane Potential

### Definition of Resting Membrane Potential

The Resting Membrane Potential (RMP) is the electrical voltage difference across the [[cell membrane]] of an excitable cell during its resting, unstimulated state. It represents a state of electrical polarization in which the interior of the cell is negatively charged relative to the positively charged extracellular environment. 

### Where the Resting Membrane Potential Exists

While a [[membrane potential]] exists across the [[plasma membrane]] of virtually all cells in the human body, it is highly dynamic and holds specialized physiological significance in excitable tissues. These tissues rely on the RMP as a baseline state to generate electrical signals like the [[action potential]]. The magnitude of the RMP varies depending on the specific cell type:

| Cell / Tissue Type | Normal RMP Value |
| :--- | :--- |
| **[[Neuron]]** | -70 mV |
| **[[Physiological Anatomy of Skeletal Muscle\|Skeletal Muscle]]** | -80 to -90 mV |
| **Cardiac Ventricular Muscle** | -90 mV |
| **Sinoatrial Node** (Pacemaker cells) | -60 to -40 mV (Oscillatory/Restless) |
| **Smooth Muscle** | -50 to -60 mV |

### Origin and Genesis of the Resting Membrane Potential

The genesis of the Resting Membrane Potential is driven by the unequal distribution of ions and the selective permeability properties of the cell membrane. The core mechanisms underlying its origin include:

*   **Selective Permeability of the Membrane:** The resting cell membrane is highly selective and is approximately 50 to 100 times more permeable to potassium ions ($K^+$) than to sodium ions ($Na^+$). This high permeability is primarily due to the presence of potassium leak channels (tandem pore domain channels) that remain open even in the resting state, allowing $K^+$ to diffuse freely.
*   **Concentration Gradients:** There is a high concentration of $K^+$ in the [[Chemical acid-base buffer systems|intracellular fluid]] and a high concentration of $Na^+$ and $Cl^-$ in the [[extracellular fluid]]. Because the membrane is highly permeable to $K^+$, these positively charged ions continuously diffuse out of the cell down their concentration gradient, leaving behind a net negative charge.
*   **Gibbs-Donnan Equilibrium:** The intracellular compartment contains large, non-diffusible intracellular proteins, sulfates, and phosphates (anions). These negatively charged molecules cannot cross the cell membrane, ensuring that the interior of the cell becomes increasingly electronegative as $K^+$ cations leak out.
*   **Contribution of Sodium Diffusion:** A minute amount of $Na^+$ continuously leaks into the cell down its steep electrochemical gradient. This slight influx of positive charge pulls the final RMP slightly positive relative to the pure equilibrium potential of potassium. 

**Mathematical Models Defining the Origin:**
1.  **Nernst Equation:** Calculates the equilibrium potential ($E_k$) for a single ion at which the electrical gradient perfectly opposes the chemical concentration gradient. For $K^+$, the Nernst potential is approximately -90 mV to -94 mV. 
2.  **Goldman-Hodgkin-Katz Equation:** Computes the true RMP by accounting for the concentration gradients and the relative membrane permeabilities of all major contributing ions simultaneously ($Na^+$, $K^+$, and $Cl^-$). 

> [!warning] Diagram Alert
> schematic representation of a cell membrane showing the distribution of Na+, K+, Cl-, and non-diffusible anions with their respective concentration gradients and the Na+-K+ ATPase pump

### Maintenance of the Resting Membrane Potential

While selective diffusion establishes the RMP, the [[Na+-K+ ATPase]] (commonly known as the [[sodium-potassium pump]]) is strictly responsible for maintaining it over time. 

*   **Active Transport Mechanism:** This pump utilizes metabolic energy from [[adenosine triphosphate]] (ATP) to actively transport 3 $Na^+$ ions *out* of the cell and 2 $K^+$ ions *into* the cell against their respective concentration gradients. 
*   **Electrogenic Pump Role:** Because it constantly extrudes more positive charges than it brings in (a 3:2 stoichiometric ratio), the sodium-potassium pump is electrogenic. It continuously contributes a small net negative charge (approximately -4 mV) to the interior of the cell, perfectly offsetting the slow passive leak of ions and stabilizing the RMP.
*   **Metabolic Requirement:** This active "recharging" process consumes a significant portion of the cell's metabolic energy to prevent the concentration gradients from dissipating after the firing of multiple action potentials.

**💡 *Easy to Remember Mnemonics!***
*   **For Ion Distribution:** Think of a **"Salty Banana"**. Bananas are rich in [[potassium]] (high $K^+$ inside the cell), and you sprinkle salt on the outside (high $Na^+$ and $Cl^-$ outside the cell).
*   **For Pump Function:** Remember **"PUMPKIN"** $\rightarrow$ **Pump** **K** **IN**! The Na+-K+ ATPase pumps 2 $K^+$ *in* and 3 $Na^+$ *out*.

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
