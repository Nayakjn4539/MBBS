---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 291
---

# Osmolality and Osmolarity

### Definitions and Core Concepts

In the context of the regulation of body fluids, it is crucial to understand the concentration of osmotically active particles. The terms osmolality and osmolarity are often used interchangeably in clinical medicine, but they have distinct physical definitions based on whether the solvent is measured by mass or by volume.

*   **Osmolarity**: The number of osmoles of solute per liter of solution (Osm/L).
*   **Osmolality**: The number of osmoles of solute per kilogram of solvent (Osm/kg H2O).

*Mnemonic:* 
To remember the difference:
*   Osmola**R**ity = per lite**R**
*   Osmola**L**ity = per ki**L**ogram

> [!warning] Diagram Alert
> A visual representation of a beaker showing Osmolarity (measuring total volume of solution in Liters) vs. Osmolality (measuring exact mass of the water solvent in kilograms)

### Differences Between Osmolality and Osmolarity

| Feature | Osmolarity | Osmolality |
| :--- | :--- | :--- |
| **Denominator Unit** | 1 Liter of solution | 1 Kilogram of solvent (water) |
| **Temperature Dependency** | Volume expands/contracts with temperature; thus, osmolarity changes with temperature. | Mass does not change with temperature; thus, osmolality is constant regardless of temperature. |
| **Clinical Usage** | Commonly used in clinical calculations because measuring fluid volume (Liters) is easier. | More accurate for scientific measurements; reported by laboratory osmometers. |
| **Impact of Large Solutes** | High levels of [[plasma proteins]] or [[lipids]] reduce the water fraction per liter, making calculated osmolarity less accurate. | Remains highly accurate even if protein or lipid levels fluctuate, as it only measures the solvent mass. |

*Note:* In dilute solutions like human body fluids, the density of water is approximately 1.0 kg/L. Because of this, the numerical difference between osmolarity and osmolality is extremely small and they are used almost synonymously in medical practice. 

### Normal Values and Osmotic Equilibrium

*   **Normal Range**: The normal plasma osmolality in humans strictly ranges between **280 to 295 mOsm/kg H2O** (often rounded to ~300 mOsm/L for physiological approximations). 
*   **Osmotic Equilibrium**: The [[extracellular fluid]] (ECF) and [[Chemical acid-base buffer systems\|intracellular fluid]] (ICF) are in continuous osmotic equilibrium. Water moves freely across most [[Cell Membrane|cell membranes]] via [[aquaporins]] to ensure that the osmolality of the ICF exactly matches the osmolality of the ECF.

### Clinical Calculation of Plasma Osmolarity

In clinical settings, an estimated serum osmolarity can be calculated using the concentrations of the three most abundant solutes in the extracellular fluid: [[sodium]], [[glucose]], and urea (measured as blood urea nitrogen or BUN).

**Formula**:
> **Calculated Osmolarity = 2 × [Na+] + ([Glucose] / 18) + ([BUN] / 2.8)**

*   **2 × [Na+]**: Sodium is the dominant cation in the ECF. It is multiplied by 2 to account for its accompanying anions (primarily chloride and bicarbonate).
*   **[Glucose] / 18**: Converts glucose concentration from mg/dL to mmol/L.
*   **[BUN] / 2.8**: Converts BUN concentration from mg/dL to mmol/L.

### Effective vs. Ineffective Osmoles (Tonicity)

While all dissolved particles contribute to the absolute *osmolality* of a fluid, not all particles cause water to shift across the cell membrane. This functional aspect is described by tonicity or **effective osmolality**.

*   **Effective Osmoles**: Solutes that cannot freely cross the cell membrane (e.g., sodium, glucose in the absence of insulin, [[mannitol]]). They exert an [[osmotic pressure]] that pulls water across the membrane.
*   **Ineffective Osmoles**: Solutes that rapidly cross the cell membrane (e.g., urea, [[Alcohol - Acute and Chronic|ethanol]]). Because they equilibrate quickly on both sides of the membrane, they do not create a sustained osmotic gradient and do not cause long-term water shifts.

### Tonicity of Intravenous Fluids

Tonicity defines the effect of a solution on cell volume:
*   **Isotonic solutions** (e.g., **0.9% NaCl**, **5% Dextrose in Water** initially): Have the same effective osmolality as plasma. Cells neither shrink nor swell. The entire volume remains in the extracellular fluid compartment.
*   **Hypotonic solutions** (e.g., **0.45% NaCl**): Have a lower effective osmolality than plasma. Water moves *into* the cells, causing them to swell. Used to treat intracellular dehydration (e.g., [[hypernatremia]]).
*   **Hypertonic solutions** (e.g., **3% NaCl**): Have a higher effective osmolality than plasma. Water moves *out* of the cells, causing them to shrink. Clinically used to treat severe [[hyponatremia]] or to reduce [[cerebral edema]] (e.g., using hypertonic mannitol).

> [!warning] Diagram Alert
> Illustration of three red blood cells placed in Isotonic (normal biconcave shape), Hypotonic (swollen/bursting cell), and Hypertonic (shriveled/crenated cell) solutions, demonstrating the effect of tonicity on cell volume.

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
