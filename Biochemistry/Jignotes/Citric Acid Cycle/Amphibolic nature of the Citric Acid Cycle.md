---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 240
---

### Amphibolic Nature of the Citric Acid Cycle

The Citric Acid Cycle (also commonly known as the [[Citric Acid Cycle|Krebs cycle]] or [[Citric Acid Cycle\|TCA cycle]]) is classically described as an **amphibolic pathway**. The term *amphibolic* (from the Greek *amphi*, meaning "both") denotes a biochemical pathway that serves both **catabolic** (breakdown) and **anabolic** (synthetic) functions simultaneously. It functions as a metabolic traffic circle where multiple pathways converge and diverge.

> [!warning] Diagram Alert
> flowchart showing the central position of the citric acid cycle with various substrates entering for catabolism and intermediates leaving for anabolic synthesis

#### Catabolic Role of the Citric Acid Cycle
The cycle acts as the final common oxidative pathway for the breakdown of the major macronutrients in the body. 
*   [[Carbohydrates]], [[lipids]], and [[Protein|proteins]] are ultimately degraded into the two-carbon intermediate, [[Acetyl-CoA carboxylase\|acetyl-CoA]].
*   acetyl-CoA enters the cycle by condensing with [[oxaloacetate]] to form [[citrate]]. 
*   Through a series of oxidative decarboxylations, the two carbon atoms are completely oxidized and released as carbon dioxide ($CO_2$).
*   This catabolic process efficiently captures energy by generating reducing equivalents ([[NADH]] and FADH2) which are funneled into the [[electron transport chain]] to produce [[Adenosine Triphosphate|ATP]] via [[Oxidative Phosphorylation\|oxidative phosphorylation]].

#### Anabolic Role of the Citric Acid Cycle
There is a continuous efflux of intermediates from the TCA cycle to serve as building blocks for the biosynthesis of various essential cellular molecules. 

| TCA Cycle Intermediate | Anabolic Fate and Pathway Application |
| :--- | :--- |
| **Citrate** | Transported from the [[mitochondria]] to the [[cytoplasm]], where it is cleaved by ATP citrate lyase to provide cytosolic acetyl-CoA for [[Lipogenesis\|fatty acid synthesis]] and [[cholesterol synthesis]]. |
| **alpha-ketoglutarate** | Undergoes transamination to form glutamate, which serves as a precursor for the synthesis of non-essential [[amino acids]], purines, and the neurotransmitter [[Gamma-Aminobutyric Acid\|GABA]]. |
| **Succinyl-CoA** | Condenses with [[glycine]] to initiate the synthesis of [[porphyrins]] and [[heme]]. |
| **Oxaloacetate** | Exits the cycle to serve as a primary precursor for [[gluconeogenesis]] (converted to phosphoenolpyruvate). It also undergoes transamination to form aspartate, a building block for pyrimidines and purines. |

**Mnemonic to remember the anabolic fates:**
**C**ats **A**lways **S**eek **O**ut!
*   **C**itrate $\rightarrow$ Cholesterol & Fatty Acids
*   **A**lpha-ketoglutarate $\rightarrow$ Amino acids & purines
*   **S**uccinyl-CoA $\rightarrow$ Synthesis of Heme
*   **O**xaloacetate $\rightarrow$ Oodles of glucose (Gluconeogenesis) & Aspartate

#### Anaplerotic (Replenishing) Reactions
Because intermediates are continuously siphoned off for anabolic pathways, they must be continuously replaced to prevent the TCA cycle from halting. The biochemical reactions that replenish these depleted intermediates are known as **[[anaplerotic reactions]]** (meaning "filling up" reactions).

*   **Pyruvate carboxylase Reaction:** This is the most important anaplerotic reaction in mammalian liver and [[kidney]] tissues. It directly converts [[pyruvate]] to oxaloacetate. This is an ATP-dependent carboxylation reaction that requires the coenzyme [[Vitamin B7|biotin]]. It is allosterically activated by high levels of acetyl-CoA.
*   **Malic enzyme Reaction:** This enzyme catalyzes the reversible carboxylation of pyruvate to form malate, utilizing [[NADPH]] and carbon dioxide. 
*   **Transamination Reactions:** Amino acids can donate their amino groups to keto acids, replenishing cycle intermediates. For example, aspartate is transaminated to yield oxaloacetate, and glutamate is transaminated to yield alpha-ketoglutarate.
*   **Degradation of Glucogenic Amino Acids:** The breakdown of specific amino acids such as [[valine]], [[isoleucine]], [[methionine]], and [[threonine]] yields [[propionyl-CoA]], which is subsequently converted into succinyl-CoA to replenish the cycle.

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
