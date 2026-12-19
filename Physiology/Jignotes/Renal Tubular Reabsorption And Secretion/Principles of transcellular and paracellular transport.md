---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 332
---

# Principles of transcellular and paracellular transport

### Principles of Renal Tubular Transport

The processes of [[tubular reabsorption]] and [[tubular secretion]] determine the final composition of urine by transporting substances between the tubular lumen and the [[peritubular capillaries]]. Transport across the renal tubular epithelium occurs via two primary routes: the transcellular pathway and the paracellular pathway. 

> [!warning] Diagram Alert
> schematic showing a renal tubular epithelial cell with transcellular arrows passing through apical and basolateral membranes, and paracellular arrows passing between cells through tight junctions

#### 1. The Transcellular Pathway
Substances traveling through the transcellular pathway must cross two major barriers: the apical membrane (facing the tubular lumen) and the basolateral membrane (facing the renal interstitium and blood). This route utilizes both active and passive transport mechanisms.

**Primary Active Transport**
*   **Mechanism:** Direct utilization of ATP to move solutes against their electrochemical gradients.
*   **Key Example:** The Na+-K+ ATPase pump is localized exclusively on the basolateral membrane of tubular cells. 
*   **Function:** It actively extrudes 3 Na+ ions out of the cell into the [[Chemical acid-base buffer systems|interstitial fluid]] while bringing 2 K+ ions into the cell. 
*   **Physiological Impact:** This continuous pumping maintains a low intracellular sodium concentration (approx. 12 mEq/L) and a high intracellular potassium concentration (approx. 140 mEq/L), creating a net negative intracellular potential of about -70 mV. This steep electrochemical gradient is the main driving force for sodium entry at the apical surface.

**Secondary Active Transport**
*   **Mechanism:** Utilizes the energy stored in an electrochemical gradient (established by primary active transport) to move other substances against their own gradients.
*   **Cotransport (Symport):** Carrier proteins on the apical membrane bind Na+ along with other nutrients. Because Na+ strongly desires to enter the cell (due to the concentration and electrical gradients created by the [[Na+-K+ ATPase]]), it "drags" other molecules into the cell with it. 
    *   *Examples:* Sodium-glucose cotransporters (SGLT) and sodium-amino acid cotransporters.
*   **Counter-transport (Antiport):** The inward movement of Na+ is coupled with the outward secretion of another substance into the tubular lumen.
    *   *Example:* The Na+-H+ exchanger (NHE) secretes hydrogen ions into the lumen while reabsorbing sodium.

**Passive Transport (Diffusion and Facilitated Diffusion)**
*   Once substances are actively transported into the cell (e.g., glucose or amino acids), they build up high intracellular concentrations.
*   They subsequently exit the cell across the basolateral membrane into the interstitial fluid via [[facilitated diffusion]] down their concentration gradients.

#### 2. The Paracellular Pathway
The paracellular pathway involves the movement of water and solutes through the intercellular spaces between adjacent epithelial cells.

*   **Tight Junctions:** Epithelial cells are joined at their apical surfaces by tight junctions (zonula occludens). While these junctions restrict movement, they are not completely impermeable.
*   **Passive Diffusion:** Ions such as K+, Ca2+, Cl-, and Mg2+ can diffuse through these junctions if there is a favorable concentration or electrical gradient. For instance, a positive luminal voltage in certain nephron segments drives the paracellular reabsorption of cations.
*   **Solvent Drag:** As water is reabsorbed across the epithelium via [[osmosis]], it can carry dissolved solutes along with it through the paracellular spaces.

#### 3. Water Transport: Osmosis and Bulk Flow
*   **Osmosis:** The active reabsorption of solutes (primarily NaCl) creates a hyperosmotic environment in the renal interstitium. This osmotic gradient drives water reabsorption. 
*   **Transcellular Water Transport:** Water moves through the cells utilizing specific water channels known as [[aquaporins]] (e.g., AQP-1 in the proximal tubule).
*   **Paracellular Water Transport:** Water also moves directly through the tight junctions between cells.
*   **Ultrafiltration (Bulk Flow):** Once water and solutes reach the interstitial fluid, they are drawn into the peritubular capillaries by bulk flow. This movement is driven by the net reabsorptive forces, which are dictated by high capillary colloid osmotic pressure and low capillary hydrostatic pressure.

### Comparison of Transport Pathways

| Feature | Transcellular Pathway | Paracellular Pathway |
| :--- | :--- | :--- |
| **Route of Transport** | Through the interior of the epithelial cell | Between adjacent [[Simple diffusion\|epithelial cells]] |
| **Barriers Crossed** | Apical membrane and basolateral membrane | Tight junctions and lateral intercellular spaces |
| **Energy Requirement** | Frequently utilizes ATP (Primary and Secondary Active) | Passive process (Driven by electrical or osmotic gradients) |
| **Solute Selectivity** | Highly selective (depends on specific carrier proteins and channels) | Less selective (depends on tight junction permeability and size/charge) |
| **Water Transport** | Mediated largely by aquaporins | Driven by osmotic gradients |

> **Mnemonic for Renal Tubular Sodium Transport:**
> Remember that Na+ takes a **CAB** to get back into the blood:
> **C** - **C**otransport (Secondary active transport at the apical membrane)
> **A** - **A**ctive transport (Na+/K+ ATPase at the basolateral membrane)
> **B** - **B**etween cells (Paracellular pathway via tight junctions)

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
