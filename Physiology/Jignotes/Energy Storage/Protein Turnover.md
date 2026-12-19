---
status: pending
tags: []
subject: Physiology
topic: Energy Storage
up: 764
---

# Protein Turnover

### Protein Turnover in the Context of Energy Storage and Metabolism

**Definition and Core Concept**
Protein turnover refers to the continuous and integrated processes of protein synthesis and protein degradation (breakdown) within the cells of the body. Unlike [[carbohydrates]] (stored as [[glycogen]]) and [[fats]] (stored as [[triglycerides]]), the body does not possess a specialized, inactive storage depot exclusively for [[amino acids]]. Instead, structural and functional tissue proteins, which make up about three-quarters of the body's solids, act as an expendable and dynamic reservoir. Proteins predominantly located in skeletal muscle can be mobilized to meet the body's energy demands during times of physiological stress or starvation. 

> [!warning] Diagram Alert
> Flowchart showing the dynamic balance between protein synthesis from the free amino acid pool and protein breakdown, leading to either structural tissue formation or gluconeogenesis and ATP production

#### Hormonal Regulation of [[Metabolic Changes During Lactation#Protein Metabolism|Protein Metabolism]]
The delicate balance between protein synthesis and proteolysis is heavily regulated by the endocrine system to maintain whole-body [[Adipocyte Differentiation|energy homeostasis]].

| Hormone | Primary Source | Effect on Protein Turnover | Mechanism of Action |
| :--- | :--- | :--- | :--- |
| **[[Insulin]]** | [[Beta cells]] of [[pancreas]] | **Anabolic** (Promotes synthesis) | Increases [[amino acid]] transport into cells, stimulates gene expression for protein synthesis, and powerfully inhibits intracellular proteolysis. |
| **[[Glucagon]]** | [[Alpha cells]] of pancreas | **Catabolic** (Promotes energy release) | Stimulates proteolysis and strongly increases hepatic uptake of amino acids to drive [[gluconeogenesis]]. |
| **[[Cortisol]]** | [[Zona fasciculata]] of [[adrenal cortex]] | **Catabolic** (in extrahepatic tissues) | Induces protein catabolism in skeletal muscle and connective tissue, mobilizing amino acids into the blood for hepatic gluconeogenesis. |
| **[[Growth Hormone]]** | [[Somatotropes]] of anterior pituitary | **Anabolic** (Promotes synthesis) | Enhances amino acid uptake and facilitates rapid protein synthesis, effectively sparing tissue proteins from being consumed for energy. |

*Mnemonic for Hormonal Effects on Proteins:*
* **I**nsulin **I**nvests (Anabolic - incorporates amino acids into tissues)
* **C**ortisol **C**leaves (Catabolic - breaks down muscle protein)
* **G**lucagon **G**enerates glucose (Catabolic - converts broken-down proteins to fuel)

#### Phases of Protein Turnover and Energy Storage
The ultimate fate of amino acids shifts drastically based on whether the body is actively absorbing nutrients or relying on endogenous reserves.

*   **Digestive (Absorptive) Phase**
    *   **Hormonal state:** High insulin, low glucagon.
    *   **Action:** Dietary amino acids enter the bloodstream and are actively transported into skeletal myocytes and [[Bilirubin Metabolism|hepatocytes]].
    *   **Result:** Net protein synthesis occurs to replace degraded proteins. Because excess amino acids cannot be stored as extra protein, their carbon skeletons are shunted into de novo lipogenesis to form triglycerides or are converted into glycogen for energy storage.
*   **Fasting (Post-Absorptive) Phase**
    *   **Hormonal state:** Low insulin, high counter-regulatory hormones (glucagon, cortisol, [[catecholamines]]).
    *   **Action:** The withdrawal of insulin's inhibitory effect on proteolysis activates intracellular protein breakdown.
    *   **Result:** Net protein degradation. Skeletal muscle releases free amino acids into the circulation. The liver rapidly extracts these amino acids to act as primary substrates for gluconeogenesis, ensuring an uninterrupted supply of [[glucose]] for the [[central nervous system]].

#### Intracellular Mechanisms of Protein Degradation
To mobilize stored energy and continuously clear out defective structural components, cells utilize specific intracellular organelles and enzymatic pathways:
*   **[[Lysosomes]]**: Operating as the digestive system of the cell, these organelles contain high concentrations of acid hydrolases (e.g., cathepsins) that break down engulfed proteins into basic amino acids.
*   **[[Autophagy]]**: During the late stages of starvation, cells initiate self-preservation by cannibalizing their own organelles. Cellular components (such as [[mitochondria]]) are packaged into vacuoles, fused with lysosomes, and degraded to release amino acids for critical ATP synthesis and survival.

#### Integration with Energy Pathways
Once amino acids are freed via protein turnover, they undergo chemical modifications to enter central energy-producing pathways:
1.  **Transamination and Deamination**: The amino group (-NH2) is enzymatically removed by [[Alanine transaminase|transaminases]], leaving a carbon skeleton (keto acid). The highly toxic [[ammonia]] byproduct is immediately shuttled into the [[Urea Cycle|urea cycle]] in the liver to be detoxified into urea and excreted.
2.  **Entry into the [[Citric Acid Cycle]] (Krebs Cycle)**: Depending on their specific side chains, the stripped carbon skeletons enter the citric acid cycle at multiple distinct junctions (e.g., as [[pyruvate]], [[Acetyl-CoA carboxylase|acetyl-CoA]], alpha-ketoglutarate, or [[oxaloacetate]]).
3.  **Energy Yield**: These metabolic intermediates can either be completely oxidized via [[Oxidative Phosphorylation\|oxidative phosphorylation]] to yield large quantities of [[Adenosine Triphosphate|ATP]] (the body's central "energy currency"), or they are diverted directly into gluconeogenesis to maintain safe [[Blood glucose homeostasis\|blood glucose levels]] during prolonged fasting.

> [!warning] Diagram Alert
> Schematic showing amino acid entry points into the Citric Acid Cycle after deamination, highlighting intersections with gluconeogenesis and ATP generation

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
