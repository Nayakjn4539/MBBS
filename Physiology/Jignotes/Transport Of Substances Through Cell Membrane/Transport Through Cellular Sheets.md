---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 59
---

# Transport Through Cellular Sheets

In various parts of the body, substances must be transported all the way through an entire epithelial sheet rather than simply moving across a single cell membrane. This transcellular transport is highly coordinated and relies on the asymmetric distribution of transport proteins across the apical (luminal) and basal-lateral cell membranes.

### Common Locations of Transport Through Cellular Sheets

This specialized form of transport occurs extensively across the following structures:

*   Intestinal epithelium
*   Epithelium of the renal tubules
*   Epithelium of all [[Cholinergic Drugs|exocrine glands]]
*   Epithelium of the gallbladder
*   Membrane of the choroid plexus of the brain

> **Mnemonic:** **I R**eally **E**njoy **G**ood **C**hocolate!
> *   **I**ntestines
> *   **R**enal tubules
> *   **E**xocrine glands
> *   **G**allbladder
> *   **C**horoid plexus

### The Basic Mechanism of Cellular Sheet Transport

The transport of a substance through a cellular sheet generally follows a fundamental two-step process, which relies on the strict structural polarity of epithelial cells:

1.  **Passive Entry:** Either [[simple diffusion]] or [[facilitated diffusion]] allows the substance to enter the cell through the membrane on one side (typically the luminal/apical side).
2.  **Active Exit:** [[Active transport]] is utilized to move the substance through the cell membrane on the opposite side of the cell (typically the basolateral membrane) and into the interstitial space.

> [!warning] Diagram Alert
> basic mechanism of active transport across a layer of epithelial cells showing diffusion at the luminal membrane and active transport at the basolateral membrane

### Example: Transport of Sodium Ions and Water

A classic example of cellular sheet transport is the continuous movement of sodium ions and water across the intestinal epithelium, gallbladder, and renal tubules.

#### 1. Luminal Membrane Dynamics (Entry)
*   The epithelial cells are tightly connected to one another at their luminal poles by tight junctions, which prevents back-leakage of transported substances.
*   The luminal surface is often lined with a brush border that is highly permeable to both sodium ions and water.
*   Due to the favorable concentration gradient and the high membrane permeability, sodium and water readily diffuse from the lumen into the interior of the cell.

#### 2. Basolateral Membrane Dynamics (Exit)
*   At the basal and lateral membranes (the basolateral membrane), sodium ions are forcefully and actively transported out of the cell into the [[extracellular fluid]] of the surrounding connective tissue and blood vessels.
*   This active extrusion creates a very high local sodium ion concentration gradient in the paracellular spaces.

#### 3. Osmotic Coupling
*   The high sodium concentration created in the interstitial fluid produces a strong osmotic gradient.
*   This gradient rapidly induces the [[osmosis]] of water from the cell (and subsequently from the lumen) into the extracellular fluid to maintain osmotic equilibrium.
*   **Result:** The active transport of sodium at the basolateral sides ultimately drives the massive transport of both sodium ions and water across the entire epithelial sheet.

### Summary of Cellular Sheet Transport Phases

| Phase | Anatomical Location | Mechanism | Functional Action |
| :--- | :--- | :--- | :--- |
| **Entry** | Luminal (Apical) Membrane / Brush border | Simple diffusion or Facilitated diffusion | Substance moves down its concentration or electrochemical gradient into the intracellular space. |
| **Extrusion** | Basolateral membrane | Active transport | Solutes are forcefully pumped against their gradient into the extracellular fluid. |
| **Coupling** | Entire epithelial sheet | Osmosis | Water passively follows the actively transported solutes across the tissue to maintain osmotic balance. |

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
