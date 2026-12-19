---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 497
---
# Cystathioninuria

## Overview
Cystathioninuria is a rare, largely benign [[Inborn errors of metabolism|inborn error of metabolism]] affecting the catabolism of sulfur-containing amino acids (specifically the methionine metabolism pathway). It is characterized by an abnormal accumulation of the intermediate metabolite cystathionine in the blood, which subsequently spills over into the urine.

## Biochemical Defect
* **Deficient Enzyme:** Cystathionase (also known as cystathionine gamma-lyase).
* **Required Coenzyme:** Pyridoxal phosphate (PLP), the active form of [[vitamin B6]] / pyridoxine.
* **Normal Metabolic Step:** Normally, cystathionase catalyzes the cleavage of cystathionine into [[cysteine]], alpha-ketobutyrate, and [[ammonia]]. 
* **Pathogenesis:** A defect or absence of this enzyme blocks the pathway, leading to a massive buildup of cystathionine while impairing the endogenous synthesis of cysteine.

> [!warning] Diagram Alert
> metabolic pathway of methionine and homocysteine degradation showing the conversion of cystathionine to cysteine and alpha-ketobutyrate blocked at the cystathionase step

## Etiology (Causes)
Cystathioninuria can manifest in two main forms:
1. **Congenital (Inherited):** Caused by an autosomal recessive mutation affecting the gene that codes for the cystathionase enzyme.
2. **Acquired (Secondary):**
   * **Pyridoxine deficiency:** Since vitamin B6 is the critical cofactor for the enzyme, its deficiency mimics the genetic disorder.
   * **Liver diseases:** Due to impaired overall hepatic metabolism.
   * **Thyroxine administration:** High doses can transiently induce the condition.

## Clinical Features
Unlike other defects of the methionine pathway (such as [[Homocystinurias|homocystinuria]]), primary cystathioninuria is widely recognized as a **benign condition**.
* **Asymptomatic:** Most individuals lead completely normal lives and the disorder is often discovered incidentally.
* **Key Negative Findings:** It does *not* cause mental retardation, [[ectopia lentis]] (dislocation of the lens), intravascular thrombosis, renal insufficiency, or renal calculi.

## Diagnosis and Laboratory Findings
* **Blood and Urine Analysis:** Markedly elevated levels of cystathionine are detected in both serum and urine.
* **[[Cyanide-nitroprusside test]]:** **Negative**. This is a crucial differentiating test, as it yields a *negative* result in cystathioninuria, but is *positive* in both [[cystinuria]] and homocystinuria (which both feature free sulfhydryl or disulfide groups that react with the reagent).

### Differential Diagnosis: Cystathioninuria vs. Homocystinuria
| Feature | Cystathioninuria | Classic Homocystinuria |
| :--- | :--- | :--- |
| **Deficient Enzyme** | Cystathionase | Cystathionine beta-synthase |
| **Accumulating Metabolites** | Cystathionine | [[One-Carbon Metabolism\|Homocysteine]] and [[Methionine]] |
| **Clinical Presentation** | Benign, largely asymptomatic | Severe (mental retardation, [[thrombosis]], skeletal deformities) |
| **Cyanide-nitroprusside test**| Negative | Positive |

## Treatment and Management
* **Observation:** Because the condition is mostly benign, major dietary restrictions or aggressive medical treatments are generally not required.
* **Vitamin Supplementation:** Patients often respond dramatically to high-dose **pyridoxine** (vitamin B6) therapy (e.g., 200-400 mg daily). Providing megadoses of the cofactor can enhance any residual [[Enzyme regulation|enzyme activity]] and significantly reduce the urinary excretion of cystathionine. 

*Mnemonic to Remember the Essentials:*
**"Cystathioninuria is completely COOL (Benign) but just needs a B-ase"**
* **C**ool = Benign clinical course
* **B-ase** = Treated with Vitamin B6 for the defective enzyme Cystathionase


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
