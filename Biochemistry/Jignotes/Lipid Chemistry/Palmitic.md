---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 198
---
# Palmitic

### Overview and Chemical Identity

Palmitic acid (or palmitate at physiologic pH) is the most abundant saturated fatty acid found in animals, plants, and microorganisms. It is a major component of body fat and cell membranes.

*   **Chemical Nature:** 16-carbon saturated fatty acid.
*   **Shorthand Designation:** 16:0 (16 carbon atoms, 0 double bonds).
*   **Systematic Name:** n-Hexadecanoic acid.
*   **Abundance:** It accounts for approximately 25% of human body fat.

> [!warning] Diagram Alert
> Chemical structure of Palmitic Acid showing the 16-carbon saturated aliphatic chain with a terminal carboxyl group

### Biosynthesis (Lipogenesis)

The de novo synthesis of palmitic acid is the primary pathway of [[Lipogenesis|fatty acid synthesis]] in the human body. 

*   **Site of Synthesis:** Predominantly in the cytosol of the liver, [[kidney]], brain, lactating mammary glands, and adipose tissue.
*   **Key Enzyme:** Fatty acid synthase complex (a large multienzyme complex operating as a homodimer).
*   **Primary Substrates:** 
    *   Acetyl-CoA (the initial primer and carbon source).
    *   Malonyl-CoA (the 2-carbon donor for chain elongation).
    *   [[NADPH]] (the reducing equivalent, primarily sourced from the [[Energetics of HMP Shunt Pathway|HMP shunt]] and malic enzyme).
    *   [[Adenosine Triphosphate|ATP]] (energy source).
*   **Mechanism:** The synthesis occurs via the repeated condensation of two-carbon units onto a growing acyl chain. The chain is elongated until a 16-carbon intermediate is formed (palmityl-ACP).
*   **Termination:** The 16-carbon chain is released from the fatty acid synthase complex by the action of the enzyme thioesterase (deacylase) to yield free palmitic acid.

**Overall Net Equation for Palmitate Synthesis:**
> 8 Acetyl-CoA + 14 NADPH + 15 ATP + 9 H2O → Palmitate + 8 CoA + 14 NADP+ + 15 ADP + 15 Pi

### Catabolism: Beta-Oxidation and Energetics

Palmitic acid acts as a highly concentrated energy reserve. When metabolic energy is required, it is mobilized and broken down through [[beta-oxidation]].

*   **Cellular Location:** Matrix of the [[mitochondria]].
*   **Transport Mechanism:** Because it is a long-chain fatty acid, it cannot freely cross the inner mitochondrial membrane. It requires activation to palmitoyl-CoA and utilizes the carnitine shuttle (via carnitine palmitoyltransferase I and II) to enter the mitochondria.
*   **Oxidation Cycles:** The 16-carbon chain undergoes **7 cycles** of beta-oxidation.
*   **End Products:** The complete cleavage yields **8 molecules of acetyl-CoA**, along with 7 FADH2 and 7 NADH.
*   **Total ATP Yield:** The complete oxidation of one molecule of palmitic acid yields a net total of **106 ATP** molecules.

| Feature | Lipogenesis of Palmitate | Beta-Oxidation of Palmitate |
| :--- | :--- | :--- |
| **Location** | Cytosol | Mitochondria |
| **Acyl Carrier** | Acyl carrier protein (ACP) | Coenzyme A (CoA) |
| **Redox Coenzymes** | NADPH utilized | NAD+ and FAD reduced |
| **Transport System**| Citrate shuttle | Carnitine shuttle |
| **Hormonal Control**| Activated by [[Insulin]] | Activated by [[Glucagon]] and [[Epinephrine]] |

> [!warning] Diagram Alert
> Flowchart comparing the Lipogenesis of Palmitic Acid in the cytosol versus its Beta-Oxidation in the mitochondria

### Physiological Roles and Derivatives

Beyond energy storage, palmitic acid serves as a critical structural and functional precursor in various biochemical pathways.

*   **Formation of Lung Surfactant:** It is a vital component of [[dipalmitoyl lecithin]] (dipalmitoylphosphatidylcholine), which is the primary lipid component of [[lung surfactant]]. This surfactant lowers the surface tension of lung alveoli, preventing alveolar collapse. A deficiency results in [[respiratory distress syndrome]] in premature infants.
*   **Membrane Lipids:** Incorporated into structural [[phospholipids]] and [[sphingolipids]] within the [[cell membrane]].
*   **Sphingosine Synthesis:** Palmitoyl-CoA condenses with the amino acid [[serine]] (requiring pyridoxal phosphate) to form 3-ketodihydrosphingosine, the committed step in the synthesis of [[sphingosine]] and subsequently ceramides.
*   **Metabolic Regulation:** Its activated form, palmitoyl-CoA, acts as a potent negative feedback (allosteric) inhibitor of [[acetyl-CoA carboxylase]], the rate-limiting enzyme in fatty acid synthesis.
*   **Protein Anchoring:** Involved in the post-translational modification of proteins through palmitoylation (attachment of palmitoyl groups), which targets proteins to [[Lipid rafts and microdomains#Lipid Rafts|lipid rafts]] in the cell membrane.

### Clinical Significance

*   **Cardiovascular Risk:** As a saturated fatty acid, excess dietary intake of palmitic acid is linked to increased levels of LDL-cholesterol in the blood. This hypercholesterolemia is a major risk factor for the development of [[atherosclerosis]] and coronary artery disease.
*   **Carnitine Deficiency:** In patients with carnitine deficiency or carnitine palmitoyltransferase deficiency, long-chain fatty acids like palmitic acid cannot enter the mitochondria for oxidation, leading to [[Hypoglycemia in neonate|hypoglycemia]], muscle cramps, and muscle weakness during fasting or exercise.

> **Mnemonic for Palmitic Acid Features:**
> **"Palmitate is Sweet Sixteen"** 
> *   **S**ixteen carbons (C16:0)
> *   **S**aturated
> *   **S**ynthesized by Fatty Acid **S**ynthase
> *   **S**urfactant component (Dipalmitoyl lecithin)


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
