---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 52
---
# Osmosis

### Osmosis: Basic Principles and Process

Osmosis is a specialized form of passive transport characterized by the net movement of a solvent (typically water) across a selectively permeable membrane. The movement occurs from a region of higher water concentration (lower solute concentration) to a region of lower water concentration (higher solute concentration). 

Unlike the diffusion of solutes, osmosis specifically describes the flow of the solvent to achieve osmotic equilibrium between two fluid compartments, such as the [[Chemical acid-base buffer systems|intracellular fluid]] and the [[extracellular fluid]].

#### Mechanism of the Osmotic Process
1. **Presence of a Gradient**: A concentration gradient of impermeant solutes must exist across the [[cell membrane]].
2. **Selective Permeability**: The cell membrane is highly permeable to water but relatively impermeable to many biologically active solutes (e.g., sodium ions, [[Protein|proteins]], [[glucose]]).
3. **Water Channels**: While some water diffuses directly through the lipid bilayer, the majority of rapid water transport occurs through specialized transmembrane integral proteins called [[aquaporins]].
4. **Equilibration**: Water flows down its own concentration gradient into the compartment with the higher number of osmotically active particles until the concentration of water is equalized or the [[osmotic pressure]] is balanced by opposing hydrostatic forces.

> [!warning] Diagram Alert
> mechanism of osmosis showing water moving across a semipermeable membrane from a hypotonic to a hypertonic solution

---

### Important Osmotic Terminologies

| Term | Definition | Physiological Significance |
| :--- | :--- | :--- |
| **Osmotic pressure** | The exact amount of pressure required to stop the occurrence of osmosis across a semipermeable membrane. | Dictates the fluid shifts between the intracellular fluid and extracellular fluid. |
| **Osmolality** | Number of osmoles of solute per kilogram of solvent (Osm/kg H2O). | Clinical standard for evaluating body fluids (e.g., plasma osmolality). |
| **Osmolarity** | Number of osmoles of solute per liter of solution (Osm/L). | Used interchangeably with osmolality in dilute physiological fluids. |
| **Effective osmole** | A solute that cannot freely cross the cell membrane (e.g., [[sodium]], [[sucrose]]). | Creates an effective osmotic gradient driving water movement. |
| **Ineffective osmole** | A solute that freely crosses the cell membrane (e.g., urea). | Distributes equally across the membrane without causing sustained water shifts. |

---

### Factors Affecting Osmosis and Osmotic Pressure

The factors governing osmosis are best described by the **van't Hoff equation** for effective osmotic pressure: 
**$\Pi_{e} = \sigma n C R T$**

*   **Number of Particles (n)**: The osmotic effect depends on the total number of dissolved particles, not their mass. A molecule that dissociates in solution exerts a greater osmotic force. For example, sodium chloride (NaCl) dissociates into two ions, doubling its osmotic effect compared to a non-dissociating molecule like glucose.
*   **Solute Concentration (C)**: A higher concentration gradient of impermeant solutes between two compartments proportionally increases the driving force for water movement.
*   **Reflection Coefficient ($\sigma$)**: This is a measure of the relative ability of a molecule to cross the cell membrane (ranging from 0 to 1). 
    *   **$\sigma = 1$**: The solute is completely impermeable (e.g., [[plasma proteins]], creating oncotic pressure). Causes maximal osmosis.
    *   **$\sigma = 0$**: The solute freely crosses the membrane (e.g., urea). Does not drive osmosis.
    *   **$0 < \sigma < 1$**: The solute is partially permeable.
*   **Temperature (T)**: Osmotic pressure is directly proportional to absolute temperature, as increased thermal energy increases the kinetic movement of water molecules.
*   **Density of Aquaporins**: The actual *rate* of osmosis (how fast water moves) depends on the number of aquaporins inserted into the [[plasma membrane]]. This is highly regulated in certain tissues (e.g., via [[antidiuretic hormone]] upregulating aquaporin-2 channels in the [[collecting duct]] of the [[kidney]]).

---

### Tonicity and Cell Volume Regulation

Tonicity describes the effective osmolality of a solution relative to plasma, determining how a solution affects cell volume. 

*   **Isotonic solution**: Has the same concentration of effective osmoles as the [[cytoplasm]] (e.g., 0.9% sodium chloride). **Result:** No net water movement; cell volume remains unchanged.
*   **Hypotonic solution**: Has a lower concentration of effective osmoles than the cytoplasm (e.g., 0.45% sodium chloride). **Result:** Water moves *into* the cell; the cell swells and may eventually lyse (rupture).
*   **Hypertonic solution**: Has a higher concentration of effective osmoles than the cytoplasm (e.g., 3% sodium chloride). **Result:** Water moves *out* of the cell; the cell shrinks and becomes crenated.

> **Mnemonic for Tonicity Effects on Cells:**
> *   **Hypo**tonic solutions make cells swell up like a **Hippo**.
> *   **Hyper**tonic solutions: The cell's water is **Hyper** and runs *out* to play, so the cell shrinks.

---

### Clinical Applications of Osmosis

*   **[[Cerebral Edema]] Management**: In cases of brain swelling, an intravenous infusion of [[mannitol]] (an effective, impermeant osmole with $\sigma = 1$) creates a hypertonic extracellular fluid. This draws water out of the swollen neurons via osmosis, safely reducing intracranial pressure.
*   **[[Hyponatremia]]**: A sharp drop in serum sodium concentration creates a hypotonic extracellular fluid. Water rapidly diffuses into cells via osmosis, leading to severe brain tissue swelling and potential neurological catastrophe.
*   **[[Cholera]] and Secretory Diarrhea**: Toxins cause massive secretion of chloride ions into the intestinal lumen, followed by sodium ions. This creates a high solute concentration in the lumen, drawing water out of the intestinal epithelium via osmosis, causing life-threatening watery [[Epidemiology & control of acute diarrheal disease|diarrhea]].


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
