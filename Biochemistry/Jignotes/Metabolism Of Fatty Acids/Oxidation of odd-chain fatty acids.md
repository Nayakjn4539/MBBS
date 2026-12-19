---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 356
---
# Oxidation of odd-chain fatty acids

### Overview of Odd-Chain Fatty Acid Oxidation

The oxidative degradation of odd-chain fatty acids proceeds through the exact same pathway as even-chain fatty acids. They undergo successive cycles of [[beta-oxidation]] within the mitochondrial matrix, removing two-carbon units sequentially in the form of Acetyl-CoA. 

However, at the final cleavage step of the fatty acyl chain, instead of yielding two molecules of Acetyl-CoA, the process leaves behind one molecule of Acetyl-CoA and a three-carbon molecule known as [[Propionyl-CoA]].

### The Fate of Propionyl-CoA (The 3-Step Pathway)

Because Propionyl-CoA cannot directly enter the [[citric acid cycle]] (TCA cycle) or the standard beta-oxidation spiral, it must undergo a specialized three-step enzymatic conversion to become Succinyl-CoA, an intermediate of the TCA cycle.

| Step | Enzyme | Cofactors Required | Reaction & Product |
| :--- | :--- | :--- | :--- |
| **1. Carboxylation** | Propionyl-CoA carboxylase | [[Vitamin B7\|Biotin]] (Vitamin B7), [[Adenosine Triphosphate\|ATP]], $CO_2$ | Propionyl-CoA is carboxylated to form D-methylmalonyl-CoA. This reaction utilizes energy from ATP hydrolysis. |
| **2. Epimerization** | Methylmalonyl-CoA epimerase (Racemase) | None | Converts the D-stereoisomer into L-methylmalonyl-CoA. |
| **3. Mutase Reaction** | Methylmalonyl-CoA mutase | Coenzyme B12 (Deoxyadenosylcobalamin) | Rearranges the carbon skeleton of L-methylmalonyl-CoA to form Succinyl-CoA. |

> [!warning] Diagram Alert
> Flowchart illustrating the three enzymatic steps converting Propionyl-CoA to Succinyl-CoA including cofactors Biotin and Vitamin B12

### Metabolic and Physiological Significance

*   **Glucogenic Potential:** Unlike even-chain fatty acids, which yield only Acetyl-CoA (purely ketogenic and cannot be converted to glucose), odd-chain fatty acids are uniquely **glucogenic**. The Succinyl-CoA generated from Propionyl-CoA enters the citric acid cycle and can be converted into [[oxaloacetate]], which is a direct precursor for [[gluconeogenesis]]. 
*   **Dietary Sources:** Odd-chain fatty acids make up a minor portion of the human diet but are found in significant quantities in cow's milk, dairy lipids, and certain animal fats (derived from ruminal fermentation).
*   **Shared Pathway:** The conversion pathway of Propionyl-CoA to Succinyl-CoA is also utilized in the catabolism of specific [[amino acids]] (Valine, Isoleucine, Methionine, Threonine) and the side chain of [[cholesterol]].

> **Mnemonic for Precursors of Propionyl-CoA:**
> Remember **VOMIT**:
> **V**aline
> **O**dd-chain fatty acids
> **M**ethionine
> **I**soleucine
> **T**hreonine

> **Mnemonic for Propionyl-CoA Carboxylase Cofactors:**
> Remember **ABC**:
> **A**TP
> **B**iotin
> **C**O2

### Clinical Disorders and Deficiencies

Defects in the metabolism of odd-chain fatty acids and Propionyl-CoA present with significant neurological and metabolic disturbances.

#### 1. Vitamin B12 Deficiency
*   **Pathogenesis:** A deficiency in [[Vitamin B12]] (Cobalamin) impairs the function of Methylmalonyl-CoA mutase. 
*   **Biochemical Marker:** This enzymatic block causes a buildup of L-methylmalonyl-CoA, which is hydrolyzed into methylmalonic acid. 
*   **Clinical Utility:** The presence of excessive methylmalonate in the urine (methylmalonic aciduria) is a highly specific diagnostic indicator used to differentiate [[Vitamin B12 deficiency]] from folic acid deficiency (which does not elevate methylmalonic acid).

#### 2. Methylmalonic Acidemia / Aciduria
*   **Pathogenesis:** An [[Inborn errors of metabolism|inborn error of metabolism]] caused by a genetic defect in either Methylmalonyl-CoA mutase or the intracellular synthesis of its Coenzyme B12 cofactor.
*   **Clinical Features:** Patients present in early infancy with severe [[metabolic acidosis]], [[Lower Motor Neurons|hypotonia]], [[Hypoglycemia in neonate|hypoglycemia]], [[hyperammonemia]], and [[ketosis]]. If untreated, it causes severe central nervous system damage, mental retardation, and can be fatal.
*   **Treatment:** Dietary restriction of odd-chain fatty acids and the specific glucogenic amino acids (the **VOMIT** group). Some patients respond favorably to megadoses of Vitamin B12.

#### 3. Propionic Acidemia
*   **Pathogenesis:** An inherited deficiency of the Propionyl-CoA carboxylase enzyme.
*   **Clinical Features:** Accumulation of propionate in the blood. Presents similarly to methylmalonic acidemia with ketoacidosis, vomiting, lethargy, and protein intolerance.
*   **Treatment:** Low-protein diet, avoidance of odd-chain fatty acids, and sometimes Biotin supplementation.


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
