---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 233
---
# Significance of Citric Acid Cycle

### **Overview of the Citric Acid Cycle**
* Also known as the [[Citric Acid Cycle|Krebs cycle]] or Tricarboxylic acid cycle (TCA cycle).
* It is the final common oxidative pathway for the catabolism of [[carbohydrates]], [[lipids]], and [[Protein|proteins]].
* These macronutrients are broken down into the 2-carbon unit Acetyl-CoA, which enters the cycle for complete oxidation.

### **Catabolic Role and Energy Production**
* The primary function of the Citric Acid Cycle is to provide energy in the form of [[Adenosine Triphosphate|ATP]].
* It oxidizes the acetyl group of Acetyl-CoA into two molecules of [[Carbon Dioxide Transport in Blood|Carbon dioxide]] (CO2) and Water (H2O).
* The cycle generates **reducing equivalents** in the form of 3 molecules of [[NADH]] and 1 molecule of FADH2. 
* These reduced coenzymes provide the substrate for the [[Electron transport chain]] (ETC) to drive [[Oxidative phosphorylation]].
* **Energy Yield:** Complete oxidation of one molecule of Acetyl-CoA generates a total of **10 ATP** (or 12 ATP by older calculation criteria):
  * 3 NADH $\times$ 2.5 = 7.5 ATP
  * 1 FADH2 $\times$ 1.5 = 1.5 ATP
  * 1 GTP (via substrate-level phosphorylation by Succinate thiokinase) = 1 ATP

### **Anabolic Role (Biosynthetic Precursors)**
The Citric Acid Cycle provides essential intermediates for various biosynthetic pathways:
* **[[Gluconeogenesis]]:** All major cycle intermediates from [[Citrate]] to [[Oxaloacetate]] are glucogenic and can give rise to glucose.
* **[[Transamination]] and Amino Acid Synthesis:** 
  * Oxaloacetate serves as a precursor for the synthesis of Aspartate.
  * Alpha-ketoglutarate serves as a precursor for the synthesis of [[Glutamic acid|Glutamate]].
  * These amino acids are further used to synthesize other non-essential amino acids, purines, and pyrimidines.
* **[[Heme Synthesis]]:** Succinyl-CoA combines with [[Glycine]] to initiate the biosynthesis of [[porphyrins]] and [[Heme]].
* **Fatty Acid Synthesis and [[Cholesterol Synthesis]]:** Acetyl-CoA cannot directly cross the inner mitochondrial membrane. It condenses with oxaloacetate to form Citrate. Mitochondrial Citrate is transported to the cytosol, where it is cleaved by ATP-citrate lyase to regenerate Acetyl-CoA for the extramitochondrial biosynthesis of fatty acids and steroids.

### **Amphibolic Nature**
* The Citric Acid Cycle is truly an **Amphibolic pathway** (from Greek *amphi* = both).
* It has a dual function: it operates in both **catabolism** (oxidative breakdown of acetyl-CoA to yield energy) and **anabolism** (providing precursors for the synthesis of various complex molecules).

### **Integration of Metabolism**
* The cycle serves as a "metabolic traffic circle" integrating major metabolic pathways.
* Carbohydrates undergo glycolysis to form [[Pyruvate]], which is oxidatively decarboxylated to Acetyl-CoA.
* [[Fatty acids]] undergo [[Beta-oxidation]] to yield Acetyl-CoA.
* Glucogenic and ketogenic [[Amino acids]] after transamination or deamination enter the cycle at various intermediate points (e.g., alpha-ketoglutarate, succinyl-CoA, fumarate) or as Acetyl-CoA.

### **Anaplerotic Reactions (Replenishing Intermediates)**
* Because intermediates of the cycle are constantly siphoned off for anabolic pathways (efflux), they must be continuously replenished (influx) to keep the cycle running and maintain the concentrations of 4-carbon units.
* These "filling up" or replenishing reactions are called **[[Anaplerotic reactions]]**.
* The most important anaplerotic reaction in mammalian liver and kidney is the reversible carboxylation of Pyruvate to Oxaloacetate, catalyzed by the enzyme **Pyruvate carboxylase** (requires [[Vitamin B7|Biotin]] and ATP).
* Another example includes the conversion of Pyruvate to Malate by the **Malic enzyme**.

> [!warning] Diagram Alert
> Flowchart demonstrating the amphibolic nature of the TCA cycle, showing catabolic inputs of carbohydrates, fats, and proteins, and the anabolic efflux of intermediates to gluconeogenesis, fatty acid synthesis, amino acid synthesis, and heme synthesis

### **Mnemonics**
To easily remember the sequence of TCA cycle intermediates:
**"Citrate Is Krebs' Starting Substrate For Making Oxaloacetate"**
* **C**itrate
* **I**socitrate
* Alpha-**K**etoglutarate
* **S**uccinyl-CoA
* **S**uccinate
* **F**umarate
* **M**alate
* **O**xaloacetate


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
