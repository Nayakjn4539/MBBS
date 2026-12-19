---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 317
---
# Energetics of HMP Shunt Pathway

The Hexose Monophosphate (HMP) Shunt, also known as the [[Energetics of HMP Shunt Pathway\|Pentose Phosphate Pathway]] or Dickens-Horecker pathway, is a unique alternative route for the oxidation of [[glucose]]. Unlike other major metabolic pathways of carbohydrates (such as [[glycolysis]] or the [[citric acid cycle]]), the primary purpose of the HMP shunt is **not** energy production in the form of [[Adenosine Triphosphate|ATP]]. 

#### Key Energetic Features
* **ATP Production:** **Zero (0) ATP** molecules are directly produced or utilized within the HMP shunt pathway itself. 
* **Energy Yield:** The "energy" captured in this pathway is entirely in the form of high-energy reducing equivalents, specifically **[[NADPH]]**.
* **Oxidative Yield per Glucose Molecule:** When one molecule of glucose 6-phosphate enters the oxidative phase, it undergoes dehydrogenation twice, yielding **2 molecules of NADPH** and **1 molecule of carbon dioxide**.
* **Complete Oxidation:** For the complete oxidation of one molecule of glucose 6-phosphate into 6 molecules of CO2, the pathway generates a total of **12 molecules of NADPH**.

> [!warning] Diagram Alert
> Flowchart demonstrating the Oxidative and Non-oxidative phases of the HMP Shunt pathway, explicitly highlighting the points where NADPH and Ribose-5-phosphate are generated

#### The Phases of the HMP Shunt and their Energetic Roles
1. **Oxidative Phase (Irreversible):**
   * Catalyzes the dehydrogenation and decarboxylation of glucose 6-phosphate.
   * **Energy output:** Generates **2 NADPH** per molecule.
   * **Enzymes involved:** Glucose 6-phosphate dehydrogenase (rate-limiting step) and 6-Phosphogluconate dehydrogenase.
2. **Non-Oxidative Phase (Reversible):**
   * Concerned with the interconversion of sugar phosphates via transketolase and transaldolase reactions.
   * **Energy output:** Generates **0 ATP** and **0 NADPH**.
   * Produces [[pentoses]] (such as ribose 5-phosphate) which are essential for nucleic acid synthesis.

#### Biochemical Significance of the "Energy" (NADPH) Produced
Even though the HMP shunt produces no ATP, the NADPH generated provides critical chemical energy for various physiological and anabolic functions:
* **Reductive Biosynthesis:** NADPH acts as an essential hydrogen and electron donor for the synthesis of [[fatty acids]], [[cholesterol]], and [[steroid hormones]].
* **Free Radical Scavenging:** It is strictly required to maintain a continuous supply of reduced glutathione (GSH) in [[Red Cells|erythrocytes]] and the lens of the eye. This protects the cells against [[lipid peroxidation]] and [[oxidative stress]] caused by [[reactive oxygen species]]. 
* **Methemoglobin Reduction:** Keeps [[iron]] within [[hemoglobin]] in the functional ferrous (Fe2+) state, thereby preventing [[methemoglobinemia]].
* **Detoxification:** Serves as a vital coenzyme for cytochrome P450 mono-oxygenases utilized in Phase I detoxification reactions in the liver.

#### Comparison of Energetics: Glycolysis vs. HMP Shunt

| Feature | Glycolysis (Embden-Meyerhof Pathway) | HMP Shunt (Pentose Phosphate Pathway) |
| :--- | :--- | :--- |
| **Primary Purpose** | Energy production (ATP) | Biosynthesis of NADPH and Pentoses |
| **ATP Produced** | 2 to 7 ATP (depending on aerobic vs anaerobic) | 0 ATP |
| **Coenzyme Utilized** | NAD+ | NADP+ |
| **Coenzyme Produced** | [[NADH]] | NADPH |
| **CO2 Production** | 0 CO2 | Produced during the oxidative phase |
| **Nature of Pathway** | Mostly catabolic | Mainly anabolic (Reductive synthesis) |

**Mnemonic for Sites of High HMP Shunt Activity (NADPH demand):**
To remember the organs where the HMP shunt is highly active for generating NADPH, remember **"A LATER"**:
* **A** - Adipose tissue / [[Adrenal cortex]]
* **L** - Liver / Lactating mammary gland
* **A** - (covered above)
* **T** - Testes (and Ovaries)
* **E** - Erythrocytes
* **R** - [[Retina]] / Cornea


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
