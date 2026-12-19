---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 292
---

# Osmotic water movement

### Principles of Osmotic Water Movement

[[Osmosis]] is defined as the net diffusion of water across a selectively permeable membrane. It is driven by a concentration gradient, where water moves from an area of higher water concentration (lower solute concentration) to an area of lower water concentration (higher solute concentration). 

*   **[[Osmotic pressure]]:** The exact amount of pressure required to stop the occurrence of osmosis. It is determined by the number of osmotically active particles in a solution, not by their mass.
*   **Gibbs-Donnan effect:** The presence of non-diffusible, negatively charged intracellular proteins affects the distribution of diffusible ions. To prevent continuous osmotic water influx and cellular rupture due to these proteins, the Na+-K+ pump continuously actively extrudes 3 Na+ for every 2 K+ brought into the cell, effectively maintaining cellular volume.

> [!warning] Diagram Alert
> schematic representation showing two fluid compartments separated by a semipermeable membrane, illustrating the movement of water from the compartment with lower solute concentration to the compartment with higher solute concentration until hydrostatic pressure balances osmotic pressure

### Osmolality vs. Osmolarity

While often used interchangeably in clinical medicine because the differences in dilute body fluids are minimal, there is a technical distinction:
*   **Osmolality:** The number of osmoles per kilogram of water (mOsm/kg H2O).
*   **Osmolarity:** The number of osmoles per liter of solution (mOsm/L).

**Calculation of Plasma Osmolarity:**
The normal osmolarity of the [[extracellular fluid]] is approximately 290 mOsm/L. It can be estimated clinically using the following formula:

**Calculated Plasma Osmolarity = $2 \times [Na^+] + \frac{[Glucose]}{18} + \frac{[BUN]}{2.8}$**
*(Note: [Na+] is measured in mEq/L, while Glucose and Blood Urea Nitrogen (BUN) are measured in mg/dL. The constants 18 and 2.8 convert mg/dL to mmol/L).*

### Effective vs. Ineffective Osmoles

The ability of a solute to drive water movement across a cell membrane depends on the membrane's permeability to that solute.
*   **Effective osmoles:** Solutes that cannot freely cross the cell membrane (e.g., sodium chloride, [[mannitol]]). They generate an effective osmotic pressure and cause fluid shifts.
*   **Ineffective osmoles:** Solutes that readily cross the cell membrane (e.g., urea). They contribute to the total measured laboratory osmolarity but do not cause long-term osmotic water movement across the cell membrane. 

### Tonicity and Fluid Shifts

Tonicity describes the effective osmolality of a solution relative to normal plasma. It determines the direction of osmotic water movement when a cell is exposed to the solution. The extracellular fluid (ECF) and [[Chemical acid-base buffer systems|intracellular fluid]] (ICF) are normally in osmotic equilibrium due to the presence of [[aquaporins]] (water channels) in cell membranes. 

| Solution Type | Definition | Effect on Cell Volume | Clinical Examples |
| :--- | :--- | :--- | :--- |
| **Isotonic solution** | Has the same effective osmotic pressure as plasma. | No net water movement; cell size remains unchanged. | 0.9% NaCl (Normal Saline), 5% Dextrose in water (initially). |
| **Hypotonic solution** | Has a lower effective osmotic pressure than plasma. | Water moves into the cell; cell swells. | 0.45% NaCl (Half-Normal Saline). |
| **Hypertonic solution** | Has a higher effective osmotic pressure than plasma. | Water moves out of the cell; cell shrinks. | 3% NaCl, Mannitol solution. |

> **Mnemonic for Tonicity:**
> *   **Hypo**tonic solutions make the cell swell like a **hippo**!
> *   **Hyper**tonic solutions make the cell **hyper**active and skinny (shrinks)!

### Clinical Applications of Osmotic Water Movement

#### 1. Management of Elevated Intracranial Pressure
*   In conditions like severe head trauma or cerebrovascular accidents (strokes), interstitial fluid accumulates in the brain, causing [[cerebral edema]] and dangerously high intracranial pressure.
*   **Treatment:** Intravenous infusion of mannitol. Since mannitol is an effective osmole that does not cross the intact Blood-Brain Barrier, it dramatically increases the osmolarity of the plasma. This creates an osmotic gradient that pulls water out of the brain tissue and into the vascular space, thereby reducing intracranial pressure.

#### 2. Brain Cell Volume Regulation in Hyponatremia
*   **Acute [[Hyponatremia]]:** A sudden drop in ECF sodium concentration causes water to rapidly shift into brain cells, leading to acute cerebral edema and potentially fatal neurological symptoms.
*   **Chronic Hyponatremia:** If the hyponatremia develops slowly, brain cells adapt by transporting intracellular solutes (e.g., K+, Na+, and organic osmolytes) out of the cell. This lowers intracellular osmolarity and prevents excessive water influx, allowing the brain cell volume to remain near normal.

#### 3. Osmotic Demyelination Syndrome
*   If chronic hyponatremia is corrected too rapidly with hypertonic saline, the ECF suddenly becomes hypertonic relative to the adapted, solute-depleted brain cells.
*   Water rapidly shifts out of the neurons and glial cells, causing them to shrink. 
*   This severe shrinkage damages the myelin sheath, specifically in the pons, leading to an irreversible, often fatal condition called osmotic demyelination syndrome (formerly known as central pontine myelinolysis). Therefore, corrections of chronic hyponatremia must be done slowly.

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
