---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 536
---

# Arginase Deficiency

### Arginase Deficiency (Hyperargininemia)

**Arginase deficiency**, also known as **Hyperargininemia**, is a rare **autosomal recessive disorder** caused by a defect in the gene for the enzyme **arginase**, which catalyzes the final step (reaction 5) of the **[[Urea Cycle|urea cycle]]**.

#### Biochemical Defect
*   **Enzyme Deficient:** **Arginase**.
*   **Pathophysiology:** Under normal physiological conditions, arginase is a hydrolase that cleaves **[[arginine]]** to form **urea** and **ornithine**. A deficiency leads to an accumulation of arginine and its precursors in the blood and **[[cerebrospinal fluid]]** (CSF). 
*   **Renal Interaction:** High circulating arginine competes with other dibasic amino acids for reabsorption in the **renal tubules**. Consequently, [[cysteine]] and [[lysine]] are lost in the urine alongside the excess arginine.
*   **[[Hyperammonemia]]:** This condition presents with the least severe hyperammonemia among all urea cycle disorders. By the time arginine is formed in the cycle, the two waste nitrogen atoms have already been incorporated into the molecule, mitigating the immediate buildup of toxic ammonia. 

> [!warning] Diagram Alert
> flowchart showing the urea cycle highlighting the final step where arginase converts arginine to ornithine and urea, with a block at the arginase enzyme

#### Types of Argininemia
**Hyperargininemia** has been identified in two distinct types based on the location of the affected enzyme:
| Type | Location of Deficient Enzyme | Biochemical/Clinical Impact |
| :--- | :--- | :--- |
| **Type I** | Cytosol of the **liver** | Impacts the direct production of urea. Does not affect the kidney, brain, or intestinal tract directly. |
| **Type II** | Mitochondrial matrix of the **[[kidney]]** | Impacts the formation of **[[nitric oxide]]** from arginine and the synthesis of **[[polyamines]]** from ornithine. |

#### Clinical Features
Unlike other urea cycle disorders that typically present with severe metabolic crises in the neonatal period, **arginase deficiency** has a delayed onset and progressive neurological course:
*   **Age of Onset:** First symptoms typically do not appear until age 2 to 4 years.
*   **Neurological Abnormalities:** Patients often present as a previously normal infant who begins to experience a loss of developmental milestones.
*   **Motor Dysfunction:** **Progressive spastic diplegia** (characterized by a scissoring gait of the lower extremities) and **choreoathetosis** (involuntary writhing movements).
*   **Cognitive Impact:** Severe **mental retardation** and overall central nervous system dysfunction.

#### Laboratory Findings and Diagnosis
*   **Blood and CSF:** Markedly elevated levels of **arginine**. 
*   **Urinary Amino Acid Pattern:** Shows a characteristic pattern resembling **lysine-cystinuria**. Compounds excreted in the urine include:
    *   **Cystine**
    *   **Ornithine**
    *   **Lysine**
    *   **Arginine**
    *   **Alpha ketoguanidino valeric acid** (a byproduct of excess arginine metabolism).

> **Mnemonic:** The dibasic amino acids excreted in the urine can be remembered with the acronym **COLA**:
> **C**ystine
> **O**rnithine
> **L**ysine
> **A**rginine
> *(Note: The COLA pattern is also classically seen in [[Cystinuria]], a primary renal transport defect)*.

#### Treatment and Management
*   **Dietary Restriction:** A **low-protein diet** specifically heavily restricted in dietary **arginine** is required. Strict limitation of arginine lowers plasma NH3 levels and clears the abnormal COLA urinary excretion pattern.
*   **Contraindications:** While arginine supplementation is a standard therapy for *other* urea cycle disorders (such as ornithine transcarbamylase deficiency or [[citrullinemia]]), it is **strictly contraindicated** in arginase deficiency because arginine is the specific substrate that cannot be metabolized by the defective enzyme.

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
