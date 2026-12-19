---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 68
---

# Ions in Action Potentials

### Overview of Ionic Gradients and Equilibrium Potentials

The generation of Membrane Potentials and [[Action Potential|Action Potentials]] strictly relies on the unequal distribution of specific ions across the [[cell membrane]]. This gradient is maintained by selective ion channels and active transport pumps. 

**Standard Ionic Concentrations and Equilibrium Potentials (Nernst Potentials)**
| Ion | Extracellular Fluid (ECF) | Intracellular Fluid (ICF) | Equilibrium Potential (Nernst) | 
| :--- | :--- | :--- | :--- |
| **[[Sodium]] (Na+)** | ~ 142-150 mEq/L | ~ 14-15 mEq/L | + 60 mV to + 61 mV |
| **[[Potassium]] (K+)** | ~ 4.0-5.5 mEq/L | ~ 140-150 mEq/L | - 90 mV to - 94 mV |
| **[[Calcium]] (Ca2+)** | ~ 2.5 mEq/L | ~ < 0.001 mEq/L | + 130 mV |
| **Chloride (Cl-)** | ~ 100-125 mEq/L | ~ 9-30 mEq/L | - 70 mV |

*Note: The Nernst Equation calculates the potential level that precisely prevents net diffusion of a specific ion down its concentration gradient.*

---

### Role of Ions in the Resting Membrane Potential (RMP)

The [[Resting Membrane Potential]] of a typical neuron is approximately **-70 mV** (and up to -90 mV in skeletal/cardiac muscle). 

*   **Potassium Efflux:** The membrane at rest is about 100 times more permeable to K+ than to Na+ due to open **K+ leak channels** (tandem pore domain channels). K+ continuously diffuses *out* of the cell, making the inside highly negative.
*   **Sodium Influx:** A very slight inward leak of Na+ occurs, making the RMP slightly more positive than the absolute K+ equilibrium potential.
*   **Negatively Charged Intracellular Proteins:** Large non-diffusible intracellular protein anions (A-) cannot leave the cell, maintaining internal negativity.

> [!warning] Diagram Alert
> Cell membrane showing K+ leak channels, Na+/K+ ATPase pump, and intracellular protein anions maintaining the resting membrane potential

---

### Ionic Basis of the Nerve Action Potential

An Action Potential is a rapid, all-or-none change in membrane potential followed by a return to the resting state. 

**1. Depolarization Phase**
*   **Stimulus:** An initial electrical, chemical, or mechanical stimulus brings the membrane to the **threshold potential** (usually -55 mV).
*   **Ion Flux:** Opening of **Voltage-gated Na+ channels**.
*   **Mechanism:** Massive, explosive influx of positively charged Na+ into the cell. 
*   **Result:** The membrane potential rapidly reverses, shooting past zero to approximately +30 mV to +35 mV (the **overshoot**).

**2. Repolarization Phase**
*   **Ion Flux:** Closure (inactivation) of Voltage-gated Na+ channels and opening of **Voltage-gated K+ channels**.
*   **Mechanism:** Na+ entry completely stops. Concurrently, K+ rapidly exits the cell down its electrochemical gradient.
*   **Result:** The loss of positive K+ ions restores the negative internal potential, bringing the membrane back toward the resting level.

**3. Hyperpolarization (After-Hyperpolarization) Phase**
*   **Ion Flux:** Prolonged opening of Voltage-gated K+ channels.
*   **Mechanism:** K+ channels are slow to close, allowing an excess of K+ to leak out of the cell.
*   **Result:** The membrane potential temporarily drops slightly *below* the normal resting potential (closer to the K+ equilibrium potential of -90 mV). 

---

### Special Ion Roles in Cardiac and Smooth Muscle

In addition to Na+ and K+, **Calcium (Ca2+)** plays a critical role in generating action potentials in specific excitable tissues.

*   **Cardiac Muscle Plateau (Phase 2):** After initial Na+-driven depolarization, **L-type Calcium channels** open. The slow, prolonged influx of Ca2+ balances the efflux of K+, creating a prolonged **plateau phase** (~0.2 - 0.3 seconds). This prevents tetanization of the heart muscle and initiates [[excitation-contraction coupling]].
*   **Sinoatrial Node & Smooth Muscle:** The upstroke of the action potential in cardiac pacemaker cells and visceral smooth muscle is driven primarily by **Ca2+ influx** rather than Na+ influx. 

> [!warning] Diagram Alert
> Graph comparing the fast spike-like action potential of a neuron (Na+/K+ driven) versus the plateau action potential of a cardiac myocyte (Na+/Ca2+/K+ driven)

---

### Restoring Ionic Gradients: The Na+/K+ ATPase Pump

Action potentials cause a minute shift in intracellular Na+ and K+ concentrations. To maintain long-term excitability, the cell must reset its concentration gradients.

*   **Transporter:** **Na+/K+ ATPase pump**
*   **Action:** Actively transports **3 Na+ OUT** of the cell and **2 K+ INTO** the cell against their concentration gradients.
*   **Energy:** Requires [[Adenosine Triphosphate|ATP]] (highly metabolically demanding).
*   **Electrogenic Nature:** Because it moves 3 positive charges out for every 2 it brings in, it contributes a net negative charge (about -4 mV) to the RMP.

> **Mnemonic:** **PUMPKIN** - **PUMP** **K** **IN** (The Na+/K+ pump forces Potassium INside the cell).

---

### Applied Physiology and Clinical Significance

#### 1. [[Hyperkalemia]] and [[Hypokalemia]]
Because the Resting Membrane Potential is highly sensitive to extracellular K+:
*   **Hyperkalemia (High ECF K+):** Moves the RMP closer to threshold, initially causing neuronal and muscular hyperexcitability (leading to cardiac arrhythmias and tall T-waves). However, severe hyperkalemia prevents Na+ channel resetting, leading to paralysis and [[cardiac arrest]].
*   **Hypokalemia (Low ECF K+):** Increases the gradient for K+ to leak out, causing hyperpolarization. The cell becomes less excitable, leading to muscle weakness and prolonged QT intervals.

#### 2. Local Anesthetics (e.g., [[Lidocaine]], Bupivacaine)
*   **Mechanism:** These drugs bind directly to the intracellular side of **Voltage-gated Na+ channels**, blocking Na+ influx.
*   **Result:** They prevent the threshold from being reached, thereby blocking the generation and conduction of Action Potentials in sensory nerves, effectively eliminating pain perception.

#### 3. Neurotoxins
*   **Tetrodotoxin (TTX):** Found in pufferfish; highly specific and potent blocker of extracellular Voltage-gated Na+ channels, causing rapid, fatal flaccid paralysis.
*   **Tetraethylammonium (TEA):** Selectively blocks Voltage-gated K+ channels, severely prolonging the repolarization phase of the action potential.

#### 4. Channelopathies
*   Genetic defects in ion channels result in various diseases. Mutations in Na+, K+, or Cl- channels in skeletal muscle lead to conditions like **Hyperkalemic periodic paralysis** or **Myotonia congenita** (prolonged muscle contraction due to delayed repolarization).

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
