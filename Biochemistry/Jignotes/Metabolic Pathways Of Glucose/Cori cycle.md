---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 301
---

# Cori cycle

### Overview of the Cori Cycle

The Cori cycle, also known as the lactic acid cycle, is an inter-organ metabolic circuit that links [[anaerobic glycolysis]] in peripheral tissues with [[gluconeogenesis]] in the liver. It facilitates the continuous supply of [[glucose]] to tissues that heavily rely on it, while simultaneously preventing the toxic accumulation of metabolic byproducts.

> [!warning] Diagram Alert
> Flowchart demonstrating the Cori cycle, showing glucose conversion to lactate in the muscle/RBCs, transport of lactate through the blood, and the conversion of lactate back to glucose via gluconeogenesis in the liver

### Major Sites of Action
The cycle essentially acts as a bridge between glucose-consuming tissues and glucose-producing tissues:
*   **Glucose-consuming tissues**: Actively contracting skeletal muscle and mature [[Red Cells|erythrocytes]] (RBCs).
*   **Glucose-producing tissue**: Primarily the liver, and to a lesser extent, the kidney cortex.

*Mnemonic to remember the major tissues involved in the Cori Cycle:* **L**et **M**uscles **E**xercise 
(**L**iver, **M**uscles, **E**rythrocytes)

### Steps of the Cori Cycle

#### 1. In Peripheral Tissues (Skeletal Muscle and Red blood cells)
*   During vigorous exercise, skeletal muscle relies on anaerobic glycolysis because oxygen supply cannot meet energy demands. Similarly, erythrocytes rely entirely on this pathway because they lack [[mitochondria]].
*   Glucose is metabolized into [[pyruvate]], yielding 2 molecules of [[Adenosine Triphosphate|ATP]].
*   To sustain glycolysis, the cell must regenerate NAD+. It achieves this by reducing pyruvate to lactate, a reaction catalyzed by the enzyme [[lactate dehydrogenase]] (LDH).
*   The newly formed lactate cannot be further metabolized in these tissues. Due to the lack of the enzyme glucose-6-phosphatase, muscles cannot convert their stored [[glycogen]] directly into free blood glucose. 

#### 2. In the Bloodstream
*   Lactate diffuses out of the peripheral cells and enters the systemic circulation, transporting the metabolic burden away from the muscles. 

#### 3. In the Liver
*   The liver takes up the circulating lactate.
*   Hepatic lactate dehydrogenase oxidizes lactate back into pyruvate.
*   Pyruvate is then channeled into the gluconeogenesis pathway to synthesize new glucose molecules. This process is energy-expensive, consuming 6 molecules of ATP per molecule of glucose formed. (The liver derives this ATP primarily from [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]]).
*   The newly formed glucose is released back into the bloodstream to be utilized by the muscles and RBCs, completing the cycle.

### Energetics of the Cori Cycle

The cycle is a net consumer of energy, highlighting that its primary purpose is metabolic management rather than energy generation.

| Metabolic Phase | Pathway | ATP Yield/Cost per Glucose Molecule |
| :--- | :--- | :--- |
| **In Muscle/RBC** | Anaerobic glycolysis | **+ 2 ATP** (Net gain for peripheral tissue) |
| **In Liver** | Gluconeogenesis | **- 6 ATP** (Net cost for the liver) |
| **Overall Cycle** | Inter-organ exchange | **- 4 ATP** (Net loss for the body) |

### Biochemical and Clinical Significance

*   **Prevention of [[Metabolic Acidosis|Lactic Acidosis]]**: By continuously clearing lactate from the blood and muscle, the cycle prevents a precipitous drop in blood pH, which could lead to severe metabolic acidosis and muscle fatigue/cramps.
*   **Conservation of Metabolic Fuel**: It ensures that lactate is not wasted and excreted, but rather recycled and salvaged to form energy-rich glucose.
*   **Supports Erythrocytes**: Since RBCs lack mitochondria, they are obligate anaerobic glucose consumers. The Cori cycle ensures they have a continuous fuel supply regardless of the body's fed/fasting state.
*   **Explanation for Oxygen Debt**: After vigorous exercise, a person continues to breathe heavily. This excess oxygen consumption is required to drive [[Oxidative Phosphorylation|oxidative phosphorylation]] in the liver, producing the massive amounts of ATP needed to convert the accumulated lactate back into glucose.

### Comparison: Cori Cycle vs. [[Glucose-alanine cycle|Cahill Cycle]]

To fully master glucose metabolism, it is important to distinguish the Cori cycle from the closely related glucose-alanine cycle (Cahill cycle). 

| Feature | Cori Cycle | Cahill Cycle (Glucose-Alanine Cycle) |
| :--- | :--- | :--- |
| **Transported Metabolite** | Lactate | [[Alanine]] |
| **Primary Condition** | Vigorous exercise or states of [[hypoxia]] | [[Starvation]] or prolonged fasting |
| **Tissues Involved** | Liver, Muscle, RBCs | Liver, Muscle |
| **Role of Transporter** | Shuttles carbon skeletons | Shuttles carbon skeletons *and* toxic [[ammonia]] (nitrogen) to the liver |
| **End Product in Liver** | Glucose | Glucose and Urea |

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
