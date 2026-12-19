---
status: pending
tags: []
subject: Biochemistry
topic: Inherited Metabolic Disorders
up: 546
---
# Metabolic Profile of Adipose Tissue

Adipose tissue is the primary energy storage depot of the human body, capable of storing vast amounts of energy in the highly concentrated form of triacylglycerol (TAG). A normal adult stores roughly 15 kg of fat, which equates to approximately 135,000 kcal, enough to sustain the body during prolonged fasting. The metabolic profile of this tissue shifts dramatically depending on the nutritional and hormonal state of the body.

> [!warning] Diagram Alert
> flowchart showing the overall metabolic shift in adipose tissue between the well-fed state and the fasting state, highlighting the role of insulin and glucagon

---

### Metabolism in the Well-Fed (Absorptive) State
In the fed state, elevated blood [[glucose]] and high levels of [[insulin]] promote an anabolic profile geared toward fat storage (lipogenesis) and energy conservation.

#### Carbohydrate Metabolism
*   **Increased Glucose Uptake:** Insulin stimulates the translocation of [[Glucose Transporters|GLUT4]] transporters to the plasma membrane of adipocytes, facilitating the influx of glucose.
*   **Increased Glycolysis:** Glucose is metabolized via [[glycolysis]] to supply energy and to produce dihydroxyacetone phosphate (DHAP). DHAP is reduced to glycerol 3-phosphate, which provides the essential backbone for triacylglycerol synthesis.
*   **Increased HMP Shunt Activity:** Approximately 25% of the glucose taken up is metabolized through the [[hexose monophosphate shunt]] (HMP shunt or Pentose Phosphate Pathway). This generates [[NADPH]], the reducing equivalent required for *de novo* [[Lipogenesis|fatty acid synthesis]].

#### Lipid Metabolism
*   **Increased Lipoprotein Lipase (LPL) Activity:** Insulin induces the synthesis and secretion of [[lipoprotein lipase]] into the capillary walls. LPL hydrolyzes the TAGs carried by [[chylomicrons]] (from the diet) and very low-density lipoprotein (VLDL) (from the liver) into [[free fatty acids]] and [[glycerol]].
*   **Increased Esterification (TAG Synthesis):** The free fatty acids enter the adipocyte and are esterified with glycerol 3-phosphate to form triacylglycerol for storage. 
*   **Decreased Lipolysis:** High levels of insulin promote the dephosphorylated (inactive) state of [[hormone-sensitive lipase]] (HSL), effectively halting fat breakdown.

---

### Metabolism in the Fasting State
During fasting, starvation, or uncontrolled [[diabetes mellitus]], plasma glucose and insulin levels fall, while counter-regulatory hormones like [[glucagon]], [[epinephrine]], and [[glucocorticoids]] rise. The tissue switches to a catabolic profile to mobilize energy for the rest of the body.

#### Carbohydrate Metabolism
*   **Decreased Glucose Uptake:** Due to the low insulin levels, GLUT4 transporters are internalized, drastically reducing glucose uptake.
*   **Decreased Glycolysis and HMP Shunt:** The lack of glucose halts the production of DHAP and NADPH, thereby stopping fat synthesis.

#### Lipid Metabolism
*   **Increased Lipolysis:** Elevated glucagon and epinephrine bind to cell surface receptors, activating adenylate cyclase and raising intracellular [[Adenylyl Cyclase-cAMP System|cAMP]]. This activates protein kinase A, which phosphorylates and activates hormone-sensitive lipase. 
*   **Release of Fatty Acids:** HSL cleaves stored TAGs into free fatty acids and glycerol. 
*   **Fate of Glycerol:** Adipose tissue lacks the enzyme glycerol kinase. Therefore, the liberated glycerol cannot be reused and is transported via the blood to the liver, where it serves as a primary substrate for [[gluconeogenesis]].
*   **Fate of Free Fatty Acids:** Free fatty acids bind to serum [[albumin]] and are transported to peripheral tissues (e.g., skeletal muscle, heart, liver) to undergo [[beta-oxidation]] for ATP production and [[ketogenesis]] (in the liver).

> [!warning] Diagram Alert
> pathway illustrating the cAMP-mediated activation of hormone-sensitive lipase by glucagon and epinephrine, leading to the breakdown of stored triacylglycerols

---

### Comparison of Key Lipases in Adipose Tissue

| Feature | Lipoprotein Lipase (LPL) | Hormone-Sensitive Lipase (HSL) |
| :--- | :--- | :--- |
| **Location** | Extracellular (Capillary endothelium) | Intracellular (Cytosol of adipocytes) |
| **Primary Action** | Cleaves TAGs from circulating chylomicrons and [[Very low density Lipoprotein\|VLDL]] | Cleaves stored intracellular TAGs |
| **Active State** | Well-fed state | Fasting/Starvation state |
| **Hormonal Regulation** | **Activated** by insulin | **Activated** by glucagon and epinephrine; **Inhibited** by insulin |

> **Mnemonic:** 
> **LPL** = **L**ipids **P**rovided **L**ocally (active when food is eaten to grab lipids from the blood).
> **HSL** = **H**unger **S**timulates **L**ipolysis (active when you are hungry/fasting to break down stored fat).

---

### Types of Adipose Tissue

Adipose tissue is not uniform; it exists in two functionally distinct forms:

1. **[[White Adipose Tissue]] (WAT):**
   *   Concerned primarily with energy storage.
   *   Cells are spherical and contain a single large lipid droplet (unilocular) with very few mitochondria.
2. **Brown Adipose Tissue (BAT):**
   *   Concerned primarily with [[thermogenesis]] (heat production), especially important in newborns and hibernating animals.
   *   Cells are polygonal, have multiple small lipid droplets (multilocular), and possess abundant mitochondria.
   *   Contains the uncoupling protein thermogenin (UCP1) in the inner mitochondrial membrane, which uncouples [[Oxidative Phosphorylation|oxidative phosphorylation]], releasing energy as heat instead of ATP.

---

### Endocrine Function: Adipokines

Adipose tissue is a highly active endocrine organ that secretes several bioactive factors known as [[adipokines]], which regulate energy homeostasis, feeding behavior, and insulin sensitivity. 

*   **[[Leptin]]:** Secreted in proportion to fat mass; acts on the hypothalamus to suppress appetite (promotes satiety).
*   **Adiponectin:** Increases insulin sensitivity and promotes [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]]. Levels are inversely correlated with body fat percentage (decreased in obesity).
*   **Resistin:** Promotes [[Metabolic Syndrome|insulin resistance]].
*   **Pro-inflammatory Cytokines:** Adipocytes secrete [[Biological DMARDs TNF-alpha inhibitors\|TNF-alpha]] and [[Cytokines|IL-6]], which contribute to the chronic low-grade inflammation and systemic insulin resistance seen in obesity and [[Type 2 Diabetes Mellitus]].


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
