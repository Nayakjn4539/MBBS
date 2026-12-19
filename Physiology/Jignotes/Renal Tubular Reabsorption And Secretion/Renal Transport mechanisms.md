---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 333
---

# Renal Transport mechanisms

# Renal Tubular Reabsorption and Secretion: Transport Mechanisms

## Basic Routes of Transport
Once the glomerular filtrate enters the renal tubules, substances are reabsorbed into the [[Chemical acid-base buffer systems|interstitial fluid]] and subsequently into the [[peritubular capillaries]]. Transport across the tubular epithelium occurs via two main routes:
*   **Transcellular pathway**: Transport *through* the [[Simple diffusion|epithelial cells]]. Solutes must cross the apical membrane (luminal side) and then the basolateral membrane using active or passive transport mechanisms.
*   **Paracellular pathway**: Transport *between* the cells, moving across the tight junctions and lateral intercellular spaces via simple diffusion.

> [!warning] Diagram Alert
> mechanism of active transport across the tubular epithelial cell showing transcellular and paracellular pathways

## Mechanisms of Solute and Water Transport

### 1. Primary Active Transport
Movement of solutes against their electrochemical gradient, directly utilizing energy from the hydrolysis of [[adenosine triphosphate]] (ATP).
*   **Na+,K+-ATPase pump**: The most prominent primary active transporter, located extensively on the basolateral membrane of tubular cells throughout most of the [[nephron]].
*   **Mechanism**: Pumps 3 Na+ out of the cell into the interstitium and 2 K+ into the cell.
*   **Result**: Maintains a **low intracellular Na+ concentration** (approx. 12 mEq/L) and a **negative intracellular electrical potential** (approx. -70 mV). This creates a powerful driving force for Na+ to passively diffuse from the tubular lumen into the cell.
*   **Other Examples**: H+-ATPase, H+,K+-ATPase, and Ca2+-ATPase.

### 2. Secondary Active Transport
Movement of two or more substances interactively, where the transport of one substance against its concentration gradient is driven by the energy stored in the concentration gradient of another substance (usually Na+).
*   **Co-transport (Symport)**: Both substances move in the same direction across the membrane.
    *   *Examples*: Sodium-glucose co-transporters (SGLT1, SGLT2), Na+/amino acid symporter, Na+-K+-2Cl- symporter (NKCC2) in the thick ascending limb.
*   **Counter-transport (Antiport/Exchange)**: Substances move in opposite directions across the membrane.
    *   *Example*: Na+/H+ antiporter (NHE3) in the proximal tubule. Na+ enters the cell down its gradient, providing energy to extrude H+ into the tubular lumen against its gradient.

### 3. Passive Transport (Diffusion)
Movement of solutes down their concentration or electrical gradients without direct energy expenditure.
*   **Simple Diffusion**: Ions like Cl- and urea diffuse passively across the paracellular pathway or transcellular pathway following osmotic and electrical gradients.
*   **[[Facilitated Diffusion]]**: Solutes move down their gradient using specific carrier proteins (e.g., [[Glucose Transporters|GLUT1]] and GLUT2 for glucose exit across the basolateral membrane).

### 4. Osmosis
The passive movement of water across a selectively permeable membrane from an area of low solute concentration to an area of high solute concentration.
*   Water transport is always passive and tightly coupled to solute (especially Na+) reabsorption.
*   Mediated by specific water channels called **[[aquaporins]]** (e.g., AQP-1 in the proximal tubule and descending limb; AQP-2 in the collecting duct, regulated by [[antidiuretic hormone]]).

### 5. Pinocytosis (Vesicular Transport)
A form of [[endocytosis]] used to reabsorb larger molecules, such as small amounts of filtered [[Protein|proteins]] and peptides in the proximal tubule. The membrane invaginates, pinches off to form an intracellular vesicle, and digests the protein into [[amino acids]] that are then released into the interstitial fluid.

## Ultrafiltration (Bulk Flow) into Peritubular Capillaries
Once water and solutes accumulate in the renal interstitium, they are taken up by the peritubular capillaries through **bulk flow** (ultrafiltration). This process is governed by [[Starling forces]]:
*   **High colloid osmotic pressure** in the peritubular capillaries (due to proteins left behind during glomerular filtration) favors reabsorption.
*   **Low hydrostatic pressure** in the peritubular capillaries favors reabsorption.
*   Net reabsorption pressure is normally around +10 mm Hg, ensuring rapid clearance of interstitial fluid into the systemic circulation.

## Tubular Transport Maximum (Tm)
For most actively reabsorbed or secreted substances, there is a limit to the rate at which the renal tubules can transport them.
*   **Cause**: Saturation of the specific carrier proteins and enzymes involved in the transport process.
*   *Example (Glucose)*: The transport maximum for glucose is ~375 mg/min. When the filtered load exceeds this limit (as seen in [[diabetes mellitus]]), the excess glucose cannot be reabsorbed and spills into the urine ([[glycosuria]]).
*   **[[Transport maximum and renal splay#Renal Splay|Renal Splay]]**: The phenomenon where glucose begins to appear in the urine before the absolute Tm is reached, due to morphological and functional differences (different transport capacities) among the millions of nephrons.

## Summary of Segment-Specific Transport Mechanisms

| Nephron Segment | Major Solute Transport Mechanisms | Water Permeability |
| :--- | :--- | :--- |
| **Proximal Tubule** | Active Na+ reabsorption via Na+/H+ antiporter, [[SGLT]]. Co-transport of glucose, amino acids. Secretion of organic acids/bases. | **High** (Isosmotic reabsorption via AQP-1) |
| **Descending Loop of Henle** | Highly permeable to water. Passive diffusion of small amounts of solutes. | **High** (passive) |
| **Ascending Loop of Henle (Thick)** | Active reabsorption of Na+, K+, Cl- via Na+-K+-2Cl- symporter (NKCC2). Paracellular absorption of Ca2+, Mg2+. | **Impermeable** |
| **Early Distal Tubule** | Active reabsorption of Na+ and Cl- via Na+-Cl- symporter (NCC). | **Impermeable** |
| **Late Distal Tubule & [[Collecting Duct]]** | **[[Principal cells]]**: Na+ reabsorption via epithelial sodium channels (ENaC), K+ secretion. <br> **[[Intercalated cells]]**: H+ secretion, HCO3- reabsorption. | **Variable** (Highly dependent on antidiuretic hormone via AQP-2) |

*Mnemonic to remember Diuretic Targets based on Transport Mechanisms:*
**P-L-D-C** -> **P**eople **L**ove **D**iuretic **C**hemistry
*   **P**roximal tubule: Carbonic anhydrase inhibitors (blocks NaHCO3 reabsorption)
*   **L**oop of Henle (Thick): Loop diuretics (blocks NKCC2)
*   **D**istal tubule: Thiazides (blocks NCC)
*   **C**ollecting duct: K-sparing diuretics (blocks ENaC / Aldosterone receptors)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
