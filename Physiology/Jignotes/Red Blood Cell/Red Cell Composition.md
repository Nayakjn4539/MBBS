---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 417
---

# Red Cell Composition

### Composition of Red Blood Cells

[[Red Cells|Red blood cells]], also commonly referred to as [[Red Cells\|erythrocytes]], are highly specialized anuclear structures structurally optimized for the vital processes of oxygen transport and carbon dioxide transport. To maximize their oxygen-carrying capacity, these cells lack a [[nucleus]] and other typical intracellular organelles, dedicating their internal volume almost entirely to [[hemoglobin]] and essential metabolic components.

#### Overall Percentage Breakdown
The overall physical composition of a normal erythrocyte consists of three primary fractions. 

| Component | Percentage of Total Content | Key Details |
| :--- | :--- | :--- |
| **Water** | 62.5% | Acts as the primary intracellular solvent for gases and essential solutes. |
| **Hemoglobin** | 35.0% | The primary respiratory pigment responsible for the red color; it accounts for approximately 90% of the dry weight of the red blood cell. |
| **Other Substances** | 2.5% | A critical collection of [[lipids]], [[Protein\|proteins]], [[carbohydrates]], and [[Enzyme\|enzymes]] necessary for cell survival and structure. |

> [!warning] Diagram Alert
> pie chart showing the percentage breakdown of red blood cell composition including water hemoglobin and other substances

#### Detailed Composition of "Other Substances" (2.5%)
Although making up a tiny fraction of the total cell volume, these diverse biomolecules are functionally and structurally indispensable for maintaining the cell's integrity and energy demands. 

*   **Carbohydrates:** Primarily present as [[glucose]], which is selectively taken up and serves as the sole energy substrate for red cell metabolism.
*   **Lipids:** This fraction includes cephalin, [[cholesterol]], and lecithin. These are critical for structuring the outer lipid bilayer of the cell membrane.
*   **Proteins:** Includes non-hemoglobin elements like [[glutathione]] (a vital intracellular antioxidant) and [[albumin]]-like insoluble proteins.
*   **Enzymes:** 
    *   ***Glycolytic enzymes:*** Essential for driving ATP production, which is required for cell survival since mature red cells lack [[mitochondria]] and rely exclusively on anaerobic [[glycolysis]].
    *   ***Carbonic anhydrase:*** A crucial enzyme that catalyzes the rapid conversion of carbon dioxide to bicarbonate for transport to the lungs.
    *   ***[[Catalase]]:*** Protects the erythrocyte by breaking down highly reactive oxygen species (like hydrogen peroxide) to prevent oxidative damage.

#### Membrane and Cytoskeletal Composition
The red cell membrane must be both highly durable and intensely deformable, allowing the biconcave disc to squeeze through tight capillaries and the splenic pulp without rupturing. This distinctive plasticity is maintained by a specialized underlying membrane skeleton.

*   **[[Red Cell Fragility and Membrane Specialties|Spectrin]]:** The primary cytoskeletal scaffolding protein that forms a lattice-like structure to maintain the characteristic biconcave shape and mechanical flexibility.
*   **Ankyrin:** A vital linker protein that binds the spectrin cytoskeleton tightly to the integral membrane proteins.
*   **Band 3:** A highly abundant transmembrane protein that operates as an anion exchanger (facilitating the chloride-bicarbonate shift) while serving as a structural attachment point for ankyrin.
*   *Note on Pathophysiology:* Genetic mutations in these structural proteins (especially spectrin, ankyrin, or band 3) lead to shape distortions such as in [[hereditary spherocytosis]], making the cells abnormally fragile and prone to rapid hemolysis inside the spleen.

#### Mnemonic for RBC Composition
To quickly recall the fractional contents comprising a red blood cell, remember:
**"W**hen **H**emoglobin **L**eaves, **E**rythrocytes **P**erish **S**wiftly**"**
*   **W** = **Water** (62.5%)
*   **H** = **Hemoglobin** (35%)
*   **L** = **Lipids** (Cholesterol, Cephalin, Lecithin)
*   **E** = **Enzymes** (Glycolytic, Carbonic anhydrase, Catalase)
*   **P** = **Proteins** (Glutathione, structural proteins)
*   **S** = **Sugars** (Glucose)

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
