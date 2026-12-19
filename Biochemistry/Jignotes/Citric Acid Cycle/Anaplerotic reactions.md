---
status: pending
tags: []
  [
    AnapleroticReactions,
    CitricAcidCycle,
    Metabolism,
    PyruvateCarboxylase,
    Gluconeogenesis,
    BiochemistryNotes,
  ]
subject: Biochemistry
topic: Citric Acid Cycle
up: 241
---

# Anaplerotic reactions

### Anaplerotic Reactions of the Citric Acid Cycle

The Citric Acid Cycle (TCA cycle or Krebs cycle) is a truly amphibolic pathway, meaning it serves both catabolic (energy-producing) and anabolic (biosynthetic) functions. Because various intermediates of the cycle are continuously siphoned off to serve as biosynthetic precursors for pathways like [[Gluconeogenesis]], Fatty acid synthesis, and Amino acid biosynthesis, they must be continually replenished.

The biochemical reactions that replenish or "fill up" these depleted cycle intermediates are called **Anaplerotic reactions** (from Greek _ana_ = up; _plerotikos_ = to fill). Without these reactions, the concentration of four-carbon units in the cell would drop, and the Citric Acid Cycle would cease to operate.

> [!warning] Diagram Alert
> flowchart showing the major anaplerotic reactions replenishing the citric acid cycle intermediates including pyruvate to oxaloacetate and pyruvate to malate

### Major Anaplerotic Reactions

There are four primary Anaplerotic reactions that convert either three-carbon compounds (like [[Pyruvate]]) or [[Glycolysis|Phosphoenolpyruvate]] into four-carbon cycle intermediates (like [[Oxaloacetate]] or Malate).

#### 1. Pyruvate Carboxylase Reaction (The Most Important)

- **Reaction:** Converts Pyruvate to Oxaloacetate.
- **Enzyme:** `Pyruvate carboxylase`
- **Location:** Predominantly in the liver and kidney of mammals.
- **Cofactor:** Requires [[Vitamin B7|Biotin]] (Vitamin B7) to carry and transfer the activated carboxyl group (CO2).
- **Energy Requirement:** Highly endergonic; requires the hydrolysis of 1 molecule of [[Adenosine Triphosphate|ATP]].
- **Regulation:** This enzyme is virtually inactive in the absence of its obligate allosteric activator, Acetyl-CoA. When Acetyl-CoA accumulates, it signals that oxaloacetate is depleted, thus stimulating Pyruvate carboxylase to generate more Oxaloacetate so the cycle can proceed.

#### 2. Malic Enzyme Reaction

- **Reaction:** Converts Pyruvate to Malate.
- **Enzyme:** `Malic enzyme` (also known as NADP+-dependent malate dehydrogenase).
- **Location:** Widely distributed in eukaryotes and bacteria.
- **Cofactor:** Uses [[NADPH]] + H+ as a reducing agent.
- **Mechanism:** Involves the simultaneous reductive amination and carboxylation of Pyruvate using bicarbonate (HCO3-).

#### 3. PEP Carboxykinase Reaction

- **Reaction:** Converts Phosphoenolpyruvate (PEP) to Oxaloacetate.
- **Enzyme:** `PEP carboxykinase`
- **Location:** Heart and skeletal muscle in mammals.
- **Energy Requirement:** Uses GDP/GTP for phosphate transfer.

#### 4. PEP Carboxylase Reaction

- **Reaction:** Converts Phosphoenolpyruvate to Oxaloacetate.
- **Enzyme:** `PEP carboxylase`
- **Location:** Higher plants, yeast, and bacteria (Not present in animals).

---

### Summary of Primary Anaplerotic Reactions

| Substrate                       | Product          | Enzyme                 | Tissue / Organism       | Energy / Cofactor Required |
| :------------------------------ | :--------------- | :--------------------- | :---------------------- | :------------------------- |
| **Pyruvate** + HCO3-            | **Oxaloacetate** | `Pyruvate carboxylase` | Liver, kidney           | ATP, Biotin                |
| **Phosphoenolpyruvate** + CO2   | **Oxaloacetate** | `PEP carboxykinase`    | Heart, skeletal muscle  | GDP                        |
| **Phosphoenolpyruvate** + HCO3- | **Oxaloacetate** | `PEP carboxylase`      | Plants, yeast, bacteria | None                       |
| **Pyruvate** + HCO3-            | **Malate**       | `Malic enzyme`         | Eukaryotes, bacteria    | NADPH                      |

---

### Secondary Replenishing Pathways ([[Transamination]] and Amino Acid Catabolism)

In addition to the classic anaplerotic carbon-fixing reactions above, the carbon skeletons of various amino acids enter the Citric Acid Cycle as intermediates during protein catabolism.

- **To Oxaloacetate:** Aspartate and [[Asparagine]] are converted directly to Oxaloacetate via transamination (catalyzed by [[Aspartate transaminase|Aspartate aminotransferase]]).
- **To alpha-Ketoglutarate:** [[Glutamic acid|Glutamate]] is converted to alpha-Ketoglutarate via `Glutamate dehydrogenase (oxidative deamination) or transaminases. Other amino acids like [[Glutamine]], [[Histidine]], [[Proline]], and [[Arginine]] also yield alpha-Ketoglutarate.
- **To Succinyl-CoA:** The breakdown of [[Valine]], [[Isoleucine]], [[Methionine]], and [[Threonine]] produces [[Propionyl-CoA]], which is converted to Succinyl-CoA (requires [[Vitamin B12]]).
- **To Fumarate:** Catabolism of [[Phenylalanine]] and [[Tyrosine]] yields Fumarate.

---

### Clinical and Metabolic Significance

- **Pyruvate Carboxylase Deficiency:** A rare genetic metabolic disorder. Without adequate Pyruvate carboxylase activity, the Citric Acid Cycle stalls due to a lack of Oxaloacetate.
  - _Consequences:_ Pyruvate builds up and is shunted into anaerobic glycolysis, causing severe Lactic acidemia.
  - Furthermore, a stalled cycle limits ATP production and disrupts the [[Urea cycle]] and neurotransmitter synthesis, leading to Intellectual disability and neurological dysfunction.
- **Ketogenesis Connection:** During fasting or uncontrolled [[Diabetes mellitus]], Oxaloacetate is heavily siphoned off for Gluconeogenesis. The resulting lack of Oxaloacetate prevents Acetyl-CoA from entering the Citric Acid Cycle. The accumulating Acetyl-CoA is then diverted in the liver to form [[Ketone bodies]] (leading to [[Metabolic Acidosis|Ketoacidosis]]).

---

**Fun Mnemonic:**
To remember the major mammalian Anaplerotic enzymes, remember **P**lease **P**rovide **M**ore **O**xaloacetate!

- **P**yruvate carboxylase
- **P**EP carboxykinase
- **M**alic enzyme
- **O**xaloacetate (the primary molecule they all aim to replenish!)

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
