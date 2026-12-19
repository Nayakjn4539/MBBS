---
status: pending
tags: []
  [
    AnaerobicGlycolysis,
    CarbohydrateMetabolism,
    EmbdenMeyerhofPathway,
    ATPProduction,
    LacticAcidosis,
    Gluconeogenesis,
  ]
subject: Physiology
topic: Carbohydrate Metabolism
up: 713
---

# Anaerobic Glycolysis

### **Definition & Overview**

`Anaerobic glycolysis is the metabolic process by which a [[glucose]] molecule is broken down into two molecules of `pyruvic acid, which are subsequently converted into [[Lactic Acid Formation|lactic acid]] (or `lactate) in the absence of adequate oxygen.

- It is also referred to as the Embden-Meyerhof pathway.
- This reaction sequence occurs entirely within the [[cytoplasm]] of the cell.
- It serves as a rapid but relatively inefficient mechanism of producing [[adenosine triphosphate]] (ATP), acting as a crucial energy source during states of cellular [[hypoxia]] or in specific cells that lack oxidative machinery.

> [!warning] Diagram Alert
> Flowchart of the Embden-Meyerhof pathway showing the breakdown of glucose through fructose and trioses to pyruvic acid, and its subsequent conversion to lactic acid in anaerobic conditions

### **Pathway Highlights**

1. **Glucose Cleavage:** `Glucose` (a hexose) undergoes enzymatic cleavage through [[fructose]] intermediates down to trioses.
2. **Pyruvate Formation:** The trioses are ultimately oxidized to form `pyruvic acid`.
3. **Lactate Formation:** Because the complete oxidation of `pyruvic acid` to `carbon dioxide and `water requires oxygen and functional [[mitochondria]] (via the [[citric acid cycle]]), anaerobic conditions force the conversion of `pyruvic acid` directly into `lactic acid`.
4. **Energy Yield:** The entire anaerobic cascade yields a net of only 2 moles of `ATP` per mole of `glucose`. This is vastly less efficient than the 38 moles of `ATP` produced when `glucose` is completely oxidized aerobically.

_Mnemonic to remember the basic sequential flow:_
**G**ood **F**ellows **T**hrow **P**erfect **L**ineballs
**G**lucose â†’ **F**ructose â†’ **T**rioses â†’ **P**yruvate â†’ **L**actate

### **Tissues Utilizing Anaerobic Glycolysis**

| Tissue / Cell Type                                                | Role and Significance of Anaerobic Glycolysis                                                                                                                                                                                                                                                                                        |
| :---------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Red Blood Cells**                                               | Lacking `mitochondria`, [[Red Cells\|erythrocytes]] rely exclusively on the `Embden-Meyerhof pathway`for all`ATP` production needed to maintain cell shape, membrane integrity, and ionic gradients.                                                                                                                                 |
| **[[Physiological Anatomy of Skeletal Muscle\|Skeletal Muscle]]** | During intense muscular contraction, oxygen supply may temporarily fail to meet energy demands. `Skeletal muscle fibers rapidly break down [[glycogen]] to `glucose-6-phosphate and then to `pyruvic acid`, which is converted to `lactic acid` for rapid burst `ATP` generation.                                                |
| **[[Cardiac Muscle]]**                                            | Normally relies almost entirely on aerobic metabolism (less than 1% of total energy is anaerobic). During myocardial hypoxia or [[Acute Limb ischemia\|ischemia]], anaerobic metabolism increases to provide up to 10% of energy needs, though this is ultimately inadequate to sustain continuous ventricular contractions. |

### **Lactate Clearance and The Cori Cycle**

- **Lactate Diffusion:** Because `skeletal muscle` lacks the enzyme `glucose-6-phosphatase, the `lactic acid`generated during anaerobic work cannot be converted back to free glucose locally. Instead, large amounts of`lactate`diffuse out of the`muscle fibers and into the systemic `circulation.
- **Hepatic Processing:** The circulating `lactate` is taken up by the `liver.
- **Gluconeogenesis:** In the `liver`, `lactate` is oxidized back into `pyruvic acid` and then converted into new `glucose` or stored as `hepatic glycogen through the process of [[gluconeogenesis]].

### **Clinical & Physiological Significance**

- **Speed vs. Efficiency:** While the energy yield (2 `ATP`) is drastically lower than aerobic oxidation, `anaerobic glycolysis` can synthesize `ATP` much faster than [[Oxidative Phosphorylation|oxidative phosphorylation]]. This allows the body to perform short bursts of high-intensity `muscular work when oxygen delivery lags.
- **Metabolic Acidosis:** The accumulation of large quantities of `lactic acid` in the `bloodstream during severe tissue `hypoxia`(e.g., in[[shock]] or severe `ischemia`) leads to [[Metabolic Acidosis|lactic acidosis]], a life-threatening form of metabolic acidosis.
- **Energy Transfer:** The `ATP` generated from this pathway functions as the "energy currency" for critical cellular mechanisms, including `muscular contraction`, `nerve conduction, glandular secretion, and active transport.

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
