---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 13
---

# Protoplasm

### Protoplasm: The Chemical Makeup of the Cell

The different substances that make up the cell are collectively referred to as protoplasm. The protoplasm is composed mainly of five basic substances that work together to maintain cellular homeostasis, provide structural integrity, and facilitate metabolic processes. 

**Mnemonic to remember the 5 components of Protoplasm:**
***"W.E. P.L.C."*** (We Please Living Cells)
* **W**ater
* **E**lectrolytes
* **P**roteins
* **L**ipids
* **C**arbohydrates

> [!warning] Diagram Alert
> Pie chart illustrating the percentage composition of protoplasm constituents emphasizing water as the largest component followed by proteins lipids carbohydrates and electrolytes

---

#### 1. Water
Water is the principal fluid medium of the cell, present in most cells at a concentration of 70% to 85%. 
* **Function:** Many cellular chemicals are dissolved in water, while others are suspended in it as microparticulates. It provides the crucial aqueous environment in which most cellular reactions occur.

#### 2. Electrolytes
Electrolytes provide the inorganic chemicals needed for cellular reactions and are deeply involved in cellular control mechanisms.
* **Key Intracellular Electrolytes:** [[Potassium]], [[Magnesium]], [[Phosphate]], Sulfate, [[Bicarbonate Buffer|Bicarbonate]], and small quantities of [[Sodium]], Chloride, and [[Calcium]].
* **Functions:** 
  * They establish and maintain the [[membrane potential]] across the [[plasma membrane]].
  * They are strictly required for the transmission of electrochemical impulses in nerve fibers and muscle fibers.
  * They act as essential cofactors for intracellular [[Enzyme|enzymes]].

#### 3. Proteins
After water, [[Protein|proteins]] are the most abundant substances in most cells, normally constituting **10% to 20% of the cell mass**. They are broadly divided into two distinct functional categories:

* **Structural Proteins:**
  * Present mainly in the form of long, filamentous polymers.
  * **Intracellularly:** Form [[microtubules]] that compose the [[cytoskeleton]] of organelles, such as cilia, nerve axons, and the mitotic spindles during [[mitosis]]. They hold the parts of the [[cytoplasm]] and nucleoplasm together in their respective compartments.
  * **Extracellularly:** Found as fibrillar proteins in connective tissue, blood vessel walls, tendons, and ligaments (e.g., [[Alveolar-Capillary Membrane|collagen]] and elastin).
* **Functional Proteins:**
  * Often composed of combinations of a few molecules in tubular-globular form. 
  * Mainly consist of enzymes that catalyze specific intracellular chemical reactions. 
  * Unlike structural proteins, they are highly mobile within the cellular fluid.

#### 4. Lipids
[[Lipids]] are diverse, fat-soluble molecules that are generally insoluble in water. They constitute approximately **2% of the cell mass** in a typical cell, though this is drastically higher in adipocytes (fat cells).
* **Important Cellular Lipids:** [[Phospholipids]], [[cholesterol]], and neutral fat ([[triglycerides]]).
* **Functions:**
  * **Barrier Formation:** Phospholipids and cholesterol are the primary components of the [[cell membrane]] and intracellular membrane barriers (like the [[endoplasmic reticulum]] and nuclear envelope). Their water-insoluble nature allows them to successfully compartmentalize different cellular aqueous fluids.
  * **Energy Storage:** Triglycerides represent the body's main storehouse of energy-yielding nutrients, ready to be metabolized when cellular energy is required.

#### 5. Carbohydrates
[[Carbohydrates]] are composed of equal amounts of carbon and water. They have little structural function within the cell (except as parts of [[glycoproteins]]) but play a massive role in cellular nutrition.
* **Proportion:** Make up about **1% of the cell mass** in typical cells, but up to 3% in muscle cells, and occasionally 6% in [[Bilirubin Metabolism|hepatocytes]] (liver cells).
* **Functions:**
  * **Immediate Energy:** Circulating [[monosaccharides]], primarily [[glucose]], are readily available in the surrounding [[extracellular fluid]] to be actively transported into the cell and utilized for [[Adenosine Triphosphate|ATP]] synthesis.
  * **Stored Energy:** Small amounts of carbohydrates are stored intracellularly as polysaccharides, primarily in the form of [[glycogen]], which can be rapidly depolymerized to supply the cell's energy needs.

---

### Summary Table of Protoplasmic Components

| Component | Approximate Cell Mass (%) | Key Physiological Roles | Primary Examples / Subtypes |
| :--- | :--- | :--- | :--- |
| **Water** | 70 - 85% | Universal solvent, medium for metabolic reactions. | Intracellular fluid medium |
| **Proteins** | 10 - 20% | Cytoskeletal framework, catalyzing reactions, transport. | Structural proteins (microtubules), Functional proteins (enzymes) |
| **Lipids** | ~2% | Membrane formation, physical compartmentalization, long-term energy. | Phospholipids, cholesterol, triglycerides |
| **Carbohydrates** | 1 - 3% | Short-term energy storage, cellular nutrition, cell-surface markers. | Glucose, glycogen, glycoproteins |
| **Electrolytes** | < 1% | Cellular control mechanisms, electrochemical impulse generation. | Potassium, Phosphate, Magnesium |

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
