---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 60
---

# Membrane Potential

### Definition and Concept
A membrane potential is the electrical potential difference (voltage) that exists across the [[cell membrane]] of all living cells. It is determined by the difference between the electrical potential in the cytoplasm (inside the cell) and the extracellular space (outside the cell). This separation of positive and negative charges across the lipid bilayer acts like a biological battery. 

There are three primary types of membrane potentials:
1. **[[Resting membrane potential]] (RMP):** The steady-state voltage across the membrane of a quiescent cell.
2. **Graded potential (Local potential):** Non-propagated, localized changes in membrane potential that vary in amplitude depending on the stimulus strength.
3. **[[Action potential]]:** A rapid, all-or-none, propagated electrical impulse that reverses the resting membrane potential and travels along the membrane of excitable cells.

> [!warning] Diagram Alert
> cross section of a cell membrane showing the distribution of positive charges outside and negative charges inside the cell

---

### Role and Significance
The membrane potential serves several critical physiological functions:
* **Excitability:** It is the fundamental basis for the excitability of neurons and muscle fibers. 
* **Signal Transmission:** Rapid changes in the membrane potential generate action potentials, which are essential for transmitting nerve impulses across the [[central nervous system]] and [[peripheral nervous system]].
* **Muscle Contraction:** In muscle cells, the spread of an action potential triggers [[excitation-contraction coupling]], leading to muscle contraction.
* **Cellular Secretion:** In glandular tissue and neuroendocrine cells, changes in membrane voltage trigger the exocytosis of neurotransmitters or Functional Organization Of The Human Body And Control Of Internal Environment.
* **Molecular Transport:** The electrochemical gradients that establish the membrane potential provide the driving force for the secondary active transport of nutrients (like glucose and amino acids) into the cell.

---

### Variations Across the Body
The value of the resting membrane potential varies significantly depending on the specialized function and ion channel distribution of the specific cell type. The inside of the cell is consistently negative relative to the outside.

| Tissue / Cell Type | Approximate Resting Membrane Potential (mV) |
| :--- | :--- |
| **[[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]]** | -80 to -90 |
| **Cardiac ventricular muscle** | -85 to -90 |
| **Spinal motor neuron** | -70 |
| **Smooth muscle** | -50 to -60 (fluctuates) |
| **Sinoatrial node (Pacemaker cells)** | -60 to -40 (unstable/oscillatory) |

---

### Factors Affecting the Membrane Potential
The genesis and maintenance of the membrane potential rely on two major conditions: an unequal distribution of ions across the membrane and the selective permeability of the membrane to these ions.

#### 1. Selective Permeability of the Cell Membrane
* At rest, the cell membrane is virtually impermeable to intracellular proteins and organic anions but contains leak channels that are highly permeable to specific ions.
* The membrane is 50 to 100 times more permeable to **K⁺** than to **Na+** due to abundant **potassium leak channels**. 
* Because K+ can easily diffuse out of the cell down its concentration gradient (taking positive charges with it), the inside of the cell is left electro-negative. 

#### 2. Ion Concentration Gradients
There is a massive disparity in ion concentrations between the [[Chemical acid-base buffer systems|intracellular fluid]] (ICF) and [[extracellular fluid]] (ECF):
* **K⁺:** High inside (~140-150 mEq/L), Low outside (~4-5 mEq/L).
* **Na⁺:** High outside (~140-150 mEq/L), Low inside (~14-15 mEq/L).
* **Cl⁻:** High outside (~100-125 mEq/L), Low inside (~4-9 mEq/L).

#### 3. The Na⁺-K⁺ ATPase Pump
This pump is an electrogenic carrier protein that maintains the concentration gradients essential for the membrane potential.
* It actively transports **3 Na⁺ out** of the cell and **2 K⁺ into** the cell for every molecule of ATP hydrolyzed.
* Because it moves more positive charges out than it brings in, it directly contributes to the net electronegativity of the cell interior (contributing about -4 mV to the RMP).

> **Mnemonic:** 
> **NOKIA 321**
> **N**a+ **O**ut (3), **K**+ **I**n (2), **A**TPase (1 pump).

#### 4. Gibbs-Donnan Equilibrium
The presence of large, negatively charged, non-diffusible intracellular proteins and organic anions inside the cell influences the distribution of diffusible ions (like K+ and Cl-), further pulling K+ into the cell and repelling Cl-, contributing to the resting internal negativity.

> [!warning] Diagram Alert
> mechanism of resting membrane potential showing k leak channels and the sodium potassium pump

---

### Mathematical Determination of Membrane Potential

#### The Nernst Equation
The Nernst equation calculates the equilibrium potential (diffusion potential) for a *single* univalent ion. This is the exact electrical potential required to oppose the chemical concentration gradient, resulting in zero net diffusion for that ion.
* **Equilibrium Potential for K⁺ ($E_K$):** ~ -90 to -94 mV
* **Equilibrium Potential for Na⁺ ($E_{Na}$):** ~ +60 to +61 mV
* **Equilibrium Potential for Cl⁻ ($E_{Cl}$):** ~ -70 mV

#### The Goldman-Hodgkin-Katz (GHK) Equation
Because the cell membrane is permeable to multiple ions simultaneously, the overall membrane potential cannot be determined by a single ion. The Goldman-Hodgkin-Katz equation calculates the actual resting membrane potential by taking into account the concentration gradients of **Na⁺, K⁺, and Cl⁻** as well as the relative **membrane permeability** of each. Because resting permeability to K+ is vastly greater than to Na+, the overall RMP is heavily weighted toward the K+ equilibrium potential.

---

### Clinical Significance: Alterations in Extracellular Potassium
Because the resting membrane potential is primarily determined by K+ dynamics, changes in plasma K+ levels profoundly affect cellular excitability.

* **[[Hyperkalemia]] (Elevated ECF K⁺):** Reduces the concentration gradient for K+ to leave the cell. This shifts the resting membrane potential closer to the firing threshold (depolarization). The cell becomes *more excitable* initially, which can lead to life-threatening [[cardiac arrhythmias]] or muscle spasms.
* **[[Hypokalemia]] (Decreased ECF K⁺):** Increases the concentration gradient, causing more K+ to leave the cell. The cell becomes *hyperpolarized* (more negative), moving further away from the firing threshold. This renders the cell *less excitable*, leading to muscle weakness, paralysis, and cardiac rhythm disturbances.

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
