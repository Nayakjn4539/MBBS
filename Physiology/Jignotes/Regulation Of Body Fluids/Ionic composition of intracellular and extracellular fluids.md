---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 290
---

# Ionic composition of intracellular and extracellular fluids

### Basic Principles of Body Fluid Composition

The human body is composed of approximately 60% water (in an average adult male, this equates to roughly 42 liters of [[total body water]]). This fluid is distributed into two primary compartments that contain distinct ionic profiles, which are crucial for maintaining cellular homeostasis, generating electrical gradients, and driving physiological processes. 

*   **Macroscopic Electroneutrality**: Within any single fluid compartment, the total concentration of positively charged ions (cations) perfectly equals the total concentration of negatively charged ions (anions).
*   **Osmotic Equilibrium**: Because water moves freely across most cell membranes via [[aquaporins]], the osmolality of the [[Chemical acid-base buffer systems|intracellular fluid]] and [[extracellular fluid]] is identical (approximately 280–295 mOsm/kg H2O) despite their markedly different specific ionic compositions.
*   **Gibbs-Donnan Effect**: The presence of large, non-diffusible negatively charged proteins inside cells and in the [[Blood|blood plasma]] subtly affects the distribution of diffusible ions (like Cl⁻ and K⁺) across the semipermeable membranes.

> [!warning] Diagram Alert
> Bar chart comparing the concentrations of major cations (Na+, K+, Mg2+, Ca2+) and anions (Cl-, HCO3-, Phosphates, Proteins) in the ECF versus the ICF

---

### Extracellular Fluid (ECF) Compartment

The Extracellular fluid comprises about one-third of the total body water (approximately 14 Liters) and acts as the internal environment of the body. Its electrolyte composition closely resembles that of primordial seawater. 

*   **Dominant Cation**: **[[Sodium]] (Na⁺)** is the primary cation, making up the vast majority of the osmotically active particles in the ECF.
*   **Dominant Anions**: **Chloride (Cl⁻)** and **[[Bicarbonate Buffer|Bicarbonate]] (HCO₃⁻)** are the primary anions balancing the high sodium concentration.
*   **Subcompartments**: The ECF is further divided into blood plasma and interstitial fluid. Their ionic compositions are nearly identical, with the exception that plasma contains a significantly higher concentration of [[plasma proteins]] (like [[albumin]]), which creates oncotic pressure.

### Intracellular Fluid (ICF) Compartment

The Intracellular fluid makes up about two-thirds of the total body water (approximately 28 Liters) and provides the specialized microenvironment required for intracellular enzymatic reactions and metabolism.

*   **Dominant Cations**: **[[Potassium]] (K⁺)** is the most abundant cation, followed by **[[Magnesium]] (Mg²⁺)**.
*   **Dominant Anions**: **Inorganic phosphate (PO₄³⁻)** and negatively charged **intracellular proteins** (protein anions) are the major counterbalancing negative charges. 
*   **Trace Ions**: Resting intracellular **[[Calcium]] (Ca²⁺)** is kept at extremely low levels (often isolated within the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] or [[endoplasmic reticulum]]), creating a steep gradient that allows calcium to act as a powerful second messenger upon entry.

---

### Quantitative Comparison of Ionic Concentrations

*Note: Normal physiological values can vary slightly depending on the specific tissue type (e.g., spinal motor neurons vs. skeletal muscle).*

| Ion | Extracellular Fluid (mmol/L) | Intracellular Fluid (mmol/L) |
| :--- | :--- | :--- |
| **Sodium (Na⁺)** | 145 – 150 | 12 – 15 |
| **Potassium (K⁺)** | 4.5 – 5.5 | 140 – 150 |
| **Calcium (Ca²⁺)** *(ionized)* | 1.2 – 2.5 | ~ 0.0001 |
| **Magnesium (Mg²⁺)** | 1.5 | 20 |
| **Chloride (Cl⁻)** | 110 – 125 | 5 – 9 |
| **Bicarbonate (HCO₃⁻)** | 21 – 27 | 5 – 10 |
| **[[Phosphate]] (PO₄³⁻)** | 2 | 60 |

---

### Mnemonic for Fluid Compartment Electrolytes

> **"A Cell is like a Salty Banana"**
> *   **Inside the banana (ICF)**: High in **Potassium** (and Phosphates).
> *   **Outside the banana (ECF)**: Sprinkled with **Salt** (high in **Sodium** and **Chloride**).

---

### Physiological Significance of the Ionic Gradients

The stark contrast in ionic composition between the ICF and ECF is not an accident; it is actively maintained and serves several critical physiological functions:

1.  **Generation of the [[Resting Membrane Potential]] (RMP)**: The high permeability of the cell membrane to K⁺ (via K+ leak channels) allows K⁺ to diffuse out of the cell down its concentration gradient. This leaves non-diffusible protein anions behind, establishing a negative charge inside the cell (usually between -70 mV and -90 mV).
2.  **Generation of [[Action Potential|Action Potentials]]**: 
    *   *Depolarization* is driven by the rapid influx of **Na⁺** moving down its steep electrochemical gradient into the cell.
    *   *Repolarization* is driven by the efflux of **K⁺** moving out of the cell.
3.  **Active Maintenance by the Na+-K+ ATPase Pump**: Because ions continuously leak across the membrane, the [[sodium-potassium pump]] expends [[Adenosine Triphosphate|ATP]] to actively extrude 3 Na⁺ ions from the cell in exchange for bringing 2 K⁺ ions back in. This maintains the steep concentration gradients and helps regulate cell volume.
4.  **[[Secondary Active Transport]]**: The massive inward-directed Na⁺ gradient provides the kinetic energy for the cotransport (symport) and countertransport (antiport) of other vital substances, such as the absorption of [[glucose]] and [[amino acids]] across the gastrointestinal mucosa and renal tubules.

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
