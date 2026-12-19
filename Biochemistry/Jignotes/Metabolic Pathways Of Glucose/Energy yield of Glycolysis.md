---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 297
---

# Energy yield of Glycolysis

### Overview of Glycolysis Energetics
[[Glycolysis]] (the Embden-Meyerhof-Parnas pathway) is the central metabolic pathway for the degradation of [[glucose]]. The energy yield of this pathway depends strictly on the presence or absence of oxygen (aerobic vs. anaerobic conditions) and the starting substrate (glucose vs. [[glycogen]]).

The pathway is broadly divided into two phases:
1. **Preparatory/Investment Phase:** Consumes [[Adenosine Triphosphate|ATP]] to activate the sugar.
2. **Payoff/Generation Phase:** Produces ATP and [[NADH]].

> [!warning] Diagram Alert
> Flowchart of glycolysis highlighting the two ATP-consuming steps in the investment phase and the ATP/NADH-producing steps in the payoff phase

### Energy Investment Phase (Preparatory Phase)
In this phase, energy is utilized to phosphorylate the hexose sugars, trapping them within the cell and committing them to metabolism. A total of **2 ATP molecules** are consumed per molecule of glucose.

*   **Step 1:** Phosphorylation of glucose to glucose-6-phosphate.
    *   *Enzyme:* [[Hexokinase]] or Glucokinase
    *   *Energy Cost:* **-1 ATP**
*   **Step 3:** Phosphorylation of fructose-6-phosphate to fructose 1,6-bisphosphate.
    *   *Enzyme:* [[Phosphofructokinase|Phosphofructokinase-1]] (the committed, rate-limiting step)
    *   *Energy Cost:* **-1 ATP**

### Energy Generation Phase (Payoff Phase)
The 6-carbon molecule is split into two 3-carbon molecules of glyceraldehyde 3-phosphate, meaning all subsequent reactions occur **twice** per molecule of glucose.

*   **Step 6:** Oxidation of glyceraldehyde 3-phosphate to 1,3-bisphosphoglycerate.
    *   *Enzyme:* Glyceraldehyde 3-phosphate dehydrogenase
    *   *Energy Yield:* **+2 NADH** (1 per triose)
*   **Step 7:** Conversion of 1,3-bisphosphoglycerate to 3-phosphoglycerate.
    *   *Enzyme:* Phosphoglycerate kinase
    *   *Energy Yield:* **+2 ATP** (via substrate-level phosphorylation)
*   **Step 10:** Conversion of phosphoenolpyruvate to [[pyruvate]].
    *   *Enzyme:* Pyruvate kinase
    *   *Energy Yield:* **+2 ATP** (via substrate-level phosphorylation)

### Net Energy Yield Calculation

#### 1. Anaerobic Glycolysis (Absence of Oxygen)
In cells lacking mitochondria (e.g., mature [[Red Cells|erythrocytes]]) or during severe hypoxia (e.g., exercising skeletal muscle), NADH cannot be oxidized via the [[electron transport chain]]. Instead, it is consumed by [[Lactate dehydrogenase]] to reduce pyruvate to lactate, regenerating NAD+ to keep glycolysis going.
*   **Total ATP Produced:** 4 ATP
*   **Total ATP Consumed:** 2 ATP
*   **NADH Yield:** 0 (Produced in Step 6, consumed in Lactate synthesis)
*   **Net Yield:** **2 ATP** 

#### 2. Aerobic Glycolysis (Presence of Oxygen)
In aerobic conditions, pyruvate enters the mitochondria for complete oxidation, and the cytosolic NADH generated in Step 6 transfers its reducing equivalents to the mitochondrial electron transport chain via shuttle systems. 

The ATP yield depends on the shuttle system used and the calculation convention (Old vs. New):
*   **Malate-aspartate shuttle:** Yields 2.5 ATP per NADH (New calculation) or 3 ATP (Old calculation). Active in liver, kidney, and heart.
*   **Glycerol phosphate shuttle:** Yields 1.5 ATP per NADH (New calculation) or 2 ATP (Old calculation). Active in skeletal muscle and brain.

| Pathway | Source of Energy | ATP Yield (New Convention) | ATP Yield (Old Convention) |
| :--- | :--- | :--- | :--- |
| **Glycolysis (Substrate Level)** | 2 ATP (Net) | 2 ATP | 2 ATP |
| **Electron Transport Chain** | 2 NADH (via Malate-aspartate shuttle) | 5 ATP (2.5 × 2) | 6 ATP (3 × 2) |
| | **Total Aerobic Net Yield (Malate Shuttle)** | **7 ATP** | **8 ATP** |
| **Electron Transport Chain** | 2 NADH (via Glycerol phosphate shuttle) | 3 ATP (1.5 × 2) | 4 ATP (2 × 2) |
| | **Total Aerobic Net Yield (Glycerol Shuttle)** | **5 ATP** | **6 ATP** |

### Special Clinical & Metabolic Considerations

*   **Yield from Glycogen:** When glycogen is the starting substrate instead of free glucose, it is cleaved by [[glycogen phosphorylase]] directly into glucose 1-phosphate, which isomerizes to glucose-6-phosphate. This *bypasses the first ATP-consuming step* (Hexokinase). Therefore, the net anaerobic yield from muscle glycogen is **3 ATP** instead of 2.
*   **[[Rapoport-Luebering Cycle]]:** In mature erythrocytes, roughly 10% of glycolysis gets diverted to synthesize [[2,3-bisphosphoglycerate]] to facilitate oxygen unloading. This bypasses the ATP-generating Phosphoglycerate kinase step, reducing the net ATP yield of those specific glucose molecules to **0 ATP**.
*   **Warburg Effect in Cancer:** [[Clinical Aspects of Neoplasia|Cancer cells]] upregulate glucose uptake and utilize *aerobic glycolysis* (converting glucose to lactate even in the presence of oxygen) to quickly generate ATP (2 ATP per glucose) and metabolic intermediates for tumor biomass, rather than sending pyruvate into the TCA cycle.

> **Mnemonic for ATP involvement in Glycolysis:**
> **H**e **P**uts In, **P**irates **P**roduce!
> *Enzymes that consume ATP:* **H**exokinase, **P**hosphofructokinase-1 (Puts In)
> *Enzymes that produce ATP:* **P**hosphoglycerate kinase, **P**yruvate kinase (Produce)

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
