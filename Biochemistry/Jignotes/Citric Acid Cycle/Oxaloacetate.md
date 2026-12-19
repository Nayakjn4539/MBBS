---
status: pending
tags: []
  [
    Oxaloacetate,
    Citric_Acid_Cycle,
    Gluconeogenesis,
    Anaplerotic_Reactions,
    Ketogenesis,
    Metabolic_Integration,
    Aspartate,
  ]
subject: Biochemistry
topic: Citric Acid Cycle
up: 235
---

# Oxaloacetate

### Oxaloacetate: The True Catalyst of the Citric Acid Cycle

Oxaloacetate (OAA) is a 4-carbon dicarboxylic acid that acts as a crucial metabolic junction point connecting [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]], [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]], and [[Metabolic Changes During Lactation#Protein Metabolism|protein metabolism]]. In the Citric Acid Cycle ([[Citric Acid Cycle\|TCA Cycle]] or [[Citric Acid Cycle|Krebs Cycle]]), it functions as a true catalyst: it condenses with Acetyl-CoA to form [[Citrate]], facilitates the complete oxidation of the acetyl group, and emerges from the cycle unchanged. Because it is present in cells in very low concentrations, its availability heavily dictates the overall rate of cellular energy production.

> [!warning] Diagram Alert
> Flowchart illustrating Oxaloacetate as a central metabolic hub, showing its interconversions with Pyruvate, Phosphoenolpyruvate, Aspartate, Malate, and Acetyl-CoA

### Role as a Metabolic Junction Point

#### 1. Link to [[Gluconeogenesis]]

- During a fasting state, Oxaloacetate is diverted from the TCA cycle toward the synthesis of new glucose to maintain [[Blood glucose homeostasis|blood glucose levels]].
- It is decarboxylated and phosphorylated by [[Phosphoenolpyruvate carboxykinase]] (`PEPCK) to form [[Glycolysis|Phosphoenolpyruvate]] ([[HIV  AIDS\|PEP]]), utilizing GTP as a phosphate donor.
- This conversion is a bypass for the irreversible Pyruvate kinase step of glycolysis.

#### 2. Link to Amino Acid Metabolism

- **Anabolism (Synthesis):** Oxaloacetate serves as the direct precursor for the synthesis of the amino acid Aspartate via transamination, a reaction catalyzed by [[Aspartate transaminase\|Aspartate aminotransferase]] ([[Aspartate transaminase|AST]]). Aspartate can then be utilized for the biosynthesis of other non-essential amino acids, purines, and pyrimidines.
- **Catabolism (Degradation):** Glucogenic amino acids such as [[Asparagine]] and Aspartate are degraded down their catabolic pathways to form Oxaloacetate, allowing their carbon skeletons to be oxidized for energy or used for Gluconeogenesis.

#### 3. Control of [[Ketogenesis]] ("Fat burns in the flame of carbohydrates")

- For the complete oxidation of [[fatty acids]], the resulting Acetyl-CoA must combine with Oxaloacetate to enter the TCA cycle.
- In conditions like untreated [[Diabetes Mellitus]] or prolonged starvation, Oxaloacetate is severely depleted because it is heavily channeled into Gluconeogenesis.
- Without sufficient Oxaloacetate, Acetyl-CoA accumulates in the [[mitochondria]] of the liver and is diverted into the ketogenic pathway, leading to the overproduction of [[ketone bodies]] (`Acetoacetate, `Beta-hydroxybutyrate, and `Acetone).

#### 4. Role in Shuttle Systems

- The inner mitochondrial membrane lacks a direct transporter for Oxaloacetate.
- **Malate-Aspartate Shuttle:** To transfer reducing equivalents ([[NADH]]) from the cytosol into the mitochondria, Oxaloacetate is reduced to Malate by cytosolic Malate dehydrogenase. Malate enters the mitochondria and is re-oxidized to Oxaloacetate, generating mitochondrial NADH for the [[Electron Transport Chain]].
- Alternatively, it can be transaminated to Aspartate to cross back into the cytosol, thus completing the shuttle.

### [[Anaplerotic Reactions]] (Replenishing Oxaloacetate)

Because Oxaloacetate is continuously siphoned off for various biosynthetic pathways (like Gluconeogenesis and amino acid synthesis), it must be constantly replenished by "filling up" or anaplerotic reactions to keep the TCA cycle running.

- **Primary Anaplerotic Reaction:** The direct carboxylation of [[Pyruvate]] to Oxaloacetate by the enzyme Pyruvate carboxylase.
- **Cofactors Required:** This reaction requires [[Vitamin B7\|Biotin]] (Vitamin B7), [[Adenosine Triphosphate|ATP]], and [[Carbon Dioxide Transport in Blood\|Carbon dioxide]].
- **Regulation:** Pyruvate carboxylase is allosterically activated by Acetyl-CoA. When Acetyl-CoA accumulates, it signals the need for more Oxaloacetate to allow entry into the TCA cycle.

### Summary of Oxaloacetate Pathways

| Reaction / Pathway                    | Enzyme Involved                   | Functional Significance                                                            |
| :------------------------------------ | :-------------------------------- | :--------------------------------------------------------------------------------- |
| **Condensation with Acetyl-CoA**      | Citrate synthase                  | Initiates the Citric Acid Cycle to generate ATP                                    |
| **Conversion to Phosphoenolpyruvate** | Phosphoenolpyruvate carboxykinase | Commits carbons to Gluconeogenesis                                                 |
| **Transamination to/from Aspartate**  | Aspartate aminotransferase        | Integrates the Citric Acid Cycle with Amino Acid Metabolism and the [[Urea Cycle]] |
| **Reduction to Malate**               | Malate dehydrogenase              | Participates in the Malate-Aspartate Shuttle across the mitochondrial membrane     |
| **Formation from Pyruvate**           | Pyruvate carboxylase              | Primary anaplerotic reaction replenishing TCA intermediates                        |

> **ðŸ’¡ Funny & Easy Mnemonic for Oxaloacetate's Fates:**
> Remember **"OAA"** is the true junction point!
> **O** - **O**xidation of Acetyl-CoA (combines to form Citrate)
> **A** - **A**mino acid transamination (interconverts with Aspartate)
> **A** - **A**naplerosis & Gluconeogenesis (formed from Pyruvate, becomes PEP)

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
