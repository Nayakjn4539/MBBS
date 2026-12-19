---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 48
---

# Lipid Bilayer of Cell Membrane

### Structure and Composition of the Lipid Bilayer

The [[cell membrane]] (or plasmalemma) is a thin, pliable, elastic structure measuring approximately 7.5 to 10 nm in thickness. It envelops the cell, separating the [[Chemical acid-base buffer systems|intracellular fluid]] (ICF) from the [[extracellular fluid]] (ECF), and acts as a semipermeable membrane to regulate the exchange of substances. 

The approximate biochemical composition of the cell membrane is:
*   **[[Protein|Proteins]]**: 50% to 55%
*   **[[Lipids]]**: 40% to 45% (including [[phospholipids]] and [[cholesterol]])
*   **[[Carbohydrates]]**: 3% to 5%

> [!warning] Diagram Alert
> Fluid-Mosaic Model of the cell membrane showing the double layer of phospholipids, hydrophilic heads facing outward, hydrophobic tails facing inward, and embedded integral and peripheral proteins

### The Fluid-Mosaic Model

The widely accepted structural paradigm for the cell membrane is the **Fluid-Mosaic Model**, proposed by Singer and Nicolson in 1972. 
*   **Fluidity**: The basic framework is a double layer of lipid molecules that exists in a fluid state, allowing lateral movement of molecules. 
*   **Mosaic Arrangement**: Membrane proteins (integral and peripheral) float within this fluid lipid bilayer, resembling a mosaic pattern.

### Molecular Arrangement of the Lipid Bilayer

The lipid bilayer is predominantly composed of phospholipid molecules, which are **amphipathic** (possessing both water-loving and water-repelling properties). This unique structure dictates their arrangement in an aqueous environment:
1.  **Hydrophilic heads**: The water-soluble (polar) portion contains a phosphate group. These heads are attracted to water and face outward, making contact with the aqueous extracellular fluid and intracellular fluid.
2.  **Hydrophobic tails**: The water-insoluble (non-polar) portion consists of two fatty acyl chains. These tails are repelled by water and meet in the central core of the membrane, creating an impermeable hydrophobic zone.

> [!warning] Diagram Alert
> Amphipathic nature of a single phospholipid molecule showing the polar phosphate head and non-polar fatty acid tails

### Major Lipids of the Cell Membrane

The lipid composition is vital for maintaining membrane integrity, fluidity, and cellular signaling.

| Lipid Type | Unique Features and Physiological Roles |
| :--- | :--- |
| **[[Phosphatidylcholine]] (Lecithin)** | The major lipid component of the cell membrane. Also the major lipid in [[pulmonary surfactant]] (prevents alveolar collapse). |
| **[[Sphingomyelin]]** | Abundant in the myelin sheath of nerve fibers. Contributes to the insulation of nerves. |
| **[[Phosphatidylinositol]]** | Located primarily on the inner surface of the membrane. Functions as a key precursor in the second messenger system (cleaved into IP3 and DAG to mobilize intracellular calcium). |
| **[[Phosphatidylserine]]** | Exists on the inner surface of a healthy cell. If expressed on the outer surface, it acts as an "eat-me" signal triggering [[apoptosis]] (programmed cell death) and [[Phagocytosis\|phagocytosis]]. |
| **Cholesterol** | A critical lipid that acts as a "fluidity buffer," maintaining the fluidity of the membrane within an optimal range. Serves as a precursor for [[vitamin D]] and [[steroid hormones]]. |

*Mnemonic to remember the major cell membrane lipids:*
**P**lease **S**top **P**ouring **P**ure **C**holesterol
(**P**hosphatidylcholine, **S**phingomyelin, **P**hosphatidylinositol, **P**hosphatidylserine, **C**holesterol)

### Role of the Lipid Bilayer in Membrane Transport

The highly hydrophobic core of the lipid bilayer is the primary determinant of membrane permeability. It acts as a selective barrier, dictating how different substances enter and exit the cell:

*   **Impermeable to Water-Soluble Substances**: The hydrophobic core is completely immiscible with water. Therefore, it blocks the free diffusion of water molecules and water-soluble substances, including ions (like $Na^+$, $K^+$, $Ca^{2+}$, $Cl^-$), [[glucose]], and [[amino acids]]. These substances require specific [[transport proteins]] (such as ion channels, carrier proteins, and ATPases) to cross the membrane.
*   **Permeable to Lipid-Soluble Substances**: Substances that are lipid-soluble dissolve easily into the lipid bilayer and cross the membrane via **[[simple diffusion]]** without the need for transport proteins. Important examples include oxygen ($O_2$), carbon dioxide ($CO_2$), alcohol, and steroid hormones.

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
