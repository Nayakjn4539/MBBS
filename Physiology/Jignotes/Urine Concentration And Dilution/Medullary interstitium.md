---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 351
---

# Medullary interstitium

### Medullary Interstitium: Role in Urine Concentration and Dilution

The ability of the kidneys to excrete urine with varying osmolalities (from as low as 30–50 mOsm/kg H2O to as high as 1200–1400 mOsm/kg H2O) is fundamentally dependent on the generation and maintenance of a hyperosmotic environment in the renal medulla. The medullary interstitium acts as the osmotic driving force that pulls water out of the renal tubules, allowing the body to conserve water during dehydration or excrete excess water during states of fluid overload.

#### The Hyperosmotic Medullary Gradient
To reabsorb water without solute, the kidney must generate a highly hyperosmotic compartment into which water can be drawn passively via osmosis. 
*   **Osmolality Profile:** While the renal cortex is essentially isotonic to plasma (~300 mOsm/kg H2O), the interstitial osmolality increases progressively from the corticomedullary junction down to the tip of the renal papilla, reaching a maximum of 1200 to 1400 mOsm/kg H2O.
*   **Primary Solutes:** The two main solutes contributing to this extreme hyperosmolality are sodium chloride (NaCl) and urea. At maximum concentration, NaCl contributes approximately 600 mOsm/kg H2O, and urea contributes the remaining 600 mOsm/kg H2O.

> [!warning] Diagram Alert
> mechanism of countercurrent multiplication in the loop of henle showing sodium chloride efflux and water reabsorption

#### Mechanism 1: Generation via Countercurrent Multiplication
The [[Loop of Henle]] acts as a **countercurrent multiplier** to build the high solute concentration in the medullary interstitium.
1.  **Thick Ascending Limb (TAL):** This segment is virtually impermeable to water but highly active in solute transport. The Na+-K+-2Cl- symporter (NKCC2) actively pumps NaCl out of the tubular fluid and into the medullary interstitium. This establishes an osmotic gradient (about a 200-mOsm/L difference) between the tubular lumen and the interstitium.
2.  **Thin Descending Limb:** This segment is highly permeable to water (via aquaporin-1 channels) but lacks active solute transport. As tubular fluid flows downward into the hyperosmotic medulla, water moves out by osmosis, concentrating the fluid inside the tubule before it rounds the hairpin turn.
3.  **The Multiplier Effect:** The continuous flow of fresh fluid from the proximal tubule, combined with the repetitive active transport of NaCl in the ascending limb and the passive equilibration of water in the descending limb, multiplies the single 200-mOsm/L gradient into a massive longitudinal gradient (up to 1200–1400 mOsm/kg H2O) along the length of the renal medulla.

#### Mechanism 2: Contribution of Urea Recycling
Urea contributes 40% to 50% of the osmolarity of the medullary interstitium during the formation of concentrated urine.
*   **Permeability in the [[Collecting Duct]]:** The cortical and outer medullary collecting ducts are impermeable to urea, but the inner medullary collecting duct is highly permeable to urea due to the presence of urea transporters (UT-A1 and UT-A3).
*   **Role of [[Antidiuretic Hormone]] (ADH):** In the presence of high ADH, water is avidly reabsorbed in the cortical and outer medullary collecting ducts, heavily concentrating the urea left behind in the tubular fluid. When this urea reaches the inner medulla, it diffuses massively down its concentration gradient into the medullary interstitium.
*   **Recycling:** From the interstitium, urea is secreted back into the thin descending limb of the Loop of Henle via the UT-A2 transporter, traveling back through the nephron to re-enter the medullary interstitium later. This urea recycling efficiently traps urea in the medulla, bolstering the hyperosmotic gradient. A high-protein diet enhances this concentrating ability by providing more urea.

#### Mechanism 3: Maintenance via the [[Vasa Recta]]
The vasa recta are specialized [[peritubular capillaries]] that dip deep into the medulla alongside the loops of Henle. They act as **countercurrent exchangers**.
*   **Passive Exchange:** As the descending vasa recta dive into the hyperosmotic medulla, they lose water and gain solutes. As they ascend back toward the cortex, they regain water and lose solutes back to the interstitium. 
*   **Preventing Washout:** This U-shaped hairpin design, combined with a very sluggish blood flow, prevents the dissipation (washout) of the medullary osmotic gradient while successfully removing the water reabsorbed from the collecting ducts and descending limbs.

> [!warning] Diagram Alert
> urea recycling path from the inner medullary collecting duct into the thin descending limb and interstitium

#### Mechanism 4: Action of Antidiuretic Hormone (ADH / AVP)
The ultimate concentration or dilution of urine is dictated by the presence or absence of antidiuretic hormone (also called arginine vasopressin or AVP), which dictates the water permeability of the distal tubule and collecting duct.

*   **Excreting Concentrated Urine (Antidiuresis):** During water deficit (high plasma osmolality), high levels of ADH are secreted from the posterior pituitary. ADH binds to V2 receptors on the basolateral membrane of principal cells, stimulating the insertion of aquaporin-2 water channels into the apical membrane. Water is rapidly drawn out of the tubular fluid and into the hyperosmotic medullary interstitium, producing a small volume of highly concentrated urine.
*   **Excreting Dilute Urine ([[Water diuresis and osmotic diuresis#Water Diuresis|Water Diuresis]]):** During water excess, ADH levels drop to near zero. The distal tubules and collecting ducts become virtually impermeable to water. The solutes continue to be reabsorbed, but the water remains trapped in the tubular lumen, resulting in a large volume of very dilute urine (as low as 30–50 mOsm/kg H2O).

| Tubular Segment | Active NaCl Transport | Water Permeability | Urea Permeability |
| :--- | :--- | :--- | :--- |
| **Proximal Tubule** | High | High (AQP-1) | Moderate |
| **Thin Descending Limb** | None | High (Osmosis) | High (Secretion via UT-A2) |
| **Thick Ascending Limb** | High (NKCC2 pump) | None (Impermeable) | None |
| **Distal Tubule** | Moderate | Only with ADH | None |
| **Cortical Collecting Duct** | Moderate | Only with ADH | None |
| **Inner Medullary Collecting Duct** | Moderate | Only with ADH | High (Only with ADH via UT-A1/A3) |

> **Mnemonic:** 
> To remember the three major players in urine concentration, remember **C.U.V.**:
> *   **C**ountercurrent multiplier (Loop of Henle) builds the gradient.
> *   **U**rea recycling (Inner Medullary Collecting Duct) boosts the gradient.
> *   **V**asa recta (Capillaries) preserves the gradient.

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
